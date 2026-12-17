'use t2 static'
// fs/promises open, link, chmod, unlink, truncate and the FileHandle class of Node 24.21 under Electron
// 44.7.0 run as Node. Electron wraps open for archive paths; outside an archive
// it applies the original:
//   async function open(path, flags, mode) {
//     path = getValidatedPath(path); flagsNumber = stringToFlags(flags);
//     mode = parseFileMode(mode, 'mode', 0o666);
//     return new FileHandle(await PromisePrototypeThen(binding.openFileHandle(...), undefined, handleErrorFromBinding)); }
// Every operation goes through
//   async function fsCall(fn, handle, ...args) {
//     if (handle.fd === -1) throw EBADF 'file closed';
//     try { handle[kRef](); return await fn(handle, ...args); } finally { handle[kUnref](); } }
// so close() waits for the operations in flight. The native handle is the portable
// FileOpen key; fd is its number in the descriptor table the synchronous API uses.
// The handle's private symbol slots live in FileHandleState. Streams, vectored and
// positional transfers, readFile, mode, owner and time changes keep named boundaries.
import {type JsValue,type JsObject,jsUndefined,jsNull,jsString,jsNumber,jsArg,jsCall,jsCallSource,jsGet,jsSet,jsThrow,jsFault,jsErrorNew,
 jsErrorClass,jsTypeErrorClass,jsRangeErrorClass,jsSourceCallable,jsSourceAsyncFunction,jsObjectValue,newObject,jsThrowTypeError,jsToString,
 jsFunctionWithArity,defineData,defineDataKey,defineAccessor,jsWellKnownSymbol} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {type PromiseCapability,jsPromiseCapability,jsPromiseAwait,jsPromiseThenIntrinsic,jsPromiseFinallyIntrinsic,jsPromiseResolveIntrinsic} from './promise.ts'
import {type HostFilesystemRequest,type HostFilesystemReply,type HostPathIdentityReply,hostFilesystemOpen,hostFilesystemOpenComplete,hostFilesystemRead,hostFilesystemReadComplete,hostFilesystemWriteRange,
 hostFilesystemSyncStart,hostFilesystemClose,hostFilesystemComplete,hostFilesystemFileStatus,hostFilesystemFileTruncate,hostFilesystemLink,hostFilesystemChangeMode,hostFilesystemUnlink} from './host_filesystem.ts'
import {nodeFilesystemPath,nodeFilesystemNamedPath,nodeFilesystemErrorFrom,nodeFilesystemDestinationError,nodeFilesystemStart,nodeFilesystemHasAsar,nodeFilesystemAsyncFunction} from './node_filesystem_common.ts'
import {nodeFilesystemFlags,nodeFilesystemMode,nodeFilesystemNamedMode} from './node_fs_options.ts'
import {nodeWriteOptions,nodeWriteSignal,nodeWriteFlush,nodeWriteEncoding} from './node_write_options.ts'
import {nodeRenameErrors} from './node_rename_metadata.ts'
import {jsNodeFilesystemSubmitJob,jsNodeFilesystemSubmit} from './node_filesystem_tasks.ts'
import {nodeStatsFromIdentity,nodeBigIntStatsFromIdentity} from './node_fs_stats.ts'
import {nodeRegisterDescriptor,nodeReleaseDescriptor} from './node_fs_sync.ts'
import {jsNodeChunkBytes,jsNodeIsByteView,jsNodeByteViewWrite} from './node_web_crypto.ts'
import {jsNodeStreamEmitter} from './node_readable.ts'
import {utf8Encode} from './utf8.ts'
import {electronNodeOpenText} from './node_watch_metadata.ts'
import {type NodeFileHandleMember,nodeFileHandleMembers,nodeFileHandleClassText,nodeFileHandleCloseText,nodeLinkPromisesText,nodeChmodPromisesText,nodeUnlinkPromisesText,nodeTruncatePromisesText} from './node_file_handle_metadata.ts'

declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V

