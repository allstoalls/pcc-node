'use t2 static'
// net.Socket over a child process pipe, as Node 24.21's lib/net.js,
// internal/streams/duplex.js, writable.js and destroy.js construct it under
// Electron 44.7.0 run as Node (internal/child_process createSocket(pipe, readable)):
// a Duplex whose readable side is node_readable.ts's byte mode and whose
// writable side is only ended, never written. Native bytes arrive through
// onStreamRead; EOF pushes null; 'end' hands over to endWritableNT, whose end()
// calls _final's shutdown (completed in a later task turn, as uv_shutdown is),
// then 'prefinish', 'finish', the joint autoDestroy and _destroy, which closes
// the Pipe handle and emits 'close' (hadError) in the close phase, as uv_close's
// callback does. The pipe keeps reading while push() reports backpressure (the
// native producer owns flow control).
// process.stdout over a pipe fd 1 is the writable-only Socket that
// internal/bootstrap/switches/is_main_thread.js's createWritableStdioStream
// makes. Its writes follow writable.js's _write, writeOrBuffer, onwrite and
// afterWrite with net.js's _writeGeneric; the native write completes
// synchronously, as uv_try_write does while the pipe has room. Buffered writes,
// cork, _writev, other encodings, construction by application code, timeouts,
// ref/unref, addresses and byte counters keep named boundaries.
import {type JsValue,type JsObject,jsUndefined,jsNull,jsString,jsNumber,jsBoolean,jsFault,jsGet,jsSet,jsGetKey,jsSetKey,jsTypeof,jsTruthy,
 jsObjectNew,jsSourceCallable,jsFunctionWithArity,jsHostObject,newObject,jsObjectValue,defineData,defineDataKey,defineAccessorKey,jsCallSource,
 jsWellKnownSymbol,jsSymbolDescribed,jsErrorClass,jsTypeErrorClass,jsArg,jsThrow,jsInstanceOf,jsSameValue} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {hostStdoutBytes,hostStdoutIsPipe,hostStdoutIsTerminal} from './host_process.ts'
import {utf8Encode} from './utf8.ts'
import {jsNodeChunkBytes} from './node_web_crypto.ts'
import {jsElectronNodeBuffer} from './node_buffer_boundary.ts'
import {jsNodeNextTick} from './node_ticks.ts'
import {type JsNodeTaskSource,jsNodeTaskSource,jsNodeTaskStart,jsNodeTaskPost,jsNodeTaskRef,jsNodeTaskClose} from './node_tasks.ts'
import {type RState,jsNodeReadableInitBytes,jsNodeReadableState,jsNodeReadablePushBytes,jsNodeReadablePrototype,jsNodeReadable,jsNodeStreamEmitter} from './node_readable.ts'
import {type NodeChildMember,nodeSocketCallable,nodeDuplexCallable,nodeSocketMembers,nodeDuplexMembers,nodeStdoutDestroyCallable} from './node_child_process_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V

// WritableState's kState bits and counters for unbuffered writes and end().
// A write callback of undefined stands for writable.js's nop.
interface AfterWriteTickInfo {count:number;cb:JsValue}
interface WState {
 ending:boolean;ended:boolean;finished:boolean;prefinished:boolean;finalCalled:boolean;destroyed:boolean;closed:boolean;closeEmitted:boolean
 errored:boolean;erroredValue:JsValue;errorEmitted:boolean;autoDestroy:boolean;emitClose:boolean;sync:boolean;pendingcb:number;writable:boolean
 onFinished:JsValue[]
 highWaterMark:number;length:number;writelen:number;writing:boolean;expectWriteCb:boolean;needDrain:boolean;afterWritePending:boolean
 writecb:JsValue;onwrite:JsValue;tick:AfterWriteTickInfo[]
}
const writableStates=weakMapNewIntrinsic<JsObject,WState>()
function writableState(autoDestroy:boolean,emitClose:boolean,writable:boolean):WState {
 return {ending:false,ended:false,finished:false,prefinished:false,finalCalled:false,destroyed:false,closed:false,closeEmitted:false,
  errored:false,erroredValue:{kind:'undefined'},errorEmitted:false,autoDestroy,emitClose,sync:true,pendingcb:0,writable,onFinished:[],
  highWaterMark:65536,length:0,writelen:0,writing:false,expectWriteCb:false,needDrain:false,afterWritePending:false,
  writecb:{kind:'undefined'},onwrite:{kind:'undefined'},tick:[]}
}
const noWritable:WState=writableState(false,false,false)
// A Pipe handle (PipeWrap) whose bytes the child owner delivers.
interface PipeState {socket:JsValue;reading:boolean;closed:boolean;bytesRead:number;source:JsNodeTaskSource;stdout:boolean}
const pipes=weakMapNewIntrinsic<JsObject,PipeState>()
const closedSource:JsNodeTaskSource={jobs:[],cursor:0,scheduled:false,receiving:false,referenced:false,open:false,owner:{kind:'undefined'},retire:():void=>{},provider:{kind:'jobs'},frame:{kind:'undefined'}}
const noPipe:PipeState={socket:{kind:'undefined'},reading:false,closed:true,bytesRead:0,source:closedSource,stdout:false}
// lib/net.js's module symbols, in the order a Socket's constructor assigns them.
interface NetSymbols {asyncId:JsValue;kHandle:JsValue;lastWriteQueueSize:JsValue;timeout:JsValue;kBuffer:JsValue;kBufferCb:JsValue;kBufferGen:JsValue
 kSetNoDelay:JsValue;kSetKeepAlive:JsValue;kSetKeepAliveInitialDelay:JsValue;kSetTOS:JsValue;kBytesRead:JsValue;kBytesWritten:JsValue}
