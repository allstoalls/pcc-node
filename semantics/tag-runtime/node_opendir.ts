'use t2 static'
// fs/promises opendir and Dir.close() for Electron 44.7.0 run as Node 24.21.0
// (the Harness backend). Electron's ASAR support leaves opendir alone, so
// fs.promises.opendir is Node 24.21's promisify(opendir) over
//   function opendir(path, options, callback) {
//     callback = typeof options === 'function' ? options : callback;
//     validateFunction(callback, 'callback');
//     path = getValidatedPath(path);
//     options = getOptions(options, { encoding: 'utf8' });
//     function opendirCallback(error, handle) {
//       if (error) callback(error); else callback(null, new Dir(handle, path, options)); }
//     const req = new FSReqCallback(); req.oncomplete = opendirCallback;
//     dirBinding.opendir(path, options.encoding, req); }
// The native handle is the portable FileOpen ExistingDirectory key, opened as
// opendir(3) opens; FileClose is closedir. Dir keeps its handle, path and closed
// flag in private fields, held here per instance. Reading entries, closeSync,
// entries/async iteration and disposal keep named boundaries.
import {type JsValue,type JsObject,jsUndefined,jsNull,jsString,jsNumber,jsArg,jsCall,jsGet,jsSet,jsThrow,jsFault,
 jsTypeof,jsTruthy,jsTypeErrorClass,jsErrorClass,jsSourceCallable,jsObjectNew,jsObjectValue,newObject,jsHasProperty,
 jsCopyDataProperties,jsThrowTypeError,jsFunctionWithArity,defineData,defineDataKey,defineAccessor,jsRegisteredSymbol,jsWellKnownSymbol} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {jsPromiseCapability,jsPromiseRejectIntrinsic} from './promise.ts'
import {type HostFilesystemRequest,hostFilesystemOpenDirectory,hostFilesystemOpenComplete,hostFilesystemClose,hostFilesystemComplete} from './host_filesystem.ts'
import {nodeFilesystemPath,nodeFilesystemErrorFrom,nodeFilesystemStart} from './node_filesystem_common.ts'
import {jsNodeFilesystemSubmitJob} from './node_filesystem_tasks.ts'
import {nodeRenameErrors} from './node_rename_metadata.ts'
import {validEncoding} from './node_fs_options.ts'
import {jsNodeNextTick} from './node_ticks.ts'
import {jsInstallNodeSession} from './node_session.ts'
import {type NodeDirMember,nodeDirMembers,nodeDirClassText,nodeOpendirText,nodeOpendirCallbackText} from './node_dir_metadata.ts'

declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V

/** Dir's #handle, #path and #closed. */
interface DirState {readonly path:string;readonly file:HostFilesystemRequest;closed:boolean}
const states=weakMapNewIntrinsic<JsObject,DirState>()
const noState:DirState={path:'',file:{low:0,high:0},closed:true}
interface DirRealm {dir:JsValue;prototype:JsValue;opendir:JsValue}
const realms:DirRealm[]=[]

function member(key:string):NodeDirMember {
 const rows=nodeDirMembers()
 for(let i=0;i<rows.length;i++)if(rows[i].key===key)return rows[i]
 jsFault('t2p: Dir metadata is missing '+key)
 return rows[0]
}
function closedError():JsValue {return jsNodeError(jsErrorClass(),'ERR_DIR_CLOSED','Directory handle was closed')}
function callbackType(value:JsValue):void {
 jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "callback" argument must be of type function. Received '+jsNodeReceived(value)))
}
/** The private-field brand check: `this.#closed` on anything but a Dir throws V8's TypeError. */
function stateOf(self:JsValue,field:string):DirState {
 if(self.kind==='object'&&weakMapHasIntrinsic(states,self.value))return weakMapGetIntrinsic(states,self.value,noState)
 jsThrowTypeError('Cannot read private member #'+field+' from an object whose class did not declare it')
 return noState
}

/** internal/fs/utils getOptions(options, { encoding: 'utf8' }). */
function getOptions(raw:JsValue):JsValue {
 if(raw.kind==='undefined'||raw.kind==='null'||jsTypeof(raw)==='function'){const defaults=jsObjectNew();jsSet(defaults,'encoding',jsString('utf8'));return defaults}
 let options:JsValue=raw
 if(raw.kind==='string'){options=jsObjectNew();jsSet(options,'encoding',jsString('utf8'));jsSet(options,'encoding',raw)}
 else if(raw.kind!=='object')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "options" argument must be one of type string or object. Received '+jsNodeReceived(raw)))
 const encoding=jsGet(options,'encoding')
 if(!(encoding.kind==='string'&&encoding.value==='buffer'))validEncoding(jsGet(options,'encoding'))
 if(jsGet(options,'signal').kind!=='undefined'){
  // validateAbortSignal(options.signal, 'options.signal')
  const signal=jsGet(options,'signal')
  if(signal.kind!=='undefined'&&(signal.kind!=='object'||jsTypeof(signal)==='function'||!jsHasProperty(signal,'aborted')))
   return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "options.signal" property must be an instance of AbortSignal. Received '+jsNodeReceived(signal)))
 }
 return options
}