/** [kHandle], [kFd], [kRefs], [kClosePromise], and [kCloseResolve] with [kCloseReject]. */
interface FileHandleState {readonly file:HostFilesystemRequest;fd:number;refs:number;closing:JsValue;waiting:PromiseCapability[]}
const states=weakMapNewIntrinsic<JsObject,FileHandleState>()
const noState:FileHandleState={file:{low:0,high:0},fd:-1,refs:0,closing:jsUndefined(),waiting:[]}
let prototype:JsValue=jsUndefined(),openValue:JsValue=jsUndefined(),linkValue:JsValue=jsUndefined(),chmodValue:JsValue=jsUndefined(),unlinkValue:JsValue=jsUndefined(),truncateValue:JsValue=jsUndefined()

function resolve(target:PromiseCapability,value:JsValue):void {jsCall(target.resolve,jsUndefined(),[value])}
function reject(target:PromiseCapability,error:JsValue):void {jsCall(target.reject,jsUndefined(),[error])}
function reaction(body:(value:JsValue)=>void):JsValue {
 return jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{body(jsArg(args,0));return jsUndefined()})
}
/** PromisePrototypeThen(binding(...), undefined, handleErrorFromBinding). */
function handled(native:PromiseCapability):JsValue {
 return jsPromiseThenIntrinsic(native.promise,jsUndefined(),jsFunctionWithArity('handleErrorFromBinding',1,(self:JsValue,args:JsValue[]):JsValue=>jsThrow(jsArg(args,0))))
}
/** Await in an async function whose promise is out; next throwing rejects out. */
function awaited(promise:JsValue,out:PromiseCapability,next:(value:JsValue)=>void):void {
 jsPromiseAwait(promise,reaction((value:JsValue):void=>{
  try{next(value)}catch(error){reject(out,error as JsValue)}
 }),reaction((error:JsValue):void=>reject(out,error)))
}
function failure(code:string,syscall:string):JsValue {return nodeFilesystemErrorFrom(nodeRenameErrors,code,'',syscall,false)}
function outOfRange(name:string,expected:string,received:string):void {
 jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE',`The value of "${name}" is out of range. It must be ${expected}. Received ${received}`))
}
/** validateInteger(value, name, minimum). */
function integer(value:JsValue,name:string,minimum:number):number {
 if(value.kind!=='number'){jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "${name}" argument must be of type number. Received ${jsNodeReceived(value)}`));return 0}
 if(value.value%1!==0)outOfRange(name,'an integer',jsToString(value))
 if(value.value<minimum||value.value>9007199254740991)outOfRange(name,`>= ${jsToString(jsNumber(minimum))} && <= 9007199254740991`,jsToString(value))
 return value.value
}
function stateOf(self:JsValue):FileHandleState {
 if(self.kind==='object'&&weakMapHasIntrinsic(states,self.value))return weakMapGetIntrinsic(states,self.value,noState)
 jsFault('t2p: handle must be an instance of FileHandle');return noState
}

/** this[kHandle].close(): the descriptor number is free once the native close is queued. */
function closeNative(state:FileHandleState,fd:number):JsValue {
 const native=jsPromiseCapability()
 nodeReleaseDescriptor(fd)
 jsNodeFilesystemSubmit(hostFilesystemClose(state.file),(reply:HostFilesystemReply):void=>{
  if(reply.code==='')resolve(native,jsUndefined());else reject(native,failure(reply.code,'close'))
 })
 return native.promise
}
/** SafePromisePrototypeFinally(promise, () => { this[kClosePromise] = undefined; }). */
function closedPromise(state:FileHandleState,promise:JsValue):JsValue {
 const safe=jsPromiseCapability();jsPromiseThenIntrinsic(promise,safe.resolve,safe.reject)
 const final=jsPromiseFinallyIntrinsic(safe.promise,jsFunctionWithArity('',0,(self:JsValue,args:JsValue[]):JsValue=>{state.closing=jsUndefined();state.waiting=[];return jsUndefined()}))
 const out=jsPromiseCapability();jsPromiseThenIntrinsic(final,out.resolve,out.reject)
 return out.promise
}
function closeCall(self:JsValue,state:FileHandleState):JsValue {
 if(state.fd===-1)return jsPromiseResolveIntrinsic(jsUndefined())
 if(state.closing.kind!=='undefined')return state.closing
 state.refs--
 if(state.refs===0){
  const fd=state.fd
  state.fd=-1
  state.closing=closedPromise(state,closeNative(state,fd))
 }else{
  const waiting=jsPromiseCapability()
  state.waiting=[waiting]
  state.closing=closedPromise(state,waiting.promise)
 }
 jsCallSource(jsGet(self,'emit'),self,[jsString('close')],'this.emit',true)
 return state.closing
}
function unref(state:FileHandleState):void {
 state.refs--
 if(state.refs!==0)return
 const fd=state.fd,waiting=state.waiting
 state.fd=-1
 const closed=closeNative(state,fd)
 if(waiting.length===1)jsPromiseThenIntrinsic(closed,waiting[0].resolve,waiting[0].reject)
}
function fsCall(self:JsValue,name:string,body:(state:FileHandleState)=>JsValue):JsValue {
 const out=jsPromiseCapability()
 try{
  const state=stateOf(self)
  if(state.fd===-1){
   const error=jsErrorNew(jsErrorClass(),'file closed')
   jsSet(error,'code',jsString('EBADF'));jsSet(error,'syscall',jsString(name))
   reject(out,error);return out.promise
  }
  state.refs++
  jsPromiseAwait(body(state),reaction((value:JsValue):void=>{unref(state);resolve(out,value)}),reaction((error:JsValue):void=>{unref(state);reject(out,error)}))
 }catch(error){reject(out,error as JsValue)}
 return out.promise
}
/** An async operation: its body throws into the returned promise. */
function operation(body:(out:PromiseCapability)=>void):JsValue {
 const out=jsPromiseCapability()
 try{body(out)}catch(error){reject(out,error as JsValue)}
 return out.promise
}

function sync(state:FileHandleState):JsValue {
 return operation((out:PromiseCapability):void=>{
  const native=jsPromiseCapability()
  jsNodeFilesystemSubmit(hostFilesystemSyncStart(state.file),(reply:HostFilesystemReply):void=>{
   if(reply.code==='')resolve(native,jsUndefined());else reject(native,failure(reply.code,'fsync'))
  })
  awaited(handled(native),out,(value:JsValue):void=>resolve(out,value))
 })
}
function truncate(state:FileHandleState,raw:JsValue):JsValue {
 return operation((out:PromiseCapability):void=>{
  const length=raw.kind==='undefined'?0:integer(raw,'len',-9007199254740991),native=jsPromiseCapability()
  const request=hostFilesystemFileTruncate(state.file,length<0?0:length)
  jsNodeFilesystemSubmitJob(request,():void=>{
   const reply=hostFilesystemReadComplete(request)
   if(reply.code==='')resolve(native,jsUndefined());else reject(native,failure(reply.code,'ftruncate'))
  })
  awaited(handled(native),out,(value:JsValue):void=>resolve(out,value))
 })
}
/** The decimal words of a host file status. */
function words(data:number[]):number[] {
 const result:number[]=[]
 let value=0
 for(let i=0;i<data.length;i++)if(data[i]===32){result.push(value);value=0}else value=value*10+data[i]-48
 result.push(value)
 return result
}
function status(state:FileHandleState,options:JsValue):JsValue {
 return operation((out:PromiseCapability):void=>{
  const wide=options.kind==='undefined'?jsUndefined():jsGet(options,'bigint'),native=jsPromiseCapability()
  const request=hostFilesystemFileStatus(state.file)
  let answer:number[]=[]
  jsNodeFilesystemSubmitJob(request,():void=>{
   const reply=hostFilesystemReadComplete(request)
   if(reply.code===''){answer=words(reply.data);resolve(native,jsUndefined())}
   else reject(native,failure(reply.code,'fstat'))
  })
  awaited(handled(native),out,(ignored:JsValue):void=>{
   const stat:number[]=[]
   for(let i=5;i<answer.length;i++)stat.push(answer[i])
   const identity:HostPathIdentityReply={ready:true,code:'',message:'',count:0,stage:'',closeCode:'',closeMessage:'',nativeIdentity:'',closeIdentity:'',
    mode:answer[0],deviceLow:answer[1],deviceHigh:answer[2],inodeLow:answer[3],inodeHigh:answer[4],stat}
   resolve(out,wide.kind==='boolean'&&wide.value?nodeBigIntStatsFromIdentity(identity):nodeStatsFromIdentity(identity,true))
  })
 })
}
function result(key:string,count:number,buffer:JsValue):JsValue {
 const value=newObject(jsNull(),{kind:'ordinary'})
 defineData(value,key,jsNumber(count),true,true,true);defineData(value,'buffer',buffer,true,true,true)
 return jsObjectValue(value)
}
function read(state:FileHandleState,buffer:JsValue,rawOffset:JsValue,rawLength:JsValue,rawPosition:JsValue):JsValue {
 return operation((out:PromiseCapability):void=>{
  if(!jsNodeIsByteView(buffer)||rawOffset.kind==='object'){jsFault('t2p: FileHandle.read options are not translated yet');return}
  const size=jsGet(buffer,'byteLength')
  const available=size.kind==='number'?size.value:0
  const offset=rawOffset.kind==='undefined'||rawOffset.kind==='null'?0:integer(rawOffset,'offset',0)
  const length=rawLength.kind==='undefined'||rawLength.kind==='null'?available-offset:rawLength.kind==='number'?rawLength.value:-1
  if(rawPosition.kind!=='undefined'&&rawPosition.kind!=='null'&&!(rawPosition.kind==='number'&&rawPosition.value===-1)){jsFault('t2p: FileHandle.read at a position needs its native positional read');return}
  if(length===0){resolve(out,result('bytesRead',0,buffer));return}
  if(length<0||length%1!==0||available===0||length>1048576){jsFault('t2p: this FileHandle.read length needs its original validation');return}
  if(length>available-offset)outOfRange('length',`<= ${jsToString(jsNumber(available-offset))}`,jsToString(jsNumber(length)))
  const native=jsPromiseCapability(),request=hostFilesystemRead(state.file,length)
  let count=0
  jsNodeFilesystemSubmitJob(request,():void=>{
   const reply=hostFilesystemReadComplete(request)
   if(reply.code!==''){reject(native,failure(reply.code,'read'));return}
   count=reply.data.length
   jsNodeByteViewWrite(buffer,offset,reply.data)
   resolve(native,jsNumber(count))
  })
  awaited(handled(native),out,(ignored:JsValue):void=>resolve(out,result('bytesRead',count,buffer)))
 })
}
/** write(handle, data, offset, length) of writeFileHandle; the count arrives through written. */
function writeChunk(state:FileHandleState,bytes:number[],offset:number,length:number,written:(count:number)=>void):JsValue {
 return operation((out:PromiseCapability):void=>{
  const native=jsPromiseCapability()
  jsNodeFilesystemSubmit(hostFilesystemWriteRange(state.file,bytes,offset,length),(reply:HostFilesystemReply):void=>{
   if(reply.code===''){written(reply.count);resolve(native,jsUndefined())}else reject(native,failure(reply.code,'write'))
  })
  awaited(handled(native),out,(value:JsValue):void=>resolve(out,value))
 })
}
function writeFrom(state:FileHandleState,bytes:number[],offset:number,signal:JsValue,out:PromiseCapability):void {
 nodeWriteSignal(signal)
 const remaining=bytes.length-offset
 let count=0
 awaited(writeChunk(state,bytes,offset,remaining<524288?remaining:524288,(value:number):void=>{count=value}),out,(ignored:JsValue):void=>{
  if(offset+count>=bytes.length)resolve(out,jsUndefined());else writeFrom(state,bytes,offset+count,signal,out)
 })
}
function writeFile(state:FileHandleState,data:JsValue,rawOptions:JsValue):JsValue {
 return operation((out:PromiseCapability):void=>{
  const options=nodeWriteOptions(rawOptions)
  jsGet(options,'flag')
  nodeWriteFlush(jsGet(options,'flush'))
  let bytes:number[]=[]
  if(jsNodeIsByteView(data))bytes=jsNodeChunkBytes(data)
  else if(data.kind==='string'){nodeWriteEncoding(jsGet(options,'encoding'));bytes=utf8Encode(data.value)}
  else if(data.kind==='object'){jsFault('t2p: FileHandle.writeFile of an iterable is not translated yet');return}
  else jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "data" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received ${jsNodeReceived(data)}`))
  const signal=jsGet(options,'signal')
  nodeWriteSignal(signal)
  // return writeFileHandle(...): the outer promise follows the inner one.
  resolve(out,operation((inner:PromiseCapability):void=>{
   if(bytes.length===0)resolve(inner,jsUndefined());else writeFrom(state,bytes,0,signal,inner)
  }))
 })
}