interface NetRealm {socket:JsValue;socketPrototype:JsValue;duplex:JsValue;duplexPrototype:JsValue;kHandle:JsValue;symbols:NetSymbols;nextAsyncId:number;writeAfterFIN:JsValue}
const realms:NetRealm[]=[]

function boundary(message:string):JsValue {return jsFault('t2p: net.Socket '+message+' is not translated yet')}
function emit(stream:JsValue,args:JsValue[]):void {jsCallSource(jsGet(stream,'emit'),stream,args,'emit',true)}
function hasWritable(stream:JsValue):boolean {
 const holder=jsGet(stream,'_writableState')
 return holder.kind==='object'&&weakMapHasIntrinsic(writableStates,holder.value)
}
function writableOf(stream:JsValue):WState {
 const holder=jsGet(stream,'_writableState')
 if(holder.kind==='object'&&weakMapHasIntrinsic(writableStates,holder.value))return weakMapGetIntrinsic(writableStates,holder.value,noWritable)
 jsFault('t2p: a Duplex whose _writableState is not its WritableState needs the original writable protocol')
 return noWritable
}
function pipeOf(handle:JsValue):PipeState[] {
 const out:PipeState[]=[]
 if(handle.kind==='object'&&weakMapHasIntrinsic(pipes,handle.value))out.push(weakMapGetIntrinsic(pipes,handle.value,noPipe))
 return out
}
function handleOf(r:NetRealm,socket:JsValue):JsValue {return jsGetKey(socket,r.kHandle)}

// --- destroy.js for a Duplex (both states) ---
function checkError(err:JsValue,w:WState,rs:RState):void {
 if(!jsTruthy(err))return
 if(!w.errored){w.errored=true;w.erroredValue=err}
 if(!rs.errored){rs.errored=true;rs.erroredValue=err}
}
function emitCloseNT(self:JsValue):void {
 const w=writableOf(self),rs=jsNodeReadableState(self)
 w.closeEmitted=true;rs.closeEmitted=true
 if(w.emitClose||rs.emitClose)emit(self,[jsString('close')])
}
function emitErrorNT(self:JsValue,err:JsValue):void {
 const w=writableOf(self),rs=jsNodeReadableState(self)
 if(w.errorEmitted||rs.errorEmitted)return
 w.errorEmitted=true;rs.errorEmitted=true
 emit(self,[jsString('error'),err])
}
function destroy(self:JsValue,err:JsValue,cb:JsValue):JsValue {
 const w=writableOf(self),rs=jsNodeReadableState(self)
 // Writable.prototype.destroy: pending end() callbacks fail on the next tick.
 if(w.onFinished.length>0&&!w.destroyed)jsNodeNextTick(():void=>callFinished(w,jsNodeError(jsErrorClass(),'ERR_STREAM_DESTROYED','Cannot call end after a stream was destroyed')))
 if(w.destroyed||rs.destroyed){if(jsTypeof(cb)==='function')jsCallSource(cb,jsUndefined(),[],'cb',true);return self}
 checkError(err,w,rs)
 w.destroyed=true;rs.destroyed=true
 let called=false
 const onDestroy=(error:JsValue):void=>{
  if(called)return
  called=true
  checkError(error,w,rs)
  w.closed=true;rs.closed=true
  if(jsTypeof(cb)==='function')jsCallSource(cb,jsUndefined(),[error],'cb',true)
  if(jsTruthy(error))jsNodeNextTick(():void=>{emitErrorNT(self,error);emitCloseNT(self)})
  else jsNodeNextTick(():void=>emitCloseNT(self))
 }
 const callback=jsFunctionWithArity('onDestroy',1,(s:JsValue,args:JsValue[]):JsValue=>{onDestroy(jsArg(args,0));return jsUndefined()})
 try{jsCallSource(jsGet(self,'_destroy'),self,[jsTruthy(err)?err:jsNull(),callback],'_destroy',true)}
 catch(error){onDestroy(error as JsValue)}
 return self
}
function errorOrDestroy(stream:JsValue,err:JsValue):void {
 const w=writableOf(stream),rs=jsNodeReadableState(stream)
 if(w.destroyed||rs.destroyed)return
 if(rs.autoDestroy||w.autoDestroy){jsCallSource(jsGet(stream,'destroy'),stream,[err],'destroy',true);return}
 boundary('error without autoDestroy')
}