/** opendir(path, options, callback) up to the native request; throws synchronously as the original does. */
function opendirCore(r:DirRealm,rawPath:JsValue,rawOptions:JsValue,rawCallback:JsValue):void {
 const callback=jsTypeof(rawOptions)==='function'?rawOptions:rawCallback
 if(jsTypeof(callback)!=='function'){callbackType(callback);return}
 const path=nodeFilesystemPath(rawPath)
 const options=getOptions(rawOptions)
 // dirBinding.opendir(path, options.encoding, req) reads the encoding once more.
 jsGet(options,'encoding')
 nodeFilesystemStart()
 const request=hostFilesystemOpenDirectory(path)
 jsNodeFilesystemSubmitJob(request,():void=>{
  const reply=hostFilesystemOpenComplete(request)
  if(!reply.ready){jsFault('t2p: opendir completion is not ready');return}
  if(reply.code!==''){jsCall(callback,jsUndefined(),[nodeFilesystemErrorFrom(nodeRenameErrors,reply.code,path,'opendir',true)]);return}
  const dir=newDir(r,path,{low:reply.low,high:reply.high},options)
  jsCall(callback,jsUndefined(),[jsNull(),dir])
 })
}
/** new Dir(handle, path, options): this.#options = {bufferSize: 32, ...getOptions(options)},
 * then validateUint32(bufferSize, 'options.bufferSize', true). A failure closes the
 * handle and throws from the native completion, an uncaught exception in Node. */
function newDir(r:DirRealm,path:string,file:HostFilesystemRequest,options:JsValue):JsValue {
 let valid=false
 try{
  const copy=jsObjectNew()
  jsSet(copy,'bufferSize',jsNumber(32))
  jsCopyDataProperties(copy,getOptions(options))
  const size=jsGet(copy,'bufferSize')
  valid=size.kind==='number'&&size.value%1===0&&size.value>=1&&size.value<=4294967295
 }catch(error){valid=false}
 if(!valid)return jsFault('t2p: an invalid Dir option throws an uncaught exception from the opendir completion')
 if(r.prototype.kind!=='object')return jsFault('t2p: Dir.prototype is unavailable')
 const object=newObject(r.prototype,{kind:'ordinary'})
 weakMapSetIntrinsic(states,object,{path,file,closed:false})
 return jsObjectValue(object)
}

/** Dir.prototype.close(callback). Without a callback it returns
 * this.#closePromisified(), promisify(close) bound to the Dir. */
function closeCall(self:JsValue,args:JsValue[]):JsValue {
 const callback=jsArg(args,0)
 if(callback.kind==='undefined'){
  const state=stateOf(self,'closed')
  if(state.closed)return jsPromiseRejectIntrinsic(closedError())
  const result=jsPromiseCapability()
  try{closeWith(self,state,result.resolve,result.reject,true)}
  catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
  return result.promise
 }
 if(jsTypeof(callback)!=='function'){callbackType(callback);return jsUndefined()}
 const state=stateOf(self,'closed')
 if(state.closed){
  // process.nextTick(callback, new ERR_DIR_CLOSED())
  const error=closedError()
  jsInstallNodeSession()
  jsNodeNextTick(():void=>{jsCall(callback,jsUndefined(),[error])})
  return jsUndefined()
 }
 closeWith(self,state,callback,callback,false)
 return jsUndefined()
}
/** #closed = true, then this.#handle.close(req): closedir completes with
 * callback(null) or callback(err). The promisified form settles the promise. */