function memberCall(key:string,self:JsValue,args:JsValue[]):JsValue {
 if(key==='sync')return fsCall(self,'fsync',sync)
 if(key==='stat')return fsCall(self,'fstat',(state:FileHandleState):JsValue=>status(state,jsArg(args,0)))
 if(key==='truncate')return fsCall(self,'ftruncate',(state:FileHandleState):JsValue=>truncate(state,jsArg(args,0)))
 if(key==='read')return fsCall(self,'read',(state:FileHandleState):JsValue=>read(state,jsArg(args,0),jsArg(args,1),jsArg(args,2),jsArg(args,3)))
 if(key==='writeFile'||key==='appendFile')return fsCall(self,'writeFile',(state:FileHandleState):JsValue=>writeFile(state,jsArg(args,0),jsArg(args,1)))
 if(key==='fd')return jsNumber(stateOf(self).fd)
 return jsFault('t2p: FileHandle.'+key+' is not translated yet')
}
function disposeCall(self:JsValue):JsValue {
 const out=jsPromiseCapability()
 try{awaited(jsCallSource(jsGet(self,'close'),self,[],'this.close',true),out,(value:JsValue):void=>resolve(out,jsUndefined()))}
 catch(error){reject(out,error as JsValue)}
 return out.promise
}
function handlePrototype():JsValue {
 if(prototype.kind!=='undefined')return prototype
 const emitter=jsNodeStreamEmitter()
 const type=jsSourceCallable('FileHandle',1,nodeFileHandleClassText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
  if(newTarget.kind==='undefined')return jsThrowTypeError("Class constructor FileHandle cannot be invoked without 'new'")
  return jsFault('t2p: constructing a FileHandle needs its native handle')
 })
 const proto=jsGet(type,'prototype')
 if(type.kind!=='object'||proto.kind!=='object')return jsFault('t2p: FileHandle storage unavailable')
 type.value.proto=emitter.value;proto.value.proto=emitter.prototype
 const rows=nodeFileHandleMembers()
 for(let i=0;i<rows.length;i++)defineMember(proto.value,rows[i])
 prototype=proto
 return proto
}
function defineMember(target:JsObject,row:NodeFileHandleMember):void {
 const key=row.key
 if(key==='constructor')return
 const value=key==='@@asyncDispose'?jsSourceAsyncFunction(row.name,row.length,row.text,(self:JsValue,args:JsValue[]):JsValue=>disposeCall(self))
  :jsSourceCallable(row.name,row.length,row.text,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>memberCall(key,self,args))
 if(row.getter)defineAccessor(target,key,value,jsUndefined(),row.enumerable)
 else defineDataKey(target,key==='@@asyncDispose'?jsWellKnownSymbol('asyncDispose'):jsString(key),value,row.enumerable,row.writable,row.configurable)
}
/** new FileHandle(filehandle). */
function newHandle(file:HostFilesystemRequest):JsValue {
 const object=newObject(handlePrototype(),{kind:'ordinary'}),value=jsObjectValue(object)
 const state:FileHandleState={file,fd:nodeRegisterDescriptor(file),refs:1,closing:jsUndefined(),waiting:[]}
 jsCallSource(jsNodeStreamEmitter().value,value,[],'EventEmitter',true)
 defineData(object,'close',jsSourceCallable('close',0,nodeFileHandleCloseText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>closeCall(value,state)),true,true,true)
 weakMapSetIntrinsic(states,object,state)
 return value
}
function openCall(args:JsValue[]):JsValue {
 const raw=jsArg(args,0)
 if(raw.kind==='string'&&nodeFilesystemHasAsar(raw.value))return jsFault('t2p: original Electron ASAR open is not admitted')
 return operation((out:PromiseCapability):void=>{
  const path=nodeFilesystemPath(raw),rawFlags=jsArg(args,1)
  const flags=nodeFilesystemFlags(rawFlags.kind==='undefined'||rawFlags.kind==='null'?jsString('r'):rawFlags),mode=nodeFilesystemMode(jsArg(args,2),438)
  nodeFilesystemStart()
  const native=jsPromiseCapability(),request=hostFilesystemOpen(path,flags,mode)
  let file:HostFilesystemRequest={low:0,high:0}
  jsNodeFilesystemSubmitJob(request,():void=>{
   const reply=hostFilesystemOpenComplete(request)
   if(reply.code===''){file={low:reply.low,high:reply.high};resolve(native,jsUndefined())}
   else reject(native,nodeFilesystemErrorFrom(nodeRenameErrors,reply.code,path,'open',true))
  })
  awaited(handled(native),out,(ignored:JsValue):void=>resolve(out,newHandle(file)))
 })
}
export function jsElectronNodeOpenBinding():JsValue {
 if(openValue.kind==='undefined')openValue=jsSourceCallable('',0,electronNodeOpenText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>openCall(args))
 return openValue
}
export function jsElectronNodeChmodPromises():JsValue {
 if(chmodValue.kind==='undefined')chmodValue=nodeFilesystemAsyncFunction('chmod',2,nodeChmodPromisesText,(args:JsValue[],native:PromiseCapability):void=>{
  const path=nodeFilesystemPath(jsArg(args,0)),mode=nodeFilesystemNamedMode(jsArg(args,1),jsUndefined(),'mode')
  nodeFilesystemStart()
  jsNodeFilesystemSubmit(hostFilesystemChangeMode(path,mode),(reply:HostFilesystemReply):void=>{
   if(reply.code==='')resolve(native,jsUndefined())
   else reject(native,nodeFilesystemErrorFrom(nodeRenameErrors,reply.code,path,'chmod',true))
  })
 })
 return chmodValue
}
export function jsElectronNodeUnlinkPromises():JsValue {
 if(unlinkValue.kind==='undefined')unlinkValue=nodeFilesystemAsyncFunction('unlink',1,nodeUnlinkPromisesText,(args:JsValue[],native:PromiseCapability):void=>{
  const path=nodeFilesystemPath(jsArg(args,0))
  nodeFilesystemStart()
  jsNodeFilesystemSubmit(hostFilesystemUnlink(path),(reply:HostFilesystemReply):void=>{
   if(reply.code==='')resolve(native,jsUndefined())
   else reject(native,nodeFilesystemErrorFrom(nodeRenameErrors,reply.code,path,'unlink',true))
  })
 })
 return unlinkValue
}
/** handleFdClose: close after the operation settles, which decides the outcome. */
function closedAfter(promise:JsValue,handle:JsValue,state:FileHandleState):JsValue {
 const out=jsPromiseCapability()
 const close=(next:()=>void,failed:(error:JsValue)=>void):void=>{
  jsPromiseThenIntrinsic(closeCall(handle,state),reaction((ignored:JsValue):void=>next()),reaction(failed))
 }
 jsPromiseThenIntrinsic(promise,reaction((value:JsValue):void=>close(():void=>resolve(out,value),(error:JsValue):void=>reject(out,error))),
  reaction((error:JsValue):void=>close(():void=>reject(out,error),(ignored:JsValue):void=>{jsFault('t2p: fs/promises.truncate with a failing close needs its original AggregateError')})))
 return out.promise
}
export function jsElectronNodeTruncatePromises():JsValue {
 if(truncateValue.kind==='undefined')truncateValue=jsSourceAsyncFunction('truncate',1,nodeTruncatePromisesText,(self:JsValue,args:JsValue[]):JsValue=>operation((out:PromiseCapability):void=>{
  awaited(openCall([jsArg(args,0),jsString('r+')]),out,(handle:JsValue):void=>{
   const state=stateOf(handle)
   resolve(out,closedAfter(truncate(state,jsArg(args,1)),handle,state))
  })
 }))
 return truncateValue
}
export function jsElectronNodeLinkPromises():JsValue {
 if(linkValue.kind==='undefined')linkValue=nodeFilesystemAsyncFunction('link',2,nodeLinkPromisesText,(args:JsValue[],native:PromiseCapability):void=>{
  const existing=nodeFilesystemNamedPath(jsArg(args,0),'existingPath'),path=nodeFilesystemNamedPath(jsArg(args,1),'newPath')
  nodeFilesystemStart()
  jsNodeFilesystemSubmit(hostFilesystemLink(existing,path),(reply:HostFilesystemReply):void=>{
   if(reply.code==='')resolve(native,jsUndefined())
   else reject(native,nodeFilesystemDestinationError(nodeRenameErrors,reply.code,existing,path,'link'))
  })
 })
 return linkValue
}