// --- writable.js: end() with no chunk, and its finish protocol ---
function callFinished(w:WState,err:JsValue):void {
 const callbacks=w.onFinished
 w.onFinished=[]
 for(let i=0;i<callbacks.length;i++)jsCallSource(callbacks[i],jsUndefined(),[err],'callback',true)
}
function needFinish(w:WState):boolean {
 return w.ending&&!w.destroyed&&!w.finished&&!w.writing&&!w.errorEmitted&&!w.closeEmitted&&!w.errored&&w.length===0
}
function onFinish(stream:JsValue,w:WState,err:JsValue):void {
 if(w.prefinished){errorOrDestroy(stream,jsTruthy(err)?err:jsNodeError(jsErrorClass(),'ERR_MULTIPLE_CALLBACK','Callback called multiple times'));return}
 w.pendingcb--
 if(jsTruthy(err)){callFinished(w,err);errorOrDestroy(stream,err)}
 else if(needFinish(w)){
  w.prefinished=true
  emit(stream,[jsString('prefinish')])
  w.pendingcb++
  jsNodeNextTick(():void=>finish(stream,w))
 }
}
function prefinish(stream:JsValue,w:WState):void {
 if(w.prefinished||w.finalCalled)return
 const final=jsGet(stream,'_final')
 if(jsTypeof(final)==='function'&&!w.destroyed){
  w.finalCalled=true;w.sync=true;w.pendingcb++
  const done=jsFunctionWithArity('',1,(s:JsValue,args:JsValue[]):JsValue=>{onFinish(stream,w,jsArg(args,0));return jsUndefined()})
  try{jsCallSource(final,stream,[done],'_final',true)}
  catch(error){onFinish(stream,w,error as JsValue)}
  w.sync=false
 }else{
  w.finalCalled=true;w.prefinished=true
  emit(stream,[jsString('prefinish')])
 }
}
function finishMaybe(stream:JsValue,w:WState,sync:boolean):void {
 if(!needFinish(w))return
 prefinish(stream,w)
 if(w.pendingcb!==0)return
 if(sync){
  w.pendingcb++
  jsNodeNextTick(():void=>{if(needFinish(w))finish(stream,w);else w.pendingcb--})
 }else if(needFinish(w)){w.pendingcb++;finish(stream,w)}
}
function finish(stream:JsValue,w:WState):void {
 w.pendingcb--
 w.finished=true
 callFinished(w,jsNull())
 emit(stream,[jsString('finish')])
 if(w.autoDestroy){
  const rs=jsNodeReadableState(stream)
  if(rs.autoDestroy&&rs.endEmitted)jsCallSource(jsGet(stream,'destroy'),stream,[],'destroy',true)
 }
}
// --- writable.js: write() without buffering ---
function callWriteCallback(cb:JsValue,args:JsValue[]):void {if(cb.kind!=='undefined')jsCallSource(cb,jsUndefined(),args,'cb',true)}
function write(self:JsValue,args:JsValue[]):JsValue {
 let encoding=jsArg(args,1),cb=jsArg(args,2)
 if(encoding.kind!=='undefined'&&encoding.kind!=='null'&&jsTypeof(encoding)==='function'){cb=encoding;encoding=jsNull()}
 const result=writeChunk(self,jsArg(args,0),encoding,cb)
 return jsBoolean(result.kind==='boolean'&&result.value)
}
/** writable.js _write for a stream that is not in object mode and keeps strings (decodeStrings: false). */
function writeChunk(stream:JsValue,chunk:JsValue,encoding:JsValue,callback:JsValue):JsValue {
 const w=writableOf(stream)
 const cb=jsTypeof(callback)==='function'?callback:jsUndefined()
 if(chunk.kind==='null')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_STREAM_NULL_VALUES','May not write null values to stream'))
 let selected='utf8'
 if(jsTruthy(encoding)){
  if(encoding.kind==='string'&&encoding.value==='buffer')selected='buffer'
  else if(encoding.kind!=='string'||(encoding.value!=='utf8'&&encoding.value!=='utf-8'))return boundary('write with an encoding other than utf8 or buffer')
 }
 if(chunk.kind==='string'){
  if(selected==='buffer')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_UNKNOWN_ENCODING','Unknown encoding: buffer'))
 }else if(chunk.kind==='object'&&jsInstanceOf(chunk,jsElectronNodeBuffer()))selected='buffer'
 else if(chunk.kind==='object')return boundary('write of a TypedArray or DataView chunk')
 else return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "chunk" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received '+jsNodeReceived(chunk)))
 let err:JsValue=jsUndefined()
 if(w.ending)err=jsNodeError(jsErrorClass(),'ERR_STREAM_WRITE_AFTER_END','write after end')
 else if(w.destroyed)err=jsNodeError(jsErrorClass(),'ERR_STREAM_DESTROYED','Cannot call write after a stream was destroyed')
 if(jsTruthy(err)){
  const e=err
  jsNodeNextTick(():void=>callWriteCallback(cb,[e]))
  errorOrDestroy(stream,err)
  return err
 }
 w.pendingcb++
 return writeOrBuffer(stream,w,chunk,selected,cb)
}
function writeOrBuffer(stream:JsValue,w:WState,chunk:JsValue,encoding:string,cb:JsValue):JsValue {
 const size=jsGet(chunk,'length'),len=size.kind==='number'?size.value:0
 w.length+=len
 if(w.writing||w.errored)return boundary('write while another write is pending (buffered writes)')
 w.writelen=len
 w.writecb=cb
 w.writing=true;w.sync=true;w.expectWriteCb=true
 jsCallSource(jsGet(stream,'_write'),stream,[chunk,jsString(encoding),w.onwrite],'_write',true)
 w.sync=false
 const ret=w.length<w.highWaterMark||w.length===0
 if(!ret)w.needDrain=true
 return jsBoolean(ret&&!w.destroyed&&!w.errored)
}
function onwriteError(stream:JsValue,w:WState,er:JsValue,cb:JsValue):void {
 w.pendingcb--
 callWriteCallback(cb,[er])
 errorOrDestroy(stream,er)
}
function onwrite(stream:JsValue,er:JsValue):void {
 const w=writableOf(stream)
 if(!w.expectWriteCb){errorOrDestroy(stream,jsNodeError(jsErrorClass(),'ERR_MULTIPLE_CALLBACK','Callback called multiple times'));return}
 const sync=w.sync,cb=w.writecb
 w.writecb=jsUndefined()
 w.writing=false;w.expectWriteCb=false
 w.length-=w.writelen
 w.writelen=0
 if(jsTruthy(er)){
  if(!w.errored){w.errored=true;w.erroredValue=er}
  const rs=jsNodeReadableState(stream)
  if(!rs.errored){rs.errored=true;rs.erroredValue=er}
  if(sync)jsNodeNextTick(():void=>onwriteError(stream,w,er,cb))
  else onwriteError(stream,w,er,cb)
  return
 }
 if(!sync){afterWrite(stream,w,1,cb);return}
 // (state[kState] & kDestroyed !== 0) tests the object-mode bit, which is clear here.
 const needDrain=w.needDrain&&w.length===0
 const needTick=needDrain||cb.kind!=='undefined'
 if(cb.kind==='undefined'){
  if(!w.afterWritePending&&needTick){
   jsNodeNextTick(():void=>afterWrite(stream,w,1,cb))
   w.afterWritePending=true
  }else{
   w.pendingcb--
   if(w.ending)finishMaybe(stream,w,true)
  }
 }else if(w.tick.length>0&&jsSameValue(w.tick[0].cb,cb))w.tick[0].count++
 else if(needTick){
  const info:AfterWriteTickInfo={count:1,cb}
  w.tick=[info]
  jsNodeNextTick(():void=>{w.tick=[];afterWrite(stream,w,info.count,info.cb)})
  w.afterWritePending=true
 }else{
  w.pendingcb--
  if(w.ending)finishMaybe(stream,w,true)
 }
}
function afterWrite(stream:JsValue,w:WState,count:number,cb:JsValue):void {
 w.afterWritePending=false
 if(!w.ending&&w.needDrain&&!w.destroyed&&w.length===0){
  w.needDrain=false
  emit(stream,[jsString('drain')])
 }
 for(let i=0;i<count;i++){
  w.pendingcb--
  callWriteCallback(cb,[jsNull()])
 }
 if(w.ending)finishMaybe(stream,w,true)
}
function end(self:JsValue,args:JsValue[]):JsValue {
 const w=writableOf(self)
 let chunk=jsArg(args,0),cb=jsArg(args,2)
 if(jsTypeof(chunk)==='function'){cb=chunk;chunk=jsNull()}
 else if(jsTypeof(jsArg(args,1))==='function')cb=jsArg(args,1)
 if(chunk.kind!=='null'&&chunk.kind!=='undefined')return boundary('end with a final chunk (write)')
 let err:JsValue=jsUndefined()
 if(!w.ending&&!w.errored){w.ending=true;finishMaybe(self,w,true);w.ended=true}
 else if(w.finished)err=jsNodeError(jsErrorClass(),'ERR_STREAM_ALREADY_FINISHED','Cannot call end after a stream was finished')
 else if(w.destroyed)err=jsNodeError(jsErrorClass(),'ERR_STREAM_DESTROYED','Cannot call end after a stream was destroyed')
 if(jsTypeof(cb)==='function'){
  const callback=cb
  if(jsTruthy(err)){const e=err;jsNodeNextTick(():void=>{jsCallSource(callback,jsUndefined(),[e],'cb',true)})}
  else if(w.errored){const e=w.erroredValue;jsNodeNextTick(():void=>{jsCallSource(callback,jsUndefined(),[e],'cb',true)})}
  else if(w.finished)jsNodeNextTick(():void=>{jsCallSource(callback,jsUndefined(),[jsNull()],'cb',true)})
  else w.onFinished.push(callback)
 }
 return self
}
function writableGetter(key:string,self:JsValue):JsValue {
 if(!hasWritable(self)){
  if(key==='writable'||key==='writableFinished'||key==='writableEnded'||key==='writableNeedDrain'||key==='destroyed')return jsBoolean(false)
  return boundary('Duplex getter '+key+' without a WritableState')
 }
 const w=writableOf(self)
 if(key==='writable')return jsBoolean(w.writable&&!w.destroyed&&!w.errored&&!w.ending&&!w.ended)
 if(key==='writableFinished')return jsBoolean(w.finished)
 if(key==='writableEnded')return jsBoolean(w.ending)
 if(key==='writableNeedDrain')return jsBoolean(!w.destroyed&&!w.ending&&w.needDrain)
 if(key==='writableHighWaterMark')return jsNumber(w.highWaterMark)
 if(key==='writableLength')return jsNumber(w.length)
 if(key==='writableObjectMode')return jsBoolean(false)
 if(key==='writableCorked')return jsNumber(0)
 if(key==='destroyed'){
  if(jsGet(self,'_readableState').kind==='undefined')return jsBoolean(false)
  return jsBoolean(jsNodeReadableState(self).destroyed&&w.destroyed)
 }
 return boundary('Duplex getter '+key)
}
function writableSetter(key:string,self:JsValue,value:JsValue):void {
 if(!hasWritable(self))return
 const w=writableOf(self)
 if(key==='writable'){w.writable=jsTruthy(value);return}
 if(key==='destroyed'){const d=jsTruthy(value);jsNodeReadableState(self).destroyed=d;w.destroyed=d;return}
 boundary('Duplex setter '+key)
}

