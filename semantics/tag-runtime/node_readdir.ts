'use t2 static'
// fs/promises readdir for Electron 44.7.0 run as Node 24.21.0 (the Harness
// backend). Electron's ASAR support installs
//   async function(t,e){if(e=P(e),t=y(t),null!=e?.recursive&&N(e?.recursive,"options.recursive"),e?.recursive)return readdirRecursivePromises(t,e);const r=splitPath(t);if(!r.isAsar)return V(t,e);...}
// where, as observed in Electron, P is getOptions, y getValidatedPath and N
// validateBoolean, and V is Node 24's readdir:
//   async function readdir(path, options) {
//     options = getOptions(options); options = copyObject(options);
//     path = getValidatedPath(path);
//     if (options.recursive) return readdirRecursive(path, options);
//     const result = await PromisePrototypeThen(binding.readdir(path,
//       options.encoding, !!options.withFileTypes, kUsePromises), undefined,
//       handleErrorFromBinding);
//     return options.withFileTypes ? getDirectoryEntriesPromise(path, result) : result; }
// binding.readdir lists through libuv's scandir, which sorts names by bytes.
import {type JsValue,jsUndefined,jsNull,jsArg,jsCall,jsGet,jsSet,jsString,jsThrow,jsFault,jsTruthy,jsTypeof,jsTypeErrorClass,
 jsFunctionWithArity,jsSourceCallable,jsAsyncFunction,jsObjectPrototype,jsObjectNew,jsObjectValue,newObject,jsArrayNew,
 jsConstruct,jsSymbolDescribed,jsGetKey,jsSetKey,jsStrictEqual,jsBoolean,jsNumber,defineData,jsThrowTypeError,jsForInStart,jsForInNext,jsForInValue} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {jsPromiseCapability,jsPromiseThenIntrinsic,jsPromiseObserve} from './promise.ts'
import {type HostFilesystemReadReply,hostFilesystemListStart,hostFilesystemListSync,hostFilesystemReadComplete} from './host_filesystem.ts'
import {nodeFilesystemPath,nodeFilesystemErrorFrom,nodeFilesystemStart,nodeFilesystemHasAsar} from './node_filesystem_common.ts'
import {jsNodeFilesystemSubmitJob} from './node_filesystem_tasks.ts'
import {nodeRenameErrors} from './node_rename_metadata.ts'
import {encodingName,validEncoding} from './node_fs_options.ts'
import {utf8Decoder,utf8Decode} from './utf8.ts'
import {electronNodeReaddirText,nodeReaddirSyncText,nodeDirentText,direntMethods} from './node_readdir_metadata.ts'