function closeWith(self:JsValue,state:DirState,done:JsValue,failed:JsValue,promised:boolean):void {
 state.closed=true
 nodeFilesystemStart()
 const request=hostFilesystemClose(state.file)
 jsNodeFilesystemSubmitJob(request,():void=>{
  const reply=hostFilesystemComplete(request)
  if(!reply.ready){jsFault('t2p: closedir completion is not ready');return}
  if(reply.code!==''){
   const error=nodeFilesystemErrorFrom(nodeRenameErrors,reply.code,'','closedir',false)
   jsCall(failed,jsUndefined(),[error]);return
  }
  if(promised)jsCall(done,jsUndefined(),[jsUndefined()])
  else jsCall(done,jsUndefined(),[jsNull()])
 })
}
function pathGet(self:JsValue,args:JsValue[]):JsValue {
 if(self.kind!=='object')return jsFault('t2p: a primitive Dir path receiver needs its private brand check diagnostic')
 // if (!(#path in this)) throw new ERR_INVALID_THIS('Dir')
 if(!weakMapHasIntrinsic(states,self.value))return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_THIS','Value of "this" must be of type Dir'))
 return jsString(weakMapGetIntrinsic(states,self.value,noState).path)
}
function boundary(key:string):(self:JsValue,args:JsValue[])=>JsValue {
 return (self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: Dir.'+key+' needs the original directory entry and disposal protocol')
}
function dirConstruct(newTarget:JsValue,args:JsValue[]):JsValue {
 if(newTarget.kind==='undefined')return jsThrowTypeError("Class constructor Dir cannot be invoked without 'new'")
 const handle=jsArg(args,0)
 if(handle.kind==='undefined'||handle.kind==='null')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_MISSING_ARGS','The "handle" argument must be specified'))
 return jsFault('t2p: constructing Dir needs its original native directory handle')
}

function wellKnown(description:string):JsValue {
 if(description==='Symbol.dispose')return jsWellKnownSymbol('dispose')
 if(description==='Symbol.asyncDispose')return jsWellKnownSymbol('asyncDispose')
 if(description==='Symbol.asyncIterator')return jsWellKnownSymbol('asyncIterator')
 return jsFault('t2p: Dir metadata names an unknown symbol key '+description)
}
function realm():DirRealm {
 if(realms.length>0)return realms[0]
 const ctor=member('constructor')
 const dir=jsSourceCallable(ctor.name,ctor.length,nodeDirClassText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>dirConstruct(newTarget,args))
 const prototype=jsGet(dir,'prototype')
 const r:DirRealm={dir,prototype,opendir:jsUndefined()}
 realms.push(r)
 // A class's prototype property is neither writable nor configurable.
 if(dir.kind==='object')defineData(dir.value,'prototype',prototype,false,false,false)
 if(prototype.kind==='object'){
  const rows=nodeDirMembers()
  let entries=jsUndefined()
  for(let i=0;i<rows.length;i++){
   const m=rows[i]
   if(m.key==='constructor')continue
   if(m.getter){
    defineAccessor(prototype.value,m.key,jsSourceCallable(m.name,m.length,m.text,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>pathGet(self,args)),jsUndefined(),m.enumerable)
    continue
   }
   let value=jsUndefined()
   // Dir.prototype[Symbol.asyncIterator] is the entries method itself.
   if(m.symbol&&m.key==='Symbol.asyncIterator')value=entries
   else if(m.key==='close')value=jsSourceCallable(m.name,m.length,m.text,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>closeCall(self,args))
   else{
    const run=boundary(m.key)
    value=jsSourceCallable(m.name,m.length,m.text,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>run(self,args))
   }
   if(m.key==='entries')entries=value
   if(m.symbol)defineDataKey(prototype.value,wellKnown(m.key),value,m.enumerable,m.writable,m.configurable)
   else defineData(prototype.value,m.key,value,m.enumerable,m.writable,m.configurable)
  }
 }
 // promisify(opendir): its own text, with the callback opendir's length, name
 // and prototype descriptors copied over, and promisify.custom naming itself.
 const callbackOpendir=jsSourceCallable('opendir',3,nodeOpendirCallbackText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
  opendirCore(r,jsArg(args,0),jsArg(args,1),jsArg(args,2));return jsUndefined()})
 const opendir=jsSourceCallable('opendir',3,nodeOpendirText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>opendirCall(r,args))
 if(opendir.kind==='object'){
  defineData(opendir.value,'prototype',jsGet(callbackOpendir,'prototype'),false,true,false)
  defineDataKey(opendir.value,jsRegisteredSymbol('nodejs.util.promisify.custom'),opendir,false,false,true)
 }
 r.opendir=opendir
 return r
}
/** promisify: append the settling callback and apply the original to the arguments. */
function opendirCall(r:DirRealm,args:JsValue[]):JsValue {
 const result=jsPromiseCapability()
 const settle=jsFunctionWithArity('',0,(self:JsValue,values:JsValue[]):JsValue=>{
  const error=jsArg(values,0)
  if(jsTruthy(error))jsCall(result.reject,jsUndefined(),[error])
  else jsCall(result.resolve,jsUndefined(),[jsArg(values,1)])
  return jsUndefined()
 })
 try{
  const all:JsValue[]=[]
  for(let i=0;i<args.length;i++)all.push(args[i])
  all.push(settle)
  opendirCore(r,jsArg(all,0),jsArg(all,1),jsArg(all,2))
 }catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
 return result.promise
}
export function jsElectronNodeOpendirBinding():JsValue {return realm().opendir}
