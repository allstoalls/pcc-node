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
// synchronously, as uv_try_write does while the pipe has room.
// A connected TCP handle (node_net_server.ts accepts them) makes the Socket a full
// Duplex: buffered writes with cork and _writev, end() with a final chunk,
// half-open ends, setTimeout over an unreferenced Timeout, addresses, ref/unref,
// byte counters, destroySoon, and an HTTP parser consuming the handle's bytes.
// process.stdout over a file or device is internal/fs/sync_write_stream's
// SyncWriteStream, a Writable whose _write is one blocking write.
// Application code can construct a Writable, or extend it as ws's Receiver does.
// Other encodings, construction of a Duplex or Socket, connect(), TCP keep-alive,
// type of service and reset keep named boundaries.
import {type JsValue,type JsObject,jsUndefined,jsNull,jsString,jsNumber,jsBoolean,jsFault,jsGet,jsSet,jsGetKey,jsSetKey,jsTypeof,jsTruthy,
 jsObjectNew,jsSourceCallable,jsFunctionWithArity,jsHostObject,newObject,jsObjectValue,defineData,defineDataKey,defineAccessorKey,jsCallSource,
 jsWellKnownSymbol,jsRegisteredSymbol,jsSymbolDescribed,jsErrorClass,jsTypeErrorClass,jsArg,jsThrow,jsInstanceOf,jsSameValue,jsStrictEqual,jsArrayNew,jsGetIndex,jsArrayLength} from './core.ts'
import {jsNodeError,jsNodeReceived,jsNodeNativeError} from './node_errors.ts'
import {hostStdoutBytes,hostStdoutIsPipe,hostStdoutIsTerminal,hostStderrBytes,hostStderrIsPipe,hostStderrIsTerminal} from './host_process.ts'
import {utf8Encode} from './utf8.ts'
import {hostTcpLocalAddress,hostTcpPeerAddress} from './host_tcp.ts'
import {type JsTcpHandle,jsOwnNativeTcp,jsTcpReadStart,jsTcpReadStop,jsTcpReceive,jsTcpWrite,jsTcpShutdown,jsTcpRef,jsTcpClose} from './node_tcp_tasks.ts'
import {jsNodeErrnoException} from './node_child_process.ts'
import {jsNodeGlobalTimer} from './node_global_timers.ts'
import {jsNodeChunkBytes,jsNodeIsByteView} from './node_web_crypto.ts'
import {jsElectronNodeBuffer,jsNodeFileBuffer} from './node_buffer_boundary.ts'
import {jsNodeNextTick} from './node_ticks.ts'
import {type JsNodeTaskSource,jsNodeTaskSource,jsNodeTaskStart,jsNodeTaskPost,jsNodeTaskRef,jsNodeTaskClose} from './node_tasks.ts'
import {type RState,jsNodeReadableInitBytes,jsNodeReadableState,jsNodeReadablePushBytes,jsNodeReadablePrototype,jsNodeReadable,jsNodeStreamEmitter,jsNodeStreamStateObjects} from './node_readable.ts'
import {jsInstallNodeSession} from './node_session.ts'
import {type NodeChildMember,nodeSocketCallable,nodeDuplexCallable,nodeSocketMembers,nodeDuplexMembers,nodeStdoutDestroyCallable,nodeWritableMembers,nodeSyncWriteCallable,nodeSyncWriteMembers} from './node_child_process_metadata.ts'
import {nodeWritableCallable} from './node_http_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V
declare function utf16UnitsIntrinsic(text:string):number[]

// WritableState's kState bits and counters. buffered holds the writes after
// bufferedIndex; a write callback of undefined stands for writable.js's nop.
interface AfterWriteTickInfo {count:number;cb:JsValue}
interface BufferedWrite {chunk:JsValue;encoding:string;callback:JsValue}
interface WState {
 ending:boolean;ended:boolean;finished:boolean;prefinished:boolean;finalCalled:boolean;destroyed:boolean;closed:boolean;closeEmitted:boolean
 errored:boolean;erroredValue:JsValue;errorEmitted:boolean;autoDestroy:boolean;emitClose:boolean;sync:boolean;pendingcb:number;writable:boolean
 onFinished:JsValue[]
 highWaterMark:number;length:number;writelen:number;writing:boolean;expectWriteCb:boolean;needDrain:boolean;afterWritePending:boolean
 writecb:JsValue;onwrite:JsValue;tick:AfterWriteTickInfo[]
 corked:number;buffered:BufferedWrite[];bufferProcessing:boolean;decodeStrings:boolean
}
const writableStates=weakMapNewIntrinsic<JsObject,WState>()
function writableState(autoDestroy:boolean,emitClose:boolean,writable:boolean):WState {
 return {ending:false,ended:false,finished:false,prefinished:false,finalCalled:false,destroyed:false,closed:false,closeEmitted:false,
  errored:false,erroredValue:{kind:'undefined'},errorEmitted:false,autoDestroy,emitClose,sync:true,pendingcb:0,writable,onFinished:[],
  highWaterMark:65536,length:0,writelen:0,writing:false,expectWriteCb:false,needDrain:false,afterWritePending:false,
  writecb:{kind:'undefined'},onwrite:{kind:'undefined'},tick:[],corked:0,buffered:[],bufferProcessing:false,decodeStrings:false}
}
const noWritable:WState=writableState(false,false,false)
// A Pipe handle (PipeWrap) whose bytes the child owner delivers, or a TCP handle
// (TCPWrap) with its native stream. consumer is an HTTP parser that took the
// handle's bytes over (parser.consume(handle)).
interface PipeState {socket:JsValue;reading:boolean;closed:boolean;bytesRead:number;bytesWritten:number;source:JsNodeTaskSource;output:number;tcp:JsTcpHandle[];consumer:((bytes:number[])=>void)[]}
const pipes=weakMapNewIntrinsic<JsObject,PipeState>()
const closedSource:JsNodeTaskSource={jobs:[],cursor:0,scheduled:false,receiving:false,referenced:false,open:false,owner:{kind:'undefined'},retire:():void=>{},provider:{kind:'jobs'},frame:{kind:'undefined'}}
const noPipe:PipeState={socket:{kind:'undefined'},reading:false,closed:true,bytesRead:0,bytesWritten:0,source:closedSource,output:0,tcp:[],consumer:[]}
// lib/net.js's module symbols, in the order a Socket's constructor assigns them.
interface NetSymbols {asyncId:JsValue;kHandle:JsValue;lastWriteQueueSize:JsValue;timeout:JsValue;kBuffer:JsValue;kBufferCb:JsValue;kBufferGen:JsValue
 kSetNoDelay:JsValue;kSetKeepAlive:JsValue;kSetKeepAliveInitialDelay:JsValue;kSetTOS:JsValue;kBytesRead:JsValue;kBytesWritten:JsValue}