/** internal/fs/utils getOptions(options) with kEmptyObject as the default. */
function getOptions(raw:JsValue):JsValue {
 let options=raw
 if(options.kind==='undefined'||options.kind==='null'||jsTypeof(options)==='function')return jsObjectValue(newObject(jsNull(),{kind:'ordinary'}))
 if(options.kind==='string'){const copy=jsObjectNew();jsSet(copy,'encoding',options);options=copy}
 else if(options.kind!=='object')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "options" argument must be one of type string or object. Received '+jsNodeReceived(options)))
 const encoding=jsGet(options,'encoding')
 if(!(encoding.kind==='string'&&encoding.value==='buffer'))validEncoding(jsGet(options,'encoding'))
 if(jsGet(options,'signal').kind!=='undefined')return jsFault('t2p: readdir options.signal needs the original AbortSignal protocol')
 return options
}
/** copyObject: for-in assignment, including inherited enumerable string keys. */
function copyObject(source:JsValue):JsValue {
 const copied=jsObjectNew(),iterator=jsForInStart(source)
 while(jsForInNext(iterator)){
  const key=jsForInValue(iterator)
  if(key.kind!=='string')return jsFault('t2p: readdir option enumeration key unavailable')
  jsSet(copied,key.value,jsGet(source,key.value))
 }
 return copied
}
interface ListedName {bytes:number[]; type:number}
function before(a:number[],b:number[]):boolean {
 const n=a.length<b.length?a.length:b.length
 for(let i=0;i<n;i++)if(a[i]!==b[i])return a[i]<b[i]
 return a.length<b.length
}
/** Names from a native listing, sorted by bytes as libuv's scandir does, UTF-8 decoded. */
function listedNames(reply:HostFilesystemReadReply,path:string,types:boolean):JsValue {
 const names:ListedName[]=[]
 let at=0
 while(at<reply.data.length){
  const bytes:number[]=[]
  let end=at+1
  while(end<reply.data.length&&reply.data[end]!==0){bytes.push(reply.data[end]);end++}
  names.push({bytes,type:reply.data[at]})
  at=end+1
 }
 // Insertion sort keeps equal names stable; directories hold unique names.
 for(let i=1;i<names.length;i++){
  const item=names[i]
  let j=i-1
  while(j>=0&&before(item.bytes,names[j].bytes)){names[j+1]=names[j];j--}
  names[j+1]=item
 }
 const values:JsValue[]=[]
 for(let i=0;i<names.length;i++){
  const entry=names[i],name=jsString(utf8Decode(utf8Decoder(),entry.bytes,true))
  if(types&&entry.type===0)return jsFault('t2p: unknown Dirent type needs an lstat fallback')
  values.push(types?jsConstruct(direntClass(),[name,jsNumber(entry.type),jsString(path)]):name)
 }
 return jsArrayNew(values)
}
/** Node 24's readdir(path, options) on an already validated path. */
function nodeReaddir(path:string,raw:JsValue):JsValue {
 const result=jsPromiseCapability()
 try{
  const options=copyObject(getOptions(raw))
  if(jsTruthy(jsGet(options,'recursive')))return jsFault('t2p: recursive readdir needs its original traversal protocol')
  const encoding=jsGet(options,'encoding'),types=jsTruthy(jsGet(options,'withFileTypes'))
  // ParseEncoding: anything but a recognized non-UTF-8 name decodes as UTF-8.
  if(encoding.kind==='string'){const name=encodingName(encoding.value);if(name!=='utf8'&&name!=='utf-8')return jsFault('t2p: readdir encoding '+encoding.value+' needs its original name codec')}
  else if(encoding.kind!=='undefined'&&encoding.kind!=='null')return jsFault('t2p: readdir encoding of another type needs its original name codec')
  nodeFilesystemStart()
  const native=jsPromiseCapability()
  const forwarded=jsPromiseThenIntrinsic(native.promise,jsUndefined(),jsFunctionWithArity('handleErrorFromBinding',1,(self:JsValue,args:JsValue[]):JsValue=>jsThrow(jsArg(args,0))))
  const replies:HostFilesystemReadReply[]=[]
  const returned=jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{
   if(replies.length!==1)return jsFault('t2p: readdir completion lost its native reply')
   const listed=listedNames(replies[0],path,types)
   if(!types){jsCall(result.resolve,jsUndefined(),[listed]);return jsUndefined()}
   // getDirectoryEntriesPromise is promisify(getDirents): its promise settles
   // at once, and returning it from the async function takes the usual ticks.
   const entries=jsPromiseCapability()
   jsCall(entries.resolve,jsUndefined(),[listed])
   jsCall(result.resolve,jsUndefined(),[entries.promise])
   return jsUndefined()
  })
  jsPromiseObserve(forwarded,returned,result.reject)
  const request=hostFilesystemListStart(path)
  jsNodeFilesystemSubmitJob(request,():void=>{
   const reply=hostFilesystemReadComplete(request)
   if(!reply.ready){jsFault('t2p: selected filesystem completion is not ready');return}
   if(reply.code===''){replies.push(reply);jsCall(native.resolve,jsUndefined(),[jsUndefined()])}
   else jsCall(native.reject,jsUndefined(),[nodeFilesystemErrorFrom(nodeRenameErrors,reply.code,path,'scandir',true)])
  })
 }catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
 return result.promise
}
/** Electron's ASAR wrapper: an async function that returns Node's promise. */
function electronReaddirCall(self:JsValue,args:JsValue[]):JsValue {
 const result=jsPromiseCapability()
 try{
  const options=getOptions(jsArg(args,1))
  const path=nodeFilesystemPath(jsArg(args,0))
  // null!=e?.recursive&&N(e?.recursive,"options.recursive"), then e?.recursive.
  const first=jsGet(options,'recursive')
  if(first.kind!=='undefined'&&first.kind!=='null'){
   const checked=jsGet(options,'recursive')
   if(checked.kind!=='boolean')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "options.recursive" property must be of type boolean. Received '+jsNodeReceived(checked)))
  }
  if(jsTruthy(jsGet(options,'recursive')))return jsFault('t2p: recursive readdir needs its original traversal protocol')
  if(nodeFilesystemHasAsar(path))return jsFault('t2p: original Electron ASAR readdir is not admitted')
  // return V(t, e): the async function resolves with Node's promise.
  jsCall(result.resolve,jsUndefined(),[nodeReaddir(path,options)])
 }catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
 return result.promise
}
let electronReaddirValue:JsValue=jsUndefined()
export function jsElectronNodeReaddirBinding():JsValue {
 if(electronReaddirValue.kind==='undefined'){
  const value=jsSourceCallable('',2,electronNodeReaddirText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>electronReaddirCall(self,args))
  const template=jsAsyncFunction('',2,electronReaddirCall)
  if(value.kind==='object'&&template.kind==='object')value.value.proto=jsObjectPrototype(template.value)
  electronReaddirValue=value
 }
 return electronReaddirValue
}

