'use t2 static'
// Original UTF8 path/string profile. Source promises own continuations; native
// workers receive only host keys/bytes and never execute these callbacks.
import {jsNodeFileBuffer} from './node_buffer_boundary.ts'
import {type JsValue,jsUndefined,jsString,jsNumber,jsArg,jsCall,jsGet,jsSet,jsThrow,jsFault,jsIsCallable,jsTypeErrorClass,jsRangeErrorClass,jsFunctionWithArity,jsConstruct,jsArrayNew,objectPrototype,jsTruthy} from './core.ts'
import {type PromiseCapability,jsPromiseCapability,jsPromiseAwait,jsPromiseThenIntrinsic,jsPromiseFinallyIntrinsic,jsPromiseRejectIntrinsic,jsPromiseRequireHostProfile,jsAggregateErrorGlobal} from './promise.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {type HostFilesystemRequest,hostFilesystemOpen,hostFilesystemOpenComplete,hostFilesystemRead,hostFilesystemReadComplete,hostFilesystemWriteRange,hostFilesystemInspect,hostFilesystemInspectComplete,hostFilesystemSyncStart,hostFilesystemClose,hostFilesystemComplete} from './host_filesystem.ts'
import {jsNodeFilesystemSubmitJob} from './node_filesystem_tasks.ts'
import {nodeFilesystemPath,nodeFilesystemError,nodeFilesystemStart} from './node_filesystem_common.ts'
import {nodeFilesystemMode,nodeFilesystemFlags,encodingName} from './node_fs_options.ts'
import {nodeReadOptions,nodeReadTarget,nodeCheckAborted,nodeWriteOptions,nodeWriteSignal,nodeWriteFlush,nodeWriteEncoding} from './node_write_options.ts'
import {jsNodeChunkBytes,jsNodeIsByteView} from './node_web_crypto.ts'
import {type Utf8Decoder,utf8Decoder,utf8Decode,utf8Encode} from './utf8.ts'
interface FileState {file:HostFilesystemRequest;path:string;writing:boolean;binary:boolean;bytes:number[];offset:number;size:number;length:number;total:number;text:string;decoder:Utf8Decoder;signal:JsValue;operation:PromiseCapability}
function callback(body:(value:JsValue)=>JsValue):JsValue {return jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>body(jsArg(args,0)))}
function resolve(cap:PromiseCapability,value:JsValue):void {jsCall(cap.resolve,jsUndefined(),[value])}
function reject(cap:PromiseCapability,value:JsValue):void {jsCall(cap.reject,jsUndefined(),[value])}
function forward(promise:JsValue):JsValue {return jsPromiseThenIntrinsic(promise,jsUndefined(),callback((error:JsValue):JsValue=>jsThrow(error)))}
function awaitValue(promise:JsValue,success:(value:JsValue)=>JsValue,failure:(value:JsValue)=>JsValue):void {
 jsPromiseAwait(promise,callback(success),callback(failure))
}
// The decoder of readFileHandle: a falsy encoding keeps the bytes.
function readsBinary(encoding:JsValue):boolean {
 if(!jsTruthy(encoding))return true
 const name=encoding.kind==='string'?encodingName(encoding.value):''
 if(name==='buffer'){jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_UNKNOWN_ENCODING','Unknown encoding: buffer'));return true}
 if(name!=='utf8'&&name!=='utf-8')jsFault('t2p: filesystem text encoding requires its original codec')
 return false
}
function aggregate(inner:JsValue,outer:JsValue):JsValue {
 if(inner===outer)return outer
 const error=jsConstruct(jsAggregateErrorGlobal(),[jsArrayNew([outer,inner]),jsGet(outer,'message')])
 jsSet(error,'code',jsGet(outer,'code'));return error
}
function close(state:FileState):JsValue {
 jsPromiseRequireHostProfile()
 const native=jsPromiseCapability();const request=hostFilesystemClose(state.file)
 jsNodeFilesystemSubmitJob(request,():void=>{
  const reply=hostFilesystemComplete(request)
  if(!reply.ready)jsFault('t2p: close completion is not ready')
  if(reply.code==='')resolve(native,jsUndefined());else reject(native,nodeFilesystemError(reply.code,'','close',false))
 })
 // Node's SafePromisePrototypeFinally wraps both sides of a private promise.
 // Pristine hooks are required; no SafePromise value is exposed to source.
 const safe=jsPromiseCapability();jsPromiseThenIntrinsic(native.promise,safe.resolve,safe.reject)
 const final=jsPromiseFinallyIntrinsic(safe.promise,callback((value:JsValue):JsValue=>jsUndefined()))
 const out=jsPromiseCapability();jsPromiseThenIntrinsic(final,out.resolve,out.reject)
 return out.promise
}
// The private FileHandle retains its descriptor while its fsync worker is pending.
// Match the awaited binding result in fsync and the awaited fsync result in fsCall.
function syncFile(state:FileState):JsValue {
 const native=jsPromiseCapability(),request=hostFilesystemSyncStart(state.file)
 jsNodeFilesystemSubmitJob(request,():void=>{
  const reply=hostFilesystemComplete(request)
  if(!reply.ready)jsFault('t2p: fsync completion is not ready')
  if(reply.code==='')resolve(native,jsUndefined());else reject(native,nodeFilesystemError(reply.code,'','fsync',false))
 })
 const synced=jsPromiseCapability()
 jsPromiseAwait(forward(native.promise),synced.resolve,synced.reject)
 const handleCall=jsPromiseCapability()
 jsPromiseAwait(synced.promise,handleCall.resolve,handleCall.reject)
 return handleCall.promise
}
function withSync(state:FileState):JsValue {
 const out=jsPromiseCapability()
 const rejected=callback((error:JsValue):JsValue=>jsPromiseRejectIntrinsic(error))
 const chain=jsPromiseThenIntrinsic(state.operation.promise,
  callback((value:JsValue):JsValue=>jsPromiseThenIntrinsic(syncFile(state),callback((ignored:JsValue):JsValue=>value),rejected)),rejected)
 resolve(out,chain);return out.promise
}
function withClose(state:FileState,operation:JsValue):JsValue {
 const out=jsPromiseCapability()
 const chain=jsPromiseThenIntrinsic(operation,
  callback((value:JsValue):JsValue=>jsPromiseThenIntrinsic(close(state),callback((ignored:JsValue):JsValue=>value),jsUndefined())),
  callback((error:JsValue):JsValue=>jsPromiseThenIntrinsic(close(state),callback((ignored:JsValue):JsValue=>jsPromiseRejectIntrinsic(error)),callback((closeError:JsValue):JsValue=>jsPromiseRejectIntrinsic(aggregate(closeError,error))))))
 resolve(out,chain);return out.promise
}
// Each step of the original read rejects with an AbortError once the signal is aborted.
function readAborted(state:FileState):boolean {
 try{nodeCheckAborted(state.signal);return false}catch(error){reject(state.operation,error as JsValue);return true}
}
function readChunk(state:FileState):void {
 jsPromiseRequireHostProfile()
 if(readAborted(state))return
 const native=jsPromiseCapability();const request=hostFilesystemRead(state.file,state.length)
 let chunk:number[]=[]
 jsNodeFilesystemSubmitJob(request,():void=>{
  const reply=hostFilesystemReadComplete(request)
  if(!reply.ready)jsFault('t2p: read completion is not ready')
  chunk=reply.data
  if(reply.code==='')resolve(native,jsUndefined());else reject(native,nodeFilesystemError(reply.code,'','read',false))
 })
 awaitValue(forward(native.promise),(ignored:JsValue):JsValue=>{
  const count=chunk.length;state.total+=count
  const done=count===0||state.total===state.size||(count!==state.length&&state.size!==0)
  if(state.binary){
   if(state.bytes.length===0)state.bytes=chunk
   else for(let i=0;i<chunk.length;i++)state.bytes.push(chunk[i])
   if(done)resolve(state.operation,jsNodeFileBuffer(state.bytes))
  }else{
   state.text+=utf8Decode(state.decoder,chunk,done)
   if(done)resolve(state.operation,jsString(state.text))
  }
  if(!done)readChunk(state)
  return jsUndefined()
 },(error:JsValue):JsValue=>{reject(state.operation,error);return jsUndefined()})
}
function readBody(state:FileState):void {
 if(readAborted(state))return
 const native=jsPromiseCapability();const request=hostFilesystemInspect(state.file)
 let size=0
 jsNodeFilesystemSubmitJob(request,():void=>{
  const reply=hostFilesystemInspectComplete(request)
  if(!reply.ready)jsFault('t2p: fstat completion is not ready')
  size=reply.regular?reply.count:0
  if(reply.code==='')resolve(native,jsUndefined());else reject(native,nodeFilesystemError(reply.code,'','fstat',false))
 })
 awaitValue(forward(native.promise),(ignored:JsValue):JsValue=>{
  if(readAborted(state))return jsUndefined()
  state.size=size;state.length=size===0?65536:size<524288?size:524288
  if(size>2147483647){reject(state.operation,jsNodeError(jsRangeErrorClass(),'ERR_FS_FILE_TOO_LARGE',`File size (${size}) is greater than 2 GiB`));return jsUndefined()}
  readChunk(state);return jsUndefined()
 },(error:JsValue):JsValue=>{reject(state.operation,error);return jsUndefined()})
}
function writeChunk(state:FileState):void {
 jsPromiseRequireHostProfile()
 if(state.offset===state.bytes.length){resolve(state.operation,jsUndefined());return}
 const count=state.bytes.length-state.offset<524288?state.bytes.length-state.offset:524288
 const native=jsPromiseCapability();const request=hostFilesystemWriteRange(state.file,state.bytes,state.offset,count)
 let written=0
 jsNodeFilesystemSubmitJob(request,():void=>{
  const reply=hostFilesystemComplete(request)
  if(!reply.ready)jsFault('t2p: write completion is not ready')
  written=reply.count
  if(reply.code==='')resolve(native,jsUndefined());else reject(native,nodeFilesystemError(reply.code,'','write',false))
 })
 // The original async write helper returns the binding's mapped Promise.
 const helper=jsPromiseCapability()
 awaitValue(forward(native.promise),(ignored:JsValue):JsValue=>{resolve(helper,jsUndefined());return jsUndefined()},(error:JsValue):JsValue=>{reject(helper,error);return jsUndefined()})
 awaitValue(helper.promise,(ignored:JsValue):JsValue=>{
  if(written<=0||written>count)return jsFault('t2p: native write made invalid progress')
  state.offset+=written;writeChunk(state);return jsUndefined()
 },(error:JsValue):JsValue=>{reject(state.operation,error);return jsUndefined()})
}
// The inner async open validates after the caller has read options.mode.
// Validation errors reject this Promise; writeFile observes them through await.
function openState(state:FileState,rawPath:JsValue,rawFlag:JsValue,rawMode:JsValue):JsValue {
 const opened=jsPromiseCapability()
 try {
  state.path=nodeFilesystemPath(rawPath)
  const flag=nodeFilesystemFlags(rawFlag),mode=nodeFilesystemMode(rawMode,438)
  nodeFilesystemStart()
  const native=jsPromiseCapability(),request=hostFilesystemOpen(state.path,flag,mode)
  jsNodeFilesystemSubmitJob(request,():void=>{
   const reply=hostFilesystemOpenComplete(request)
   if(!reply.ready)jsFault('t2p: open completion is not ready')
   if(reply.code===''){state.file={low:reply.low,high:reply.high};resolve(native,jsUndefined())}
   else reject(native,nodeFilesystemError(reply.code,state.path,'open',true))
  })
  awaitValue(forward(native.promise),(ignored:JsValue):JsValue=>{resolve(opened,jsUndefined());return jsUndefined()},(error:JsValue):JsValue=>{reject(opened,error);return jsUndefined()})
 }catch(error){reject(opened,error as JsValue)}
 return opened.promise
}
export function jsNodeFileApiCall(writing:boolean,args:JsValue[]):JsValue {
 const out=jsPromiseCapability()
 try {
  jsPromiseRequireHostProfile()
  const rawOptions=jsArg(args,writing?2:1)
  let liveOptions=jsUndefined(),flagValue=jsString('r'),modeValue=jsNumber(438)
  let flush=false
  if(writing){
   liveOptions=nodeWriteOptions(rawOptions)
   const selected=jsGet(liveOptions,'flag');flagValue=jsTruthy(selected)?selected:jsString('w')
   flush=nodeWriteFlush(jsGet(liveOptions,'flush'))
  }else{
   liveOptions=nodeReadOptions(rawOptions)
   const selected=jsGet(liveOptions,'flag');if(jsTruthy(selected))flagValue=selected
   nodeCheckAborted(jsGet(liveOptions,'signal'))
  }
  let bytes:number[]=[],view=jsUndefined()
  if(writing){
   const value=jsArg(args,1)
   if(jsNodeIsByteView(value))view=value
   else if(value.kind!=='string'){
    if(value.kind==='object'||jsIsCallable(value))return jsFault('t2p: writeFile of an iterable is not translated yet')
    jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "data" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received ${jsNodeReceived(value)}`))
   }else{nodeWriteEncoding(jsGet(liveOptions,'encoding'));bytes=utf8Encode(value.value)}
   nodeWriteSignal(jsGet(liveOptions,'signal'))
   nodeWriteSignal(jsGet(liveOptions,'signal'))
   modeValue=jsGet(liveOptions,'mode')
  }
  const state:FileState={file:{low:0,high:0},path:'',writing,binary:false,bytes,offset:0,size:0,length:0,total:0,text:'',decoder:utf8Decoder(),signal:jsUndefined(),operation:jsPromiseCapability()}
  const selectedOptions=liveOptions,written=view
  awaitValue(openState(state,jsArg(args,0),flagValue,modeValue),(ignored:JsValue):JsValue=>{
   try {
    jsPromiseRequireHostProfile()
    if(writing){
     // The native continuation rereads both arguments after awaiting open.
     nodeWriteSignal(jsGet(selectedOptions,'signal'));jsGet(selectedOptions,'encoding')
     if(written.kind!=='undefined')state.bytes=jsNodeChunkBytes(written)
     writeChunk(state)
    }else{
    state.signal=jsGet(selectedOptions,'signal')
    const encoding=jsGet(selectedOptions,'encoding')
    let decoded=true
    try{state.binary=readsBinary(encoding);nodeReadTarget(selectedOptions)}catch(error){decoded=false;reject(state.operation,error as JsValue)}
    if(decoded)readBody(state)
   }
    resolve(out,withClose(state,flush?withSync(state):state.operation.promise))
   }catch(error){
    // No close chain has been installed yet in the original wrapper. The
    // provider retains its otherwise-unexposed lease until session retirement;
    // exact FileHandle GC observations remain outside this finite profile.
    reject(out,error as JsValue)
   }
   return jsUndefined()
  },(error:JsValue):JsValue=>{reject(out,error);return jsUndefined()})
 }catch(error){reject(out,error as JsValue)}
 return out.promise
}