interface NetRealm {socket:JsValue;socketPrototype:JsValue;duplex:JsValue;duplexPrototype:JsValue;kHandle:JsValue;symbols:NetSymbols;nextAsyncId:number;writeAfterFIN:JsValue}
const realms:NetRealm[]=[]

const writableBits=['ending','ended','finished','prefinished','finalCalled','destroyed','closed','closeEmitted','errorEmitted','autoDestroy','emitClose',
 'sync','writable','writing','needDrain','bufferProcessing','decodeStrings']
function writeStateField(holder:JsValue,key:string):JsValue {
 const w=holder.kind==='object'?weakMapGetIntrinsic(writableStates,holder.value,noWritable):noWritable
 if(key==='length')return jsNumber(w.length)
 if(key==='highWaterMark')return jsNumber(w.highWaterMark)
 if(key==='corked')return jsNumber(w.corked)
 if(key==='writelen')return jsNumber(w.writelen)
 if(key==='pendingcb')return jsNumber(w.pendingcb)
 return jsBoolean(key==='ending'?w.ending:key==='ended'?w.ended:key==='finished'?w.finished:key==='prefinished'?w.prefinished
  :key==='finalCalled'?w.finalCalled:key==='destroyed'?w.destroyed:key==='closed'?w.closed:key==='closeEmitted'?w.closeEmitted
  :key==='errorEmitted'?w.errorEmitted:key==='autoDestroy'?w.autoDestroy:key==='emitClose'?w.emitClose:key==='sync'?w.sync
  :key==='writable'?w.writable:key==='writing'?w.writing:key==='needDrain'?w.needDrain:key==='bufferProcessing'?w.bufferProcessing:w.decodeStrings)
}
const writableHolders:(()=>JsValue)[]=[]
/** self._writableState = new WritableState(...), whose onwrite is bound to self. */
function attachWritable(self:JsValue,w:WState):void {
 if(writableHolders.length===0)writableHolders.push(jsNodeStreamStateObjects('WritableState',['highWaterMark','length','corked','writelen','pendingcb'],writableBits,
  ['onwrite','bufferedIndex'],writeStateField))
 const holder=writableHolders[0]()
 w.onwrite=jsFunctionWithArity('bound onwrite',1,(s:JsValue,args:JsValue[]):JsValue=>{onwrite(self,jsArg(args,0));return jsUndefined()})
 if(holder.kind==='object')weakMapSetIntrinsic(writableStates,holder.value,w)
 jsSet(self,'_writableState',holder)
}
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

/** stream._readableState's record for a Duplex, none for a plain Writable. */
function readableSide(stream:JsValue):RState[] {
 const out:RState[]=[]
 if(jsGet(stream,'_readableState').kind!=='undefined')out.push(jsNodeReadableState(stream))
 return out
}