const typeKey=jsSymbolDescribed('type')
let dirent:JsValue=jsUndefined(),syncBinding:JsValue=jsUndefined()
function direntClass():JsValue {
 if(dirent.kind!=='undefined')return dirent
 dirent=jsSourceCallable('Dirent',3,nodeDirentText,true,true,(callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
  if(target.kind==='undefined')return jsThrowTypeError("Class constructor Dirent cannot be invoked without 'new'")
  jsSet(self,'name',jsArg(args,0));jsSet(self,'parentPath',jsArg(args,2));jsSetKey(self,typeKey,jsArg(args,1))
  return self
 })
 const proto=jsGet(dirent,'prototype')
 if(dirent.kind==='object')defineData(dirent.value,'prototype',proto,false,false,false)
 if(proto.kind==='object')for(let i=0;i<direntMethods.length;i++){
  const row=direntMethods[i],code=jsNumber(row.code)
  const fn=jsSourceCallable(row.name,0,row.text,false,true,(callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsBoolean(jsStrictEqual(jsGetKey(self,typeKey),code)))
  defineData(proto.value,row.name,fn,false,true,true)
 }
 return dirent
}
function nonRecursive(options:JsValue):void {
 const recursive=jsGet(options,'recursive')
 if(recursive.kind!=='undefined'&&recursive.kind!=='null'){
  const checked=jsGet(options,'recursive')
  if(checked.kind!=='boolean')jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "options.recursive" property must be of type boolean. Received '+jsNodeReceived(checked)))
 }
 if(jsTruthy(jsGet(options,'recursive')))jsFault('t2p: recursive readdirSync needs the original traversal protocol')
}
function readdirSync(args:JsValue[]):JsValue {
 const raw=jsArg(args,1),input=jsArg(args,0)
 const wrapper=getOptions(raw),path=nodeFilesystemPath(input)
 nonRecursive(wrapper)
 if(nodeFilesystemHasAsar(path))return jsFault('t2p: readdirSync archive needs the packaged ASAR directory')
 const options=getOptions(raw)
 nodeFilesystemPath(input)
 nonRecursive(options)
 const encoding=jsGet(options,'encoding'),types=jsTruthy(jsGet(options,'withFileTypes'))
 if(encoding.kind!=='undefined'&&encoding.kind!=='null'&&(encoding.kind!=='string'||(encodingName(encoding.value)!=='utf8'&&encodingName(encoding.value)!=='utf-8')))return jsFault('t2p: readdirSync needs the selected name encoding')
 const reply=hostFilesystemListSync(path)
 if(reply.code!=='')return jsThrow(nodeFilesystemErrorFrom(nodeRenameErrors,reply.code,path,'scandir',true))
 if(jsTruthy(jsGet(options,'withFileTypes'))!==types)return jsFault('t2p: changed directory entry layout needs the native result conversion')
 return listedNames(reply,path,types)
}
export function jsNodeReaddirSyncBinding():JsValue {
 if(syncBinding.kind==='undefined')syncBinding=jsSourceCallable('',2,nodeReaddirSyncText,true,true,(callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue=>readdirSync(args))
 return syncBinding
}