/** readable.js endReadableNT's Duplex branch, after 'end': false for a plain Readable. */
export function jsNodeDuplexEnded(stream:JsValue,autoDestroy:boolean):boolean {
 if(!hasWritable(stream))return false
 const w=writableOf(stream)
 if(jsTruthy(jsGet(stream,'writable'))&&jsSameFalse(jsGet(stream,'allowHalfOpen'))){
  jsNodeNextTick(():void=>{
   // endWritableNT
   if(jsTruthy(jsGet(stream,'writable'))&&!jsTruthy(jsGet(stream,'writableEnded'))&&!jsTruthy(jsGet(stream,'destroyed')))jsCallSource(jsGet(stream,'end'),stream,[],'end',true)
  })
 }else if(autoDestroy&&w.autoDestroy&&(w.finished||!w.writable))jsCallSource(jsGet(stream,'destroy'),stream,[],'destroy',true)
 return true
}
function jsSameFalse(value:JsValue):boolean {return value.kind==='boolean'&&!value.value}

// --- net.js members for a pipe Socket ---
function readStart(r:NetRealm,socket:JsValue):void {
 const pipe=pipeOf(handleOf(r,socket))
 if(pipe.length>0)pipe[0].reading=true
}
function socketRead(r:NetRealm,self:JsValue,args:JsValue[]):JsValue {
 return jsCallSource(jsGet(r.duplexPrototype,'read'),self,args,'read',true)
}
function socketDestroy(r:NetRealm,self:JsValue,args:JsValue[]):JsValue {
 const exception=jsArg(args,0),cb=jsArg(args,1)
 jsSet(self,'connecting',jsBoolean(false))
 const handle=handleOf(r,self)
 const pipe=pipeOf(handle)
 if(pipe.length>0&&!pipe[0].closed){
  const state=pipe[0],hadError=jsTruthy(exception)
  // bytesRead and kBytesWritten stay readable after destroy().
  jsSetKey(self,r.symbols.kBytesRead,jsNumber(state.bytesRead))
  jsSetKey(self,r.symbols.kBytesWritten,jsNumber(0))
  state.closed=true;state.reading=false
  jsNodeTaskClose(state.source,():void=>{emit(self,[jsString('close'),jsBoolean(hadError)])})
  jsSetKey(self,r.kHandle,jsNull())
  jsSet(self,'_sockname',jsNull())
  jsCallSource(cb,jsUndefined(),[exception],'cb',true)
 }else{
  jsCallSource(cb,jsUndefined(),[exception],'cb',true)
  jsNodeNextTick(():void=>emit(self,[jsString('close')]))
 }
 return jsUndefined()
}
function socketFinal(r:NetRealm,self:JsValue,args:JsValue[]):JsValue {
 const cb=jsArg(args,0)
 if(jsTruthy(jsGet(self,'connecting')))return boundary('_final while connecting')
 const pipe=pipeOf(handleOf(r,self))
 if(pipe.length>0&&pipe[0].stdout)return boundary('end of process.stdout (shutdown of fd 1)')
 if(pipe.length===0||pipe[0].closed)return jsCallSource(cb,jsUndefined(),[],'cb',true)
 // uv_shutdown completes in a later loop turn; afterShutdown ignores its status.
 const state=pipe[0]
 jsNodeTaskRef(state.source,true)
 jsNodeTaskPost(state.source,():void=>{jsNodeTaskRef(state.source,false);jsCallSource(cb,jsUndefined(),[],'cb',true)})
 return jsUndefined()
}