// --- destroy.js for a Duplex (both states) or a Writable ---
function checkError(err:JsValue,w:WState,rs:RState[]):void {
 if(!jsTruthy(err))return
 if(!w.errored){w.errored=true;w.erroredValue=err}
 if(rs.length>0&&!rs[0].errored){rs[0].errored=true;rs[0].erroredValue=err}
}
function emitCloseNT(self:JsValue):void {
 const w=writableOf(self),rs=readableSide(self)
 w.closeEmitted=true
 if(rs.length>0)rs[0].closeEmitted=true
 if(w.emitClose||(rs.length>0&&rs[0].emitClose))emit(self,[jsString('close')])
}
function emitErrorNT(self:JsValue,err:JsValue):void {
 const w=writableOf(self),rs=readableSide(self)
 if(w.errorEmitted||(rs.length>0&&rs[0].errorEmitted))return
 w.errorEmitted=true
 if(rs.length>0)rs[0].errorEmitted=true
 emit(self,[jsString('error'),err])
}
function destroy(self:JsValue,err:JsValue,cb:JsValue):JsValue {
 const w=writableOf(self),rs=readableSide(self)
 // Writable.prototype.destroy: buffered writes and end() callbacks fail on the next tick.
 if(!w.destroyed&&(w.buffered.length>0||w.onFinished.length>0))jsNodeNextTick(():void=>errorBuffer(w))
 if(w.destroyed||(rs.length>0&&rs[0].destroyed)){if(jsTypeof(cb)==='function')jsCallSource(cb,jsUndefined(),[],'cb',true);return self}
 checkError(err,w,rs)
 w.destroyed=true
 if(rs.length>0)rs[0].destroyed=true
 let called=false
 const onDestroy=(error:JsValue):void=>{
  if(called)return
  called=true
  checkError(error,w,rs)
  w.closed=true
  if(rs.length>0)rs[0].closed=true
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
 const w=writableOf(stream),rs=readableSide(stream)
 if(w.destroyed||(rs.length>0&&rs[0].destroyed))return
 if(w.autoDestroy||(rs.length>0&&rs[0].autoDestroy)){jsCallSource(jsGet(stream,'destroy'),stream,[err],'destroy',true);return}
 boundary('error without autoDestroy')
}

// --- writable.js: end() with no chunk, and its finish protocol ---
function callFinished(w:WState,err:JsValue):void {
 const callbacks=w.onFinished
 w.onFinished=[]
 for(let i=0;i<callbacks.length;i++)jsCallSource(callbacks[i],jsUndefined(),[err],'callback',true)
}
function needFinish(w:WState):boolean {
 return w.ending&&!w.destroyed&&!w.finished&&!w.writing&&!w.errorEmitted&&!w.closeEmitted&&!w.errored&&w.buffered.length===0&&w.length===0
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
  const rs=readableSide(stream)
  if(rs.length===0||(rs[0].autoDestroy&&rs[0].endEmitted))jsCallSource(jsGet(stream,'destroy'),stream,[],'destroy',true)
 }
}
// --- writable.js: write() and its buffer ---
function callWriteCallback(cb:JsValue,args:JsValue[]):void {if(cb.kind!=='undefined')jsCallSource(cb,jsUndefined(),args,'cb',true)}
function write(self:JsValue,args:JsValue[]):JsValue {
 let encoding=jsArg(args,1),cb=jsArg(args,2)
 if(encoding.kind!=='undefined'&&encoding.kind!=='null'&&jsTypeof(encoding)==='function'){cb=encoding;encoding=jsNull()}
 const result=writeChunk(self,jsArg(args,0),encoding,cb)
 return jsBoolean(result.kind==='boolean'&&result.value)
}
/** writable.js _write for a stream that is not in object mode. */
function writeChunk(stream:JsValue,source:JsValue,encoding:JsValue,callback:JsValue):JsValue {
 let chunk=source
 const w=writableOf(stream)
 const cb=jsTypeof(callback)==='function'?callback:jsUndefined()
 if(chunk.kind==='null')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_STREAM_NULL_VALUES','May not write null values to stream'))
 let selected='utf8'
 if(jsTruthy(encoding)){
  if(encoding.kind==='string'&&encoding.value==='buffer')selected='buffer'
  else if(encoding.kind==='string'&&(encoding.value==='utf-8'||encoding.value==='latin1'||encoding.value==='ascii'))selected=encoding.value
  else if(encoding.kind!=='string'||encoding.value!=='utf8')return boundary('write with an encoding other than utf8, latin1, ascii or buffer')
 }
 if(chunk.kind==='string'){
  if(selected==='buffer')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_UNKNOWN_ENCODING','Unknown encoding: buffer'))
  if(w.decodeStrings){chunk=jsNodeFileBuffer(wireBytes(chunk,jsString(selected)));selected='buffer'}
 }else if(chunk.kind==='object'&&jsInstanceOf(chunk,jsElectronNodeBuffer()))selected='buffer'
 // Stream._uint8ArrayToBuffer: a Buffer over the same bytes.
 else if(chunk.kind==='object'&&jsNodeIsByteView(chunk)){chunk=jsNodeFileBuffer(jsNodeChunkBytes(chunk));selected='buffer'}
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
function chunkSize(chunk:JsValue):number {const size=jsGet(chunk,'length');return size.kind==='number'?size.value:0}
function writeOrBuffer(stream:JsValue,w:WState,chunk:JsValue,encoding:string,cb:JsValue):JsValue {
 const len=chunkSize(chunk)
 w.length+=len
 if(w.writing||w.errored||w.corked>0)w.buffered.push({chunk,encoding,callback:cb})
 else{
  w.writelen=len
  w.writecb=cb
  w.writing=true;w.sync=true;w.expectWriteCb=true
  jsCallSource(jsGet(stream,'_write'),stream,[chunk,jsString(encoding),w.onwrite],'_write',true)
  w.sync=false
 }
 const ret=w.length<w.highWaterMark||w.length===0
 if(!ret)w.needDrain=true
 return jsBoolean(ret&&!w.destroyed&&!w.errored)
}
/** doWrite for one buffered chunk, or for every chunk through _writev. */
function doWrite(stream:JsValue,w:WState,writev:boolean,len:number,chunk:JsValue,encoding:string,cb:JsValue):void {
 w.writelen=len
 w.writecb=cb
 w.writing=true;w.sync=true;w.expectWriteCb=true
 if(w.destroyed)onwrite(stream,jsNodeError(jsErrorClass(),'ERR_STREAM_DESTROYED','Cannot call write after a stream was destroyed'))
 else if(writev)jsCallSource(jsGet(stream,'_writev'),stream,[chunk,w.onwrite],'_writev',true)
 else jsCallSource(jsGet(stream,'_write'),stream,[chunk,jsString(encoding),w.onwrite],'_write',true)
 w.sync=false
}
function clearBuffer(stream:JsValue,w:WState):void {
 if(w.destroyed||w.bufferProcessing||w.corked>0||w.buffered.length===0)return
 w.bufferProcessing=true
 if(w.buffered.length>1&&jsTruthy(jsGet(stream,'_writev'))){
  const taken=w.buffered,chunks:JsValue[]=[]
  w.pendingcb-=taken.length-1
  let noop=true
  for(let i=0;i<taken.length;i++){
   const row=taken[i],item=jsObjectNew()
   if(row.callback.kind!=='undefined')noop=false
   jsSet(item,'chunk',row.chunk);jsSet(item,'encoding',jsString(row.encoding));jsSet(item,'callback',row.callback)
   chunks.push(item)
  }
  const callback=noop?jsUndefined():jsFunctionWithArity('callback',1,(s:JsValue,args:JsValue[]):JsValue=>{
   for(let i=0;i<taken.length;i++)callWriteCallback(taken[i].callback,[jsArg(args,0)])
   return jsUndefined()
  })
  doWrite(stream,w,true,w.length,jsArrayNew(chunks),'',callback)
  w.buffered=[]
 }else{
  do{
   const row=w.buffered[0],rest:BufferedWrite[]=[]
   for(let i=1;i<w.buffered.length;i++)rest.push(w.buffered[i])
   w.buffered=rest
   doWrite(stream,w,false,chunkSize(row.chunk),row.chunk,row.encoding,row.callback)
  }while(w.buffered.length>0&&!w.writing)
 }
 w.bufferProcessing=false
}
/** Writes that never reached the handle fail, then the pending end() callbacks. */
function errorBuffer(w:WState):void {
 if(w.writing)return
 const dropped=w.buffered
 for(let i=0;i<dropped.length;i++){
  w.length-=chunkSize(dropped[i].chunk)
  callWriteCallback(dropped[i].callback,[w.errored?w.erroredValue:jsNodeError(jsErrorClass(),'ERR_STREAM_DESTROYED','Cannot call write after a stream was destroyed')])
 }
 callFinished(w,w.errored?w.erroredValue:jsNodeError(jsErrorClass(),'ERR_STREAM_DESTROYED','Cannot call end after a stream was destroyed'))
 w.buffered=[]
}
function uncork(stream:JsValue):void {
 const w=writableOf(stream)
 if(w.corked===0)return
 w.corked--
 if(!w.writing)clearBuffer(stream,w)
}
function onwriteError(stream:JsValue,w:WState,er:JsValue,cb:JsValue):void {
 w.pendingcb--
 callWriteCallback(cb,[er])
 errorBuffer(w)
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
  const rs=readableSide(stream)
  if(rs.length>0&&!rs[0].errored){rs[0].errored=true;rs[0].erroredValue=er}
  if(sync)jsNodeNextTick(():void=>onwriteError(stream,w,er,cb))
  else onwriteError(stream,w,er,cb)
  return
 }
 clearBuffer(stream,w)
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
 if(w.destroyed)errorBuffer(w)
 if(w.ending)finishMaybe(stream,w,true)
}
function end(self:JsValue,args:JsValue[]):JsValue {
 const w=writableOf(self)
 let chunk=jsArg(args,0),encoding=jsArg(args,1),cb=jsArg(args,2)
 if(jsTypeof(chunk)==='function'){cb=chunk;chunk=jsNull();encoding=jsNull()}
 else if(jsTypeof(encoding)==='function'){cb=encoding;encoding=jsNull()}
 let err:JsValue=jsUndefined()
 if(chunk.kind!=='null'&&chunk.kind!=='undefined'){
  const ret=writeChunk(self,chunk,encoding,jsUndefined())
  if(ret.kind==='object')err=ret
 }
 // .end() fully uncorks.
 if(w.corked>0){w.corked=1;uncork(self)}
 if(err.kind!=='undefined'){}
 else if(!w.ending&&!w.errored){w.ending=true;finishMaybe(self,w,true);w.ended=true}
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
function writableGetter(key:string,self:JsValue,duplex:boolean):JsValue {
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
 if(key==='writableCorked')return jsNumber(w.corked)
 if(key==='destroyed'){
  if(!duplex)return jsBoolean(w.destroyed)
  if(jsGet(self,'_readableState').kind==='undefined')return jsBoolean(false)
  return jsBoolean(jsNodeReadableState(self).destroyed&&w.destroyed)
 }
 if(!duplex&&key==='closed')return jsBoolean(w.closed)
 if(!duplex&&key==='errored')return w.errored?w.erroredValue:jsNull()
 return boundary((duplex?'Duplex':'Writable')+' getter '+key)
}
function writableSetter(key:string,self:JsValue,value:JsValue):void {
 if(!hasWritable(self))return
 const w=writableOf(self)
 if(key==='writable'){w.writable=jsTruthy(value);return}
 if(key==='destroyed'){
  const rs=readableSide(self)
  if(rs.length>0)rs[0].destroyed=jsTruthy(value)
  w.destroyed=jsTruthy(value)
  return
 }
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
 if(pipe.length===0)return
 pipe[0].reading=true
 if(pipe[0].tcp.length>0)jsTcpReadStart(pipe[0].tcp[0])
}
function readStop(pipe:PipeState):void {
 pipe.reading=false
 if(pipe.tcp.length>0)jsTcpReadStop(pipe.tcp[0])
}
/** TCP onStreamRead for one readable turn: data, UV_EOF or an error. */
function tcpReadable(r:NetRealm,socket:JsValue,pipe:PipeState):void {
 const chunk=jsTcpReceive(pipe.tcp[0])
 if(chunk.state==='pending')return
 if(chunk.state===''){
  if(pipe.consumer.length>0){pipe.bytesRead+=chunk.bytes.length;pipe.consumer[0](chunk.bytes);return}
  if(!jsTruthy(jsGet(socket,'destroyed')))unrefTimer(r,socket)
  jsNodeChildPipeData(socket,chunk.bytes)
  return
 }
 // PassReadErrorToPreviousListener: a consuming parser leaves the end to the Socket.
 if(chunk.state!=='eof'){jsCallSource(jsGet(socket,'destroy'),socket,[jsNodeErrnoException(chunk.state,'read')],'destroy',true);return}
 readStop(pipe)
 jsNodeChildPipeEnd(socket)
}
function socketRead(r:NetRealm,self:JsValue,args:JsValue[]):JsValue {
 return jsCallSource(jsGet(r.duplexPrototype,'read'),self,args,'read',true)
}
function socketDestroy(r:NetRealm,self:JsValue,args:JsValue[]):JsValue {
 const exception=jsArg(args,0),cb=jsArg(args,1)
 jsSet(self,'connecting',jsBoolean(false))
 clearTimer(r,self)
 const handle=handleOf(r,self)
 const pipe=pipeOf(handle)
 if(pipe.length>0&&!pipe[0].closed){
  const state=pipe[0],hadError=jsTruthy(exception)
  // bytesRead and kBytesWritten stay readable after destroy().
  jsSetKey(self,r.symbols.kBytesRead,jsNumber(state.bytesRead))
  jsSetKey(self,r.symbols.kBytesWritten,jsNumber(state.bytesWritten))
  state.closed=true;state.reading=false;state.consumer=[]
  if(state.tcp.length>0)jsTcpClose(state.tcp[0],():void=>{emit(self,[jsString('close'),jsBoolean(hadError)])})
  else jsNodeTaskClose(state.source,():void=>{emit(self,[jsString('close'),jsBoolean(hadError)])})
  jsSetKey(self,r.kHandle,jsNull())
  jsSet(self,'_sockname',jsNull())
  jsCallSource(cb,jsUndefined(),[exception],'cb',true)
 }else{
  jsCallSource(cb,jsUndefined(),[exception],'cb',true)
  jsNodeNextTick(():void=>emit(self,[jsString('close')]))
 }
 const server=jsGet(self,'_server')
 if(jsTruthy(server)){
  const count=jsGet(server,'_connections')
  jsSet(server,'_connections',jsNumber(count.kind==='number'?count.value-1:0/0))
  if(jsTruthy(jsGet(server,'_emitCloseIfDrained')))jsCallSource(jsGet(server,'_emitCloseIfDrained'),server,[],'_emitCloseIfDrained',true)
 }
 return jsUndefined()
}
function socketFinal(r:NetRealm,self:JsValue,args:JsValue[]):JsValue {
 const cb=jsArg(args,0)
 if(jsTruthy(jsGet(self,'connecting')))return boundary('_final while connecting')
 const pipe=pipeOf(handleOf(r,self))
 if(pipe.length>0&&pipe[0].output!==0)return boundary('end of a standard output stream (shutdown of its descriptor)')
 if(pipe.length===0||pipe[0].closed)return jsCallSource(cb,jsUndefined(),[],'cb',true)
 // uv_shutdown completes in a later loop turn; afterShutdown ignores its status.
 const state=pipe[0]
 if(state.tcp.length>0){
  // afterShutdown ignores the completion status.
  jsTcpShutdown(state.tcp[0],(code:string):void=>{jsCallSource(cb,jsUndefined(),[],'cb',true)})
  return jsUndefined()
 }
 jsNodeTaskRef(state.source,true)
 jsNodeTaskPost(state.source,():void=>{jsNodeTaskRef(state.source,false);jsCallSource(cb,jsUndefined(),[],'cb',true)})
 return jsUndefined()
}

function unrefTimer(r:NetRealm,self:JsValue):JsValue {
 let s=self
 while(s.kind!=='null'&&s.kind!=='undefined'){
  const timer=jsGetKey(s,r.symbols.timeout)
  if(jsTruthy(timer))jsCallSource(jsGet(timer,'refresh'),timer,[],'refresh',true)
  s=jsGet(s,'_parent')
 }
 return jsUndefined()
}
function clearTimer(r:NetRealm,self:JsValue):void {
 let s=self
 while(s.kind!=='null'&&s.kind!=='undefined'){
  const timer=jsGetKey(s,r.symbols.timeout)
  if(jsTruthy(timer))jsCallSource(jsNodeGlobalTimer('clearTimeout'),jsUndefined(),[timer],'clearTimeout',true)
  s=jsGet(s,'_parent')
 }
}
/** stream_base_commons setStreamTimeout over setUnrefTimeout. */
function socketSetTimeout(r:NetRealm,self:JsValue,msecs:JsValue,callback:JsValue):JsValue {
 if(jsTruthy(jsGet(self,'destroyed')))return self
 jsSet(self,'timeout',msecs)
 // getTimerDuration(msecs, 'msecs').
 if(msecs.kind!=='number')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "msecs" argument must be of type number. Received '+jsNodeReceived(msecs)))
 if(!(msecs.value>=0&&msecs.value<=2147483647))return boundary('setTimeout outside 0 to 2**31-1 ms')
 if(callback.kind!=='undefined'&&jsTypeof(callback)!=='function')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "callback" argument must be of type function. Received '+jsNodeReceived(callback)))
 const prior=jsGetKey(self,r.symbols.timeout)
 if(jsTruthy(prior))jsCallSource(jsNodeGlobalTimer('clearTimeout'),jsUndefined(),[prior],'clearTimeout',true)
 if(msecs.value===0){
  if(callback.kind!=='undefined')jsCallSource(jsGet(self,'removeListener'),self,[jsString('timeout'),callback],'removeListener',true)
  return self
 }
 const fire=jsFunctionWithArity('bound ',0,(s:JsValue,args:JsValue[]):JsValue=>{jsCallSource(jsGet(self,'_onTimeout'),self,[],'_onTimeout',true);return jsUndefined()})
 const timer=jsCallSource(jsNodeGlobalTimer('setTimeout'),jsUndefined(),[fire,msecs],'setTimeout',true)
 jsCallSource(jsGet(timer,'unref'),timer,[],'unref',true)
 jsSetKey(self,r.symbols.timeout,timer)
 if(callback.kind!=='undefined')jsCallSource(jsGet(self,'once'),self,[jsString('timeout'),callback],'once',true)
 return self
}
/** An active write suppresses the timeout while its queue still changes. */
function socketOnTimeout(r:NetRealm,self:JsValue):void {
 const pipe=pipeOf(handleOf(r,self)),last=jsGetKey(self,r.symbols.lastWriteQueueSize)
 if(last.kind==='number'&&last.value>0&&pipe.length>0&&pipe[0].tcp.length>0){
  const size=pipe[0].tcp[0].rest.length-pipe[0].tcp[0].sent
  if(last.value!==size){
   jsSetKey(self,r.symbols.lastWriteQueueSize,jsNumber(size))
   jsCallSource(jsGet(self,'_unrefTimer'),self,[],'_unrefTimer',true)
   return
  }
 }
 emit(self,[jsString('timeout')])
}
/** _getsockname and _getpeername: {address, family, port}, read once. */
function socketName(r:NetRealm,self:JsValue,peer:boolean):JsValue {
 const pipe=pipeOf(handleOf(r,self)),cache=peer?'_peername':'_sockname'
 if(peer){const known=jsGet(self,cache);if(jsTruthy(known))return known}
 if(pipe.length===0||pipe[0].tcp.length===0)return jsObjectNew()
 const known=jsGet(self,cache)
 if(jsTruthy(known))return known
 const key=pipe[0].tcp[0].key
 const out=jsNodeSocketAddress(key,peer)
 if(peer&&jsGet(out,'address').kind==='undefined')return out
 jsSet(self,cache,out)
 return out
}
/** AddressToJS over getsockname or getpeername: an empty object when it fails. */
export function jsNodeSocketAddress(key:number,peer:boolean):JsValue {
 const reply=peer?hostTcpPeerAddress(key):hostTcpLocalAddress(key),out=jsObjectNew()
 if(reply.code!=='')return out
 let six=false
 const units=utf16UnitsIntrinsic(reply.stage)
 for(let i=0;i<units.length;i++)if(units[i]===58)six=true
 jsSet(out,'address',jsString(reply.stage));jsSet(out,'family',jsString(six?'IPv6':'IPv4'));jsSet(out,'port',jsNumber(reply.count))
 return out
}
/** The bytes of one chunk as handleWriteReq sends them. */
function wireBytes(data:JsValue,encoding:JsValue):number[] {
 const name=encoding.kind==='string'?encoding.value:''
 if(name==='buffer')return jsNodeChunkBytes(data)
 if(data.kind!=='string'){boundary('handleWriteReq for this chunk');return []}
 if(name==='utf8'||name==='utf-8')return utf8Encode(data.value)
 if(name==='latin1'||name==='ascii'){
  const units=utf16UnitsIntrinsic(data.value),out:number[]=[]
  for(let i=0;i<units.length;i++)out.push(units[i]%256)
  return out
 }
 boundary('handleWriteReq for this encoding')
 return []
}
/** Socket.prototype._writeGeneric with stream_base_commons writeGeneric and writevGeneric. */
function socketWriteGeneric(r:NetRealm,self:JsValue,args:JsValue[]):JsValue {
 const data=jsArg(args,1),encoding=jsArg(args,2),cb=jsArg(args,3)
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
 if(pipe.length===0||(pipe[0].output===0&&pipe[0].tcp.length===0))return boundary('write to a child process pipe')
 let bytes:number[]=[]
 if(jsTruthy(jsArg(args,0))){
  const count=jsArrayLength(data)
  for(let i=0;i<count;i++){
   const item=jsGetIndex(data,i),part=wireBytes(jsGet(item,'chunk'),jsGet(item,'encoding'))
   if(i===0)bytes=part
   else for(let j=0;j<part.length;j++)bytes.push(part[j])
  }
 }else bytes=wireBytes(data,encoding)
 if(pipe[0].tcp.length>0){
  const size=bytes.length
  pipe[0].bytesWritten+=size
  const sent=jsTcpWrite(pipe[0].tcp[0],bytes,(code:string):void=>{
   // onWriteComplete.
   if(jsTruthy(jsGet(self,'destroyed'))){jsCallSource(cb,jsUndefined(),[jsNull()],'callback',true);return}
   if(code!==''){jsCallSource(cb,jsUndefined(),[jsNodeErrnoException(code,'write')],'callback',true);return}
   jsCallSource(jsGet(self,'_unrefTimer'),self,[],'_unrefTimer',true)
   jsSetKey(self,r.symbols.lastWriteQueueSize,jsNumber(0))
   jsCallSource(cb,jsUndefined(),[jsNull()],'callback',true)
  })
  if(sent.code!=='')jsCallSource(cb,jsUndefined(),[jsNodeErrnoException(sent.code,'write')],'cb',true)
  else if(sent.async)jsSetKey(self,r.symbols.lastWriteQueueSize,jsNumber(size))
  else jsCallSource(cb,jsUndefined(),[],'callback',true)
  return jsUndefined()
 }
 if(pipe[0].output===2)hostStderrBytes(bytes)
 else hostStdoutBytes(bytes)
 // afterWriteDispatched: a write that did not go async calls req.callback().
 jsCallSource(cb,jsUndefined(),[],'callback',true)
 return jsUndefined()
}
function rowKey(row:NodeChildMember):JsValue {
 if(row.symbol==='Symbol.dispose')return jsWellKnownSymbol('dispose')
 if(row.symbol==='Symbol.asyncDispose')return jsWellKnownSymbol('asyncDispose')
 if(row.symbol==='for nodejs.rejection')return jsRegisteredSymbol('nodejs.rejection')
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

function writableEvents(self:JsValue):void {
 const shape=jsObjectNew(),keys=['close','error','prefinish','finish','drain']
 for(let i=0;i<keys.length;i++)jsSet(shape,keys[i],jsUndefined())
 jsSet(self,'_events',shape)
}
/** function Writable(options). */
function constructWritable(self:JsValue,options:JsValue):JsValue {
 if(self.kind!=='object'||!jsInstanceOf(self,writables[0]))return jsFault('t2p: node:stream Writable called without new is not translated yet')
 jsInstallNodeSession()
 const events=jsGet(self,'_events')
 if(events.kind==='undefined'||events.kind==='null')writableEvents(self)
 const w=writableState(true,true,true),present=jsTruthy(options)
 w.decodeStrings=true
 if(present){
  const refused=['objectMode','highWaterMark','defaultEncoding','construct','signal']
  for(let i=0;i<refused.length;i++)if(jsGet(options,refused[i]).kind!=='undefined')return jsFault('t2p: node:stream Writable option '+refused[i]+' is not translated yet')
  if(jsSameFalse(jsGet(options,'decodeStrings')))w.decodeStrings=false
  if(jsSameFalse(jsGet(options,'emitClose')))w.emitClose=false
  if(jsSameFalse(jsGet(options,'autoDestroy')))w.autoDestroy=false
 }
 attachWritable(self,w)
 if(present){
  const names=['write','writev','destroy','final']
  for(let i=0;i<names.length;i++){
   const method=jsGet(options,names[i])
   if(jsTypeof(method)==='function')jsSet(self,'_'+names[i],method)
  }
 }
 jsCallSource(jsNodeStreamEmitter().value,self,[options],'EventEmitter',true)
 const own=jsGet(self,'_construct')
 if(own.kind!=='undefined'&&own.kind!=='null')return jsFault('t2p: node:stream Writable _construct is not translated yet')
 return jsUndefined()
}
/** stream.Writable and its prototype; parent is the module's legacy Stream. */
const writables:JsValue[]=[]
export function jsNodeWritable(parent:JsValue):JsValue {
 if(writables.length>0)return writables[0]
 const m=nodeWritableCallable
 const writable=jsSourceCallable(m.name,m.length,m.text,true,true,
  (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>constructWritable(self,jsArg(args,0)))
 const prototype=jsGet(writable,'prototype')
 if(writable.kind!=='object'||prototype.kind!=='object')return boundary('Writable storage')
 writable.value.proto=parent
 prototype.value.proto=jsGet(parent,'prototype')
 writables.push(writable)
 const rows=nodeWritableMembers()
 for(let i=0;i<rows.length;i++){
  const row=rows[i],k=row.key
  let call=(self:JsValue,args:JsValue[]):JsValue=>boundary('Writable.prototype.'+k)
  if(k==='end')call=(self:JsValue,args:JsValue[]):JsValue=>end(self,args)
  else if(k==='write')call=(self:JsValue,args:JsValue[]):JsValue=>write(self,args)
  else if(k==='cork')call=(self:JsValue,args:JsValue[]):JsValue=>{writableOf(self).corked++;return jsUndefined()}
  else if(k==='uncork')call=(self:JsValue,args:JsValue[]):JsValue=>{uncork(self);return jsUndefined()}
  else if(k==='destroy')call=(self:JsValue,args:JsValue[]):JsValue=>destroy(self,jsArg(args,0),jsArg(args,1))
  else if(k==='_destroy')call=(self:JsValue,args:JsValue[]):JsValue=>{jsCallSource(jsArg(args,1),jsUndefined(),[jsArg(args,0)],'cb',true);return jsUndefined()}
  else if(k==='@@for nodejs.rejection')call=(self:JsValue,args:JsValue[]):JsValue=>{jsCallSource(jsGet(self,'destroy'),self,[jsArg(args,0)],'destroy',true);return jsUndefined()}
  install(prototype.value,rowKey(row),row,call,(self:JsValue):JsValue=>writableGetter(k,self,false),(self:JsValue,value:JsValue):void=>writableSetter(k,self,value))
 }
 return writable
}

function realm():NetRealm {
 if(realms.length>0)return realms[0]
 const symbols:NetSymbols={asyncId:jsSymbolDescribed('async_id_symbol'),kHandle:jsSymbolDescribed('kHandle'),lastWriteQueueSize:jsSymbolDescribed('lastWriteQueueSize'),
  timeout:jsSymbolDescribed('timeout'),kBuffer:jsSymbolDescribed('kBuffer'),kBufferCb:jsSymbolDescribed('kBufferCb'),kBufferGen:jsSymbolDescribed('kBufferGen'),
  kSetNoDelay:jsSymbolDescribed('kSetNoDelay'),kSetKeepAlive:jsSymbolDescribed('kSetKeepAlive'),kSetKeepAliveInitialDelay:jsSymbolDescribed('kSetKeepAliveInitialDelay'),
  kSetTOS:jsSymbolDescribed('kSetTOS'),kBytesRead:jsSymbolDescribed('kBytesRead'),kBytesWritten:jsSymbolDescribed('kBytesWritten')}
 const r:NetRealm={socket:jsUndefined(),socketPrototype:jsUndefined(),duplex:jsUndefined(),duplexPrototype:jsUndefined(),kHandle:symbols.kHandle,symbols,nextAsyncId:1,
  writeAfterFIN:jsUndefined()}
 r.writeAfterFIN=jsFunctionWithArity('writeAfterFIN',3,(self:JsValue,args:JsValue[]):JsValue=>{
  if(!jsTruthy(jsGet(self,'writableEnded')))return jsCallSource(jsGet(r.duplexPrototype,'write'),self,args,'write',true)
  let cb=jsArg(args,2)
  if(jsTypeof(jsArg(args,1))==='function')cb=jsArg(args,1)
  const er=jsNodeNativeError(jsErrorClass(),'EPIPE','This socket has been ended by the other party')
  if(jsTypeof(cb)==='function'){const callback=cb;jsNodeNextTick(():void=>{jsCallSource(callback,jsUndefined(),[er],'cb',true)})}
  jsCallSource(jsGet(self,'destroy'),self,[er],'destroy',true)
  return jsBoolean(false)
 })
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
 // Duplex.prototype takes every method it lacks from Writable.prototype.
 const writablePrototype=jsGet(jsNodeWritable(readable.kind==='object'?readable.value.proto:jsUndefined()),'prototype')
 const duplexRows=nodeDuplexMembers()
 for(let i=0;i<duplexRows.length;i++){
  const row=duplexRows[i],k=row.key
  if(k==='write'||k==='cork'||k==='uncork'||k==='setDefaultEncoding'||k==='_write'||k==='end'||k==='destroy'){
   defineDataKey(duplexPrototype.value,jsString(k),jsGet(writablePrototype,k),row.enumerable,row.writable,row.configurable)
   continue
  }
  const call=(self:JsValue,args:JsValue[]):JsValue=>boundary('Duplex.prototype.'+k)
  install(duplexPrototype.value,rowKey(row),row,call,(self:JsValue):JsValue=>writableGetter(k,self,true),(self:JsValue,value:JsValue):void=>writableSetter(k,self,value))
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
  else if(k==='_writev')call=(self:JsValue,args:JsValue[]):JsValue=>{
   jsCallSource(jsGet(self,'_writeGeneric'),self,[jsBoolean(true),jsArg(args,0),jsString(''),jsArg(args,1)],'_writeGeneric',true)
   return jsUndefined()
  }
  else if(k==='setTimeout')call=(self:JsValue,args:JsValue[]):JsValue=>socketSetTimeout(r,self,jsArg(args,0),jsArg(args,1))
  else if(k==='_onTimeout')call=(self:JsValue,args:JsValue[]):JsValue=>{socketOnTimeout(r,self);return jsUndefined()}
  else if(k==='_getsockname')call=(self:JsValue,args:JsValue[]):JsValue=>socketName(r,self,false)
  else if(k==='_getpeername')call=(self:JsValue,args:JsValue[]):JsValue=>socketName(r,self,true)
  else if(k==='address')call=(self:JsValue,args:JsValue[]):JsValue=>jsCallSource(jsGet(self,'_getsockname'),self,[],'_getsockname',true)
  else if(k==='ref'||k==='unref')call=(self:JsValue,args:JsValue[]):JsValue=>{
   const pipe=pipeOf(handleOf(r,self))
   if(pipe.length===0||pipe[0].tcp.length===0)return boundary('Socket.prototype.'+k+' without a TCP handle')
   jsTcpRef(pipe[0].tcp[0],k==='ref')
   return self
  }
  else if(k==='destroySoon')call=(self:JsValue,args:JsValue[]):JsValue=>{
   if(jsTruthy(jsGet(self,'writable')))jsCallSource(jsGet(self,'end'),self,[],'end',true)
   if(jsTruthy(jsGet(self,'writableFinished')))jsCallSource(jsGet(self,'destroy'),self,[],'destroy',true)
   else jsCallSource(jsGet(self,'once'),self,[jsString('finish'),jsGet(self,'destroy')],'once',true)
   return jsUndefined()
  }
  else if(k==='setNoDelay')call=(self:JsValue,args:JsValue[]):JsValue=>{
   // Accepted connections already have TCP_NODELAY; only turning it off differs.
   const enable=jsArg(args,0).kind==='undefined'||jsTruthy(jsArg(args,0)),set=jsGetKey(self,r.symbols.kSetNoDelay)
   if(!jsTruthy(handleOf(r,self))){jsSetKey(self,r.symbols.kSetNoDelay,jsBoolean(enable));return self}
   if(!(set.kind==='boolean'&&set.value===enable))return boundary('setNoDelay change on an open connection')
   return self
  }
  else if(k==='bytesRead')get=(self:JsValue):JsValue=>{const pipe=pipeOf(handleOf(r,self));return pipe.length>0?jsNumber(pipe[0].bytesRead):jsGetKey(self,r.symbols.kBytesRead)}
  else if(k==='_bytesDispatched')get=(self:JsValue):JsValue=>{const pipe=pipeOf(handleOf(r,self));return pipe.length>0?jsNumber(pipe[0].bytesWritten):jsGetKey(self,r.symbols.kBytesWritten)}
  else if(k==='remoteAddress'||k==='remoteFamily'||k==='remotePort')get=(self:JsValue):JsValue=>jsGet(jsCallSource(jsGet(self,'_getpeername'),self,[],'_getpeername',true),k==='remoteAddress'?'address':k==='remoteFamily'?'family':'port')
  else if(k==='localAddress'||k==='localFamily'||k==='localPort')get=(self:JsValue):JsValue=>jsGet(jsCallSource(jsGet(self,'_getsockname'),self,[],'_getsockname',true),k==='localAddress'?'address':k==='localFamily'?'family':'port')
  else if(k==='_connecting')get=(self:JsValue):JsValue=>jsGet(self,'connecting')
  else if(k==='pending')get=(self:JsValue):JsValue=>jsBoolean(!jsTruthy(handleOf(r,self))||jsTruthy(jsGet(self,'connecting')))
  else if(k==='readyState')get=(self:JsValue):JsValue=>{
   const readable=jsTruthy(jsGet(self,'readable')),writable=jsTruthy(jsGet(self,'writable'))
   return jsString(jsTruthy(jsGet(self,'connecting'))?'opening':readable&&writable?'open':readable?'readOnly':writable?'writeOnly':'closed')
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
 return newSocket(source,0,readable,0,false)
}
/** onconnection's net.Socket({handle: clientHandle, allowHalfOpen, readable: true,
 * writable: true, ...}) over a connected native stream. */
export function jsNodeTcpSocket(key:number,allowHalfOpen:boolean):JsValue {return newSocket(closedSource,0,true,key,allowHalfOpen)}
/** parser.consume(handle): the socket's bytes go to the parser. */
export function jsNodeSocketConsume(socket:JsValue,consumer:(bytes:number[])=>void):boolean {
 const pipe=pipeOf(handleOf(realm(),socket))
 if(pipe.length===0||pipe[0].tcp.length===0)return false
 pipe[0].consumer=[consumer]
 return true
}
export function jsNodeSocketUnconsume(socket:JsValue):void {
 const pipe=pipeOf(handleOf(realm(),socket))
 if(pipe.length>0)pipe[0].consumer=[]
}
/** The HTTP server's onSocketResume and onSocketPause on the consumed handle. */
export function jsNodeSocketReading(socket:JsValue,reading:boolean):void {
 const r=realm(),pipe=pipeOf(handleOf(r,socket))
 if(pipe.length===0||pipe[0].closed||pipe[0].reading===reading)return
 if(reading)readStart(r,socket)
 else readStop(pipe[0])
}
export function jsNodeSocketHasHandle(socket:JsValue):boolean {return pipeOf(handleOf(realm(),socket)).length>0}
export function jsNodeSocketPrototype():JsValue {return realm().socketPrototype}
/** _writableState.needDrain and .corked = 1, which lib/_http_*.js reads and writes. */
export function jsNodeWritableSetCorked(stream:JsValue,corked:number):void {writableOf(stream).corked=corked}
/** socket[kSetNoDelay] = true for an accepted connection. */
export function jsNodeSocketNoDelay(socket:JsValue):void {jsSetKey(socket,realm().symbols.kSetNoDelay,jsBoolean(true))}
function newSocket(source:JsNodeTaskSource,output:number,readable:boolean,key:number,allowHalfOpen:boolean):JsValue {
 const r=realm()
 const self=jsObjectValue(newObject(r.socketPrototype,{kind:'ordinary'}))
 const handle=jsHostObject(jsNull(),key===0?'Pipe':'TCP',[],false)
 const pipe:PipeState={socket:self,reading:false,closed:false,bytesRead:0,bytesWritten:0,source:source,output,tcp:[],consumer:[]}
 if(key!==0)pipe.tcp.push(jsOwnNativeTcp(key,self,():void=>tcpReadable(r,self,pipe)))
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
 attachWritable(self,writableState(true,false,true))
 jsSet(self,'allowHalfOpen',jsBoolean(allowHalfOpen))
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
const stdoutStreams:JsValue[]=[],stderrStreams:JsValue[]=[]
const noSource:JsNodeTaskSource={jobs:[],cursor:0,scheduled:false,receiving:false,referenced:false,open:false,owner:{kind:'undefined'},retire:():void=>{},provider:{kind:'jobs'},frame:{kind:'undefined'}}
/** getStdout and getStderr: createWritableStdioStream(fd) for a pipe, then
 * destroySoon and the dummyDestroy that never closes the descriptor. */
/** internal/fs/sync_write_stream, process.stdout and stderr over a file or device. */
const syncWritePrototypes:JsValue[]=[]
function syncWritePrototype():JsValue {
 if(syncWritePrototypes.length>0)return syncWritePrototypes[0]
 const readable=jsNodeReadable(),writable=jsNodeWritable(readable.kind==='object'?readable.value.proto:jsUndefined())
 const m=nodeSyncWriteCallable
 const type=jsSourceCallable(m.name,m.length,m.text,true,true,
  (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>boundary('SyncWriteStream construction by application code'))
 const prototype=jsGet(type,'prototype')
 if(type.kind!=='object'||prototype.kind!=='object')return boundary('SyncWriteStream storage')
 type.value.proto=writable
 prototype.value.proto=jsGet(writable,'prototype')
 const rows=nodeSyncWriteMembers()
 for(let i=0;i<rows.length;i++){
  const row=rows[i],k=row.key
  let call=(self:JsValue,args:JsValue[]):JsValue=>boundary('SyncWriteStream.prototype.'+k)
  if(k==='_write')call=(self:JsValue,args:JsValue[]):JsValue=>{
   const fd=jsGet(self,'fd'),bytes=wireBytes(jsArg(args,0),jsArg(args,1))
   if(fd.kind==='number'&&fd.value===1)hostStdoutBytes(bytes)
   else if(fd.kind==='number'&&fd.value===2)hostStderrBytes(bytes)
   else return boundary('SyncWriteStream fd replacement')
   jsCallSource(jsArg(args,2),jsUndefined(),[],'cb',true)
   return jsUndefined()
  }
  else if(k==='destroySoon'){defineDataKey(prototype.value,jsString(k),jsGet(prototype,'destroy'),row.enumerable,row.writable,row.configurable);continue}
  install(prototype.value,rowKey(row),row,call,(self:JsValue):JsValue=>jsUndefined(),(self:JsValue,value:JsValue):void=>{})
 }
 syncWritePrototypes.push(prototype)
 return prototype
}
/** new SyncWriteStream(fd, {autoClose: false}), a Writable with {autoDestroy: true}. */
function fileStream(fd:number):JsValue {
 const self=jsObjectValue(newObject(syncWritePrototype(),{kind:'ordinary'}))
 writableEvents(self)
 const wstate=writableState(true,true,true)
 wstate.decodeStrings=true
 attachWritable(self,wstate)
 jsCallSource(jsNodeStreamEmitter().value,self,[jsUndefined()],'EventEmitter',true)
 jsSet(self,'fd',jsNumber(fd))
 jsSet(self,'readable',jsBoolean(false))
 jsSet(self,'autoClose',jsBoolean(false))
 jsSet(self,'_type',jsString('fs'))
 return self
}
/** getStdout and getStderr over createWritableStdioStream(fd). */
function standardStream(fd:number,pipe:boolean):JsValue {
 const stream=pipe?newSocket(noSource,fd,false,0,false):fileStream(fd)
 if(pipe){
  jsSet(stream,'_type',jsString('pipe'))
  jsSet(stream,'fd',jsNumber(fd))
 }
 jsSet(stream,'_isStdio',jsBoolean(true))
 jsSet(stream,'destroySoon',jsGet(stream,'destroy'))
 const m=nodeStdoutDestroyCallable
 jsSet(stream,'_destroy',jsSourceCallable(m.name,m.length,m.text,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>
  boundary('destroy of a standard output stream (dummyDestroy)')))
 return stream
}
export function jsNodeProcessStdout():JsValue {
 if(stdoutStreams.length>0)return stdoutStreams[0]
 if(hostStdoutIsTerminal())return boundary('process.stdout on a terminal (tty.WriteStream)')
 stdoutStreams.push(standardStream(1,hostStdoutIsPipe()))
 return stdoutStreams[0]
}
export function jsNodeProcessStderr():JsValue {
 if(stderrStreams.length>0)return stderrStreams[0]
 if(hostStderrIsTerminal())return boundary('process.stderr on a terminal (tty.WriteStream)')
 stderrStreams.push(standardStream(2,hostStderrIsPipe()))
 return stderrStreams[0]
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
 if(!jsNodeReadablePushBytes(socket,bytes))readStop(pipe[0])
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