function unrefTimer(r:NetRealm,self:JsValue):JsValue {
 let s=self
 while(s.kind!=='null'&&s.kind!=='undefined'){
  if(jsTruthy(jsGetKey(s,r.symbols.timeout)))return boundary('timeout refresh')
  s=jsGet(s,'_parent')
 }
 return jsUndefined()
}
/** Socket.prototype._writeGeneric with stream_base_commons writeGeneric over fd 1. */
function socketWriteGeneric(r:NetRealm,self:JsValue,args:JsValue[]):JsValue {
 const data=jsArg(args,1),encoding=jsArg(args,2),cb=jsArg(args,3)
 if(jsTruthy(jsArg(args,0)))return boundary('_writev')
 if(jsTruthy(jsGet(self,'connecting')))return boundary('write while connecting')
 jsSet(self,'_pendingData',jsNull())
 jsSet(self,'_pendingEncoding',jsString(''))
 const handle=handleOf(r,self)
 if(!jsTruthy(handle)){
  jsCallSource(cb,jsUndefined(),[jsNodeError(jsErrorClass(),'ERR_SOCKET_CLOSED','Socket is closed')],'cb',true)
  return jsBoolean(false)
 }
 jsCallSource(jsGet(self,'_unrefTimer'),self,[],'_unrefTimer',true)
 const pipe=pipeOf(handle)
 if(pipe.length===0||!pipe[0].stdout)return boundary('write to a child process pipe')
 let bytes:number[]=[]
 if(encoding.kind==='string'&&encoding.value==='buffer')bytes=jsNodeChunkBytes(data)
 else if(encoding.kind==='string'&&(encoding.value==='utf8'||encoding.value==='utf-8')&&data.kind==='string')bytes=utf8Encode(data.value)
 else return boundary('handleWriteReq for this encoding')
 hostStdoutBytes(bytes)
 // afterWriteDispatched: a write that did not go async calls req.callback().
 jsCallSource(cb,jsUndefined(),[],'callback',true)
 return jsUndefined()
}
function rowKey(row:NodeChildMember):JsValue {
 if(row.symbol==='Symbol.dispose')return jsWellKnownSymbol('dispose')
 if(row.symbol!=='')return jsSymbolDescribed(row.symbol)
 return jsString(row.key)
}
function callable(row:NodeChildMember,call:(self:JsValue,args:JsValue[])=>JsValue):JsValue {
 return jsSourceCallable(row.name,row.length,row.text,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>call(self,args))
}
function install(proto:JsObject,key:JsValue,row:NodeChildMember,call:(self:JsValue,args:JsValue[])=>JsValue,get:(self:JsValue)=>JsValue,set:(self:JsValue,value:JsValue)=>void):void {
 if(row.accessor){
  const getter=row.getter?jsSourceCallable(row.getName,0,row.getText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>get(self)):jsUndefined()
  const setter=row.setter?jsSourceCallable(row.setName,1,row.setText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{set(self,jsArg(args,0));return jsUndefined()}):jsUndefined()
  defineAccessorKey(proto,key,getter,setter,row.enumerable)
  return
 }
 if(row.value==='null'){defineDataKey(proto,key,jsNull(),row.enumerable,row.writable,row.configurable);return}
 defineDataKey(proto,key,callable(row,call),row.enumerable,row.writable,row.configurable)
}

function realm():NetRealm {
 if(realms.length>0)return realms[0]
 const symbols:NetSymbols={asyncId:jsSymbolDescribed('async_id_symbol'),kHandle:jsSymbolDescribed('kHandle'),lastWriteQueueSize:jsSymbolDescribed('lastWriteQueueSize'),
  timeout:jsSymbolDescribed('timeout'),kBuffer:jsSymbolDescribed('kBuffer'),kBufferCb:jsSymbolDescribed('kBufferCb'),kBufferGen:jsSymbolDescribed('kBufferGen'),
  kSetNoDelay:jsSymbolDescribed('kSetNoDelay'),kSetKeepAlive:jsSymbolDescribed('kSetKeepAlive'),kSetKeepAliveInitialDelay:jsSymbolDescribed('kSetKeepAliveInitialDelay'),
  kSetTOS:jsSymbolDescribed('kSetTOS'),kBytesRead:jsSymbolDescribed('kBytesRead'),kBytesWritten:jsSymbolDescribed('kBytesWritten')}
 const r:NetRealm={socket:jsUndefined(),socketPrototype:jsUndefined(),duplex:jsUndefined(),duplexPrototype:jsUndefined(),kHandle:symbols.kHandle,symbols,nextAsyncId:1,
  writeAfterFIN:jsFunctionWithArity('writeAfterFIN',3,(self:JsValue,args:JsValue[]):JsValue=>boundary('write after the other side ended (writeAfterFIN)'))}
 realms.push(r)
 const readable=jsNodeReadable(),readablePrototype=jsNodeReadablePrototype()
 const duplex=jsSourceCallable(nodeDuplexCallable.name,nodeDuplexCallable.length,nodeDuplexCallable.text,true,true,
  (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>boundary('Duplex construction by application code'))
 const duplexPrototype=jsGet(duplex,'prototype')
 const socket=jsSourceCallable(nodeSocketCallable.name,nodeSocketCallable.length,nodeSocketCallable.text,true,true,
  (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>boundary('construction by application code'))
 const socketPrototype=jsGet(socket,'prototype')
 if(duplex.kind!=='object'||duplexPrototype.kind!=='object'||socket.kind!=='object'||socketPrototype.kind!=='object'||readablePrototype.kind!=='object'){jsFault('t2p: net.Socket realm storage unavailable');return r}
 // ObjectSetPrototypeOf(Duplex.prototype, Readable.prototype); ObjectSetPrototypeOf(Duplex, Readable).
 duplexPrototype.value.proto=readablePrototype;duplex.value.proto=readable
 // ObjectSetPrototypeOf(Socket.prototype, stream.Duplex.prototype); ObjectSetPrototypeOf(Socket, stream.Duplex).
 socketPrototype.value.proto=duplexPrototype;socket.value.proto=duplex
 r.duplex=duplex;r.duplexPrototype=duplexPrototype;r.socket=socket;r.socketPrototype=socketPrototype
 const duplexRows=nodeDuplexMembers()
 for(let i=0;i<duplexRows.length;i++){
  const row=duplexRows[i],k=row.key
  let call=(self:JsValue,args:JsValue[]):JsValue=>boundary('Duplex.prototype.'+k)
  if(k==='end')call=(self:JsValue,args:JsValue[]):JsValue=>end(self,args)
  else if(k==='write')call=(self:JsValue,args:JsValue[]):JsValue=>write(self,args)
  else if(k==='destroy')call=(self:JsValue,args:JsValue[]):JsValue=>destroy(self,jsArg(args,0),jsArg(args,1))
  install(duplexPrototype.value,rowKey(row),row,call,(self:JsValue):JsValue=>writableGetter(k,self),(self:JsValue,value:JsValue):void=>writableSetter(k,self,value))
 }
 const socketRows=nodeSocketMembers()
 for(let i=0;i<socketRows.length;i++){
  const row=socketRows[i],k=row.key
  let call=(self:JsValue,args:JsValue[]):JsValue=>boundary('Socket.prototype.'+k)
  let get=(self:JsValue):JsValue=>boundary('getter '+k)
  let set=(self:JsValue,value:JsValue):void=>{boundary('setter '+k)}
  if(k==='_read')call=(self:JsValue,args:JsValue[]):JsValue=>{
   if(jsTruthy(jsGet(self,'connecting'))||!jsTruthy(handleOf(r,self)))return boundary('_read before connection')
   const pipe=pipeOf(handleOf(r,self))
   if(pipe.length>0&&!pipe[0].reading)readStart(r,self)
   return jsUndefined()
  }
  else if(k==='read')call=(self:JsValue,args:JsValue[]):JsValue=>socketRead(r,self,args)
  else if(k==='pause')call=(self:JsValue,args:JsValue[]):JsValue=>jsCallSource(jsGet(r.duplexPrototype,'pause'),self,[],'pause',true)
  else if(k==='resume')call=(self:JsValue,args:JsValue[]):JsValue=>jsCallSource(jsGet(r.duplexPrototype,'resume'),self,[],'resume',true)
  else if(k==='end')call=(self:JsValue,args:JsValue[]):JsValue=>{end(self,args);return self}
  else if(k==='_final')call=(self:JsValue,args:JsValue[]):JsValue=>socketFinal(r,self,args)
  else if(k==='_write')call=(self:JsValue,args:JsValue[]):JsValue=>{
   jsCallSource(jsGet(self,'_writeGeneric'),self,[jsBoolean(false),jsArg(args,0),jsArg(args,1),jsArg(args,2)],'_writeGeneric',true)
   return jsUndefined()
  }
  else if(k==='_writeGeneric')call=(self:JsValue,args:JsValue[]):JsValue=>socketWriteGeneric(r,self,args)
  else if(k==='_unrefTimer')call=(self:JsValue,args:JsValue[]):JsValue=>unrefTimer(r,self)
  else if(k==='_destroy')call=(self:JsValue,args:JsValue[]):JsValue=>socketDestroy(r,self,args)
  else if(k==='_handle'){get=(self:JsValue):JsValue=>handleOf(r,self);set=(self:JsValue,value:JsValue):void=>{jsSetKey(self,r.kHandle,value)}}
  install(socketPrototype.value,rowKey(row),row,call,get,set)
 }
 return r
}

/** createSocket(pipe, readable): net.Socket({handle: pipe, readable}) over a
 * Pipe handle the child process owner feeds; the socket starts reading. */
export function jsNodeChildPipeSocket(readable:boolean):JsValue {
 const source=jsNodeTaskSource()
 jsNodeTaskStart(source)
 return newSocket(source,false,readable)
}
/** net.Socket({fd: 1, readable: false, writable: true}) over fd 1's Pipe handle. */
function newSocket(source:JsNodeTaskSource,stdout:boolean,readable:boolean):JsValue {
 const r=realm()
 const self=jsObjectValue(newObject(r.socketPrototype,{kind:'ordinary'}))
 const handle=jsHostObject(jsNull(),'Pipe',[],false)
 const pipe:PipeState={socket:self,reading:false,closed:false,bytesRead:0,source:source,stdout}
 if(handle.kind==='object')weakMapSetIntrinsic(pipes,handle.value,pipe)
 const s=r.symbols
 jsSet(self,'connecting',jsBoolean(false))
 jsSetKey(self,s.asyncId,jsNumber(-1))
 jsSet(self,'_hadError',jsBoolean(false))
 jsSetKey(self,s.kHandle,jsNull())
 jsSet(self,'_parent',jsNull())
 jsSet(self,'_host',jsNull())
 jsSetKey(self,s.lastWriteQueueSize,jsNumber(0))
 jsSetKey(self,s.timeout,jsNull())
 jsSetKey(self,s.kBuffer,jsNull())
 jsSetKey(self,s.kBufferCb,jsNull())
 jsSetKey(self,s.kBufferGen,jsNull())
 jsSet(self,'_closeAfterHandlingError',jsBoolean(false))
 // Duplex.call(this, {allowHalfOpen: false, emitClose: false, autoDestroy: true, decodeStrings: false, handle, readable}).
 const shape=jsObjectNew()
 const keys=['close','error','prefinish','finish','drain','data','end','readable']
 for(let i=0;i<keys.length;i++)jsSet(shape,keys[i],jsUndefined())
 jsSet(self,'_events',shape)
 jsNodeReadableInitBytes(self,false,true)
 const holder=jsHostObject(jsNull(),'WritableState',[],false)
 const wstate=writableState(true,false,true)
 // WritableState's this.onwrite = onwrite.bind(undefined, stream).
 wstate.onwrite=jsFunctionWithArity('bound onwrite',1,(s:JsValue,args:JsValue[]):JsValue=>{onwrite(self,jsArg(args,0));return jsUndefined()})
 if(holder.kind==='object')weakMapSetIntrinsic(writableStates,holder.value,wstate)
 jsSet(self,'_writableState',holder)
 jsSet(self,'allowHalfOpen',jsBoolean(false))
 if(!readable){
  // Duplex: options.readable === false ends the readable side at construction.
  const rs=jsNodeReadableState(self)
  rs.ended=true;rs.endEmitted=true
 }
 jsCallSource(jsNodeStreamEmitter().value,self,[jsUndefined()],'EventEmitter',true)
 // this._handle = options.handle (the accessor stores it at kHandle), then its async id.
 jsSet(self,'_handle',handle)
 const asyncId=r.nextAsyncId
 r.nextAsyncId=asyncId+1
 jsSetKey(self,s.asyncId,jsNumber(asyncId))
 jsSetKey(self,s.kSetNoDelay,jsBoolean(false))
 jsSetKey(self,s.kSetKeepAlive,jsBoolean(false))
 jsSetKey(self,s.kSetKeepAliveInitialDelay,jsNumber(0))
 jsSetKey(self,s.kSetTOS,jsUndefined())
 jsCallSource(jsGet(self,'on'),self,[jsString('end'),jsFunctionWithArity('onReadableStreamEnd',0,(stream:JsValue,args:JsValue[]):JsValue=>{
  if(!jsTruthy(jsGet(stream,'allowHalfOpen')))jsSet(stream,'write',r.writeAfterFIN)
  return jsUndefined()
 })],'on',true)
 // initSocketHandle: _undestroy() on fresh states, _sockname, the handle's onread.
 jsSet(self,'_sockname',jsNull())
 jsSet(self,'_pendingData',jsNull())
 jsSet(self,'_pendingEncoding',jsString(''))
 if(readable)jsCallSource(jsGet(self,'read'),self,[jsNumber(0)],'read',true)
 jsSet(self,'server',jsNull())
 jsSet(self,'_server',jsNull())
 jsSetKey(self,s.kBytesRead,jsNumber(0))
 jsSetKey(self,s.kBytesWritten,jsNumber(0))
 return self
}
const stdoutStreams:JsValue[]=[]
const noSource:JsNodeTaskSource={jobs:[],cursor:0,scheduled:false,receiving:false,referenced:false,open:false,owner:{kind:'undefined'},retire:():void=>{},provider:{kind:'jobs'},frame:{kind:'undefined'}}
/** process.stdout's getStdout: createWritableStdioStream(1) for a pipe fd 1,
 * then destroySoon and the dummyDestroy that never closes the descriptor. */
export function jsNodeProcessStdout():JsValue {
 if(stdoutStreams.length>0)return stdoutStreams[0]
 if(hostStdoutIsTerminal())return boundary('process.stdout on a terminal (tty.WriteStream)')
 if(!hostStdoutIsPipe())return boundary('process.stdout on a file or device (SyncWriteStream)')
 const stream=newSocket(noSource,true,false)
 stdoutStreams.push(stream)
 jsSet(stream,'_type',jsString('pipe'))
 jsSet(stream,'fd',jsNumber(1))
 jsSet(stream,'_isStdio',jsBoolean(true))
 jsSet(stream,'destroySoon',jsGet(stream,'destroy'))
 const m=nodeStdoutDestroyCallable
 jsSet(stream,'_destroy',jsSourceCallable(m.name,m.length,m.text,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>
  boundary('destroy of process.stdout (dummyDestroy)')))
 return stream
}
/** Readable.prototype.pipe's dest === process.stdout, without creating it:
 * a stream that was never created cannot be the destination. */
export function jsNodeIsProcessStdout(dest:JsValue):boolean {return stdoutStreams.length>0&&jsSameValue(stdoutStreams[0],dest)}
/** WritableState.needDrain for pipe()'s cleanup; true for a stream without one. */
export function jsNodeWritableNeedDrain(dest:JsValue):boolean {
 if(jsGet(dest,'_writableState').kind==='undefined')return true
 return writableOf(dest).needDrain
}
/** pipe()'s onerror: whether dest's state already emitted 'error', or undefined without a state. */
export function jsNodeWritableErrorEmitted(dest:JsValue):boolean {return writableOf(dest).errorEmitted}
export function jsNodeHasWritableState(dest:JsValue):boolean {return hasWritable(dest)}
/** destroyImpl.errorOrDestroy for a Duplex with both states. */
export function jsNodeDuplexErrorOrDestroy(stream:JsValue,err:JsValue):void {errorOrDestroy(stream,err)}
/** onStreamRead for native bytes: a Buffer push, or nothing once destroyed or closed. */
export function jsNodeChildPipeData(socket:JsValue,bytes:number[]):void {
 const r=realm()
 const pipe=pipeOf(handleOf(r,socket))
 if(pipe.length===0||pipe[0].closed||jsTruthy(jsGet(socket,'destroyed')))return
 pipe[0].bytesRead+=bytes.length
 if(!jsNodeReadablePushBytes(socket,bytes))pipe[0].reading=false
}
/** onStreamRead for UV_EOF: push(null) then read(0), unless 'end' was emitted. */
export function jsNodeChildPipeEnd(socket:JsValue):void {
 const r=realm()
 const pipe=pipeOf(handleOf(r,socket))
 if(pipe.length===0||pipe[0].closed)return
 if(jsNodeReadableState(socket).endEmitted)return
 jsCallSource(jsGet(socket,'push'),socket,[jsNull()],'push',true)
 jsCallSource(jsGet(socket,'read'),socket,[jsNumber(0)],'read',true)
}
