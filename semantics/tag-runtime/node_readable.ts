'use t2 static'
// node:stream Readable and Stream for Electron 44.7.0 run as Node 24.21.0 (the
// Harness backend), transcribed from Node 24.21's internal/streams/readable.js,
// destroy.js and legacy.js for object-mode streams: the constructor and its
// options, push, read with howMuchToRead/fromList, emitReadable and
// maybeReadMore on process.nextTick, the 'data'/'readable' listener protocol,
// resume/pause/flow, endReadable with autoDestroy, and destroy with its
// error/close ticks. The ReadableState is a native record; `_readableState` reads its
// flags and length, and other fields keep named boundaries. Byte mode covers Buffer
// chunks, setEncoding's UTF-8 StringDecoder, chunk-at-a-time and whole-buffer
// reads (readableAddChunkPushByteMode, howMuchToRead, fromList) and the Duplex
// end handoff that net.Socket needs. pipe() and unpipe() follow readable.js,
// with awaitDrainWriters and pipeOnDrain; its dest !== process.stdout test does
// not create process.stdout. Pushed string chunks, other encodings, partial chunk
// reads, unshifted strings, wrap, the stream operators, construct and
// AbortSignal keep named boundaries.
import {type JsValue,type JsObject,jsUndefined,jsNull,jsString,jsNumber,jsFault,jsThrow,jsGet,jsSet,jsTypeof,jsTruthy,jsObjectNew,
 jsSourceCallable,jsHostObject,jsPartialHostObject,newObject,jsObjectValue,defineData,defineDataKey,defineAccessor,defineAccessorKey,jsCallSource,jsFunctionWithArity,
 jsInstanceOf,jsWellKnownSymbol,jsRegisteredSymbol,jsErrorClass,jsTypeErrorClass,jsArg,jsIsCallable,jsSameValue,jsStrictEqual,jsBoolean,jsErrorNew} from './core.ts'
import {type JsAsyncFrame,jsAsyncAwait,jsAsyncReturn,jsAsyncThrow,jsAsyncPushCatch,jsAsyncPushFinally,jsAsyncEndFinally} from './async.ts'
import {jsAsyncGeneratorFunction,jsAsyncGeneratorCreate,jsAsyncGeneratorYield} from './async_generator.ts'
import {jsPromiseCapability} from './promise.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {type Utf8Decoder,utf8Decoder,utf8Decode} from './utf8.ts'
import {jsNodeChunkBytes,jsNodeIsByteView} from './node_web_crypto.ts'
import {jsNodeFileBuffer,jsElectronNodeBuffer} from './node_buffer_boundary.ts'
import {jsNodeDuplexEnded,jsNodeIsProcessStdout,jsNodeWritableNeedDrain,jsNodeHasWritableState,jsNodeWritableErrorEmitted,jsNodeDuplexErrorOrDestroy} from './node_net_socket.ts'
import {jsInstallTransformTypes, jsTransformPush, jsTransformRead} from './node_transform.ts'
import {jsNodeNextTick} from './node_ticks.ts'
import {jsInstallNodeSession} from './node_session.ts'
import {type JsNode24Emitter} from './node24_events.ts'
import {jsElectronNodeEmitter} from './electron_node_events.ts'
import {type NodeStreamMember,nodeReadableText,nodeStreamText,nodeReadableMembers,nodeStreamMembers,nodeReadableStatics,nodeStreamStatics} from './node_readable_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V

// ReadableState's kState bits as separate flags.
export interface RState {
 transformBytes:boolean;objectMode:boolean;ended:boolean;endEmitted:boolean;reading:boolean;constructed:boolean;sync:boolean;needReadable:boolean;emittedReadable:boolean
 readableListening:boolean;resumeScheduled:boolean;errorEmitted:boolean;emitClose:boolean;autoDestroy:boolean;destroyed:boolean;closed:boolean;closeEmitted:boolean
 readingMore:boolean;dataEmitted:boolean;errored:boolean;erroredValue:JsValue;hasFlowing:boolean;flowing:boolean;hasPaused:boolean;paused:boolean
 dataListening:boolean;endScheduled:boolean;highWaterMark:number;buffer:JsValue[];bufferIndex:number;length:number
 // kDecoder and its StringDecoder('utf8'); encoding is '' without one.
 hasDecoder:boolean;decoder:Utf8Decoder;encoding:string
 // pipes, and awaitDrainWriters: one writer (null when none) or, with
 // kMultiAwaitDrain, the SafeSet of writers.
 pipes:JsValue[];awaitDrain:JsValue;multiAwaitDrain:boolean;awaitDrainSet:JsValue[]
}
const states=weakMapNewIntrinsic<JsObject,RState>()
function blank():RState {
 return {transformBytes:false,objectMode:true,ended:false,endEmitted:false,reading:false,constructed:true,sync:true,needReadable:false,emittedReadable:false,
  readableListening:false,resumeScheduled:false,errorEmitted:false,emitClose:true,autoDestroy:true,destroyed:false,closed:false,closeEmitted:false,
  readingMore:false,dataEmitted:false,errored:false,erroredValue:jsUndefined(),hasFlowing:false,flowing:false,hasPaused:false,paused:false,
  dataListening:false,endScheduled:false,highWaterMark:16,buffer:[],bufferIndex:0,length:0,
  hasDecoder:false,decoder:utf8Decoder(),encoding:'',pipes:[],awaitDrain:jsNull(),multiAwaitDrain:false,awaitDrainSet:[]}
}
const noState=blank()
/** Makes the objects that stand for one kind of native stream state. The constructor's
 * data fields are own accessors, the kState bits accessors of the shared prototype;
 * the remaining fields and every assignment keep named boundaries. */
export function jsNodeStreamStateObjects(label:string,own:string[],bits:string[],absent:string[],read:(holder:JsValue,key:string)=>JsValue):()=>JsValue {
 const getter=(key:string):JsValue=>jsFunctionWithArity('get',0,(self:JsValue,args:JsValue[]):JsValue=>read(self,key))
 const setter=(key:string):JsValue=>jsFunctionWithArity('set',1,(self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: assigning '+label+'.'+key+' is not translated yet'))
 const prototype=jsHostObject(jsNull(),label,bits,false),getters:JsValue[]=[],setters:JsValue[]=[]
 if(prototype.kind==='object')for(let i=0;i<bits.length;i++)defineAccessor(prototype.value,bits[i],getter(bits[i]),setter(bits[i]),false)
 for(let i=0;i<own.length;i++){getters.push(getter(own[i]));setters.push(setter(own[i]))}
 return ():JsValue=>{
  const holder=jsPartialHostObject(prototype,label,absent)
  if(holder.kind==='object')for(let i=0;i<own.length;i++)defineAccessor(holder.value,own[i],getters[i],setters[i],true)
  return holder
 }
}
const readableBits=['objectMode','ended','endEmitted','reading','errorEmitted','emitClose','autoDestroy','destroyed','closed','closeEmitted','dataEmitted']
function readStateField(holder:JsValue,key:string):JsValue {
 const state=holder.kind==='object'?weakMapGetIntrinsic(states,holder.value,noState):noState
 if(key==='length')return jsNumber(state.length)
 if(key==='highWaterMark')return jsNumber(state.highWaterMark)
 return jsBoolean(key==='objectMode'?state.objectMode:key==='ended'?state.ended:key==='endEmitted'?state.endEmitted:key==='reading'?state.reading
  :key==='errorEmitted'?state.errorEmitted:key==='emitClose'?state.emitClose:key==='autoDestroy'?state.autoDestroy:key==='destroyed'?state.destroyed
  :key==='closed'?state.closed:key==='closeEmitted'?state.closeEmitted:state.dataEmitted)
}
const readableHolders:(()=>JsValue)[]=[]
function attachState(self:JsValue,state:RState):void {
 if(readableHolders.length===0)readableHolders.push(jsNodeStreamStateObjects('ReadableState',['highWaterMark','length'],readableBits,['buffer','bufferIndex','pipes','awaitDrainWriters'],readStateField))
 const holder=readableHolders[0]()
 if(holder.kind==='object')weakMapSetIntrinsic(states,holder.value,state)
 jsSet(self,'_readableState',holder)
}
interface StreamRealm {emitter:JsNode24Emitter;readable:JsValue;readablePrototype:JsValue;stream:JsValue;streamPrototype:JsValue}
const realms:StreamRealm[]=[]

/** stream._readableState's native record, or undefined when the stream has none. */
function stateOf(stream:JsValue):RState {
 const holder=jsGet(stream,'_readableState')
 if(holder.kind==='object'&&weakMapHasIntrinsic(states,holder.value))return weakMapGetIntrinsic(states,holder.value,noState)
 if(holder.kind==='undefined'||holder.kind==='null')return noState
 jsFault('t2p: a Readable whose _readableState is not its ReadableState needs the original state protocol')
 return noState
}
function hasState(stream:JsValue):boolean {
 const holder=jsGet(stream,'_readableState')
 return holder.kind==='object'&&weakMapHasIntrinsic(states,holder.value)
}
function emit(stream:JsValue,args:JsValue[]):void {jsCallSource(jsGet(stream,'emit'),stream,args,'emit',true)}
function listenerCount(stream:JsValue,event:string):number {
 const n=jsCallSource(jsGet(stream,'listenerCount'),stream,[jsString(event)],'listenerCount',true)
 return n.kind==='number'?n.value:0
}
function boundary(message:string):JsValue {return jsFault('t2p: node:stream Readable '+message+' is not translated yet')}

// --- destroy.js ---
function checkError(err:JsValue,r:RState):void {
 if(jsTruthy(err)&&!r.errored){r.errored=true;r.erroredValue=err}
}
function destroy(stream:JsValue,err:JsValue,cb:JsValue):JsValue {
 const r=stateOf(stream)
 if(r.destroyed){if(jsTypeof(cb)==='function')jsCallSource(cb,jsUndefined(),[],'cb',true);return stream}
 checkError(err,r)
 r.destroyed=true
 if(!r.constructed)return boundary('destroy before construction')
 destroyNow(stream,err,cb)
 return stream
}
function destroyNow(self:JsValue,err:JsValue,cb:JsValue):void {
 let called=false
 const onDestroy=(error:JsValue):void=>{
  if(called)return
  called=true
  const r=stateOf(self)
  checkError(error,r)
  r.closed=true
  if(jsTypeof(cb)==='function')jsCallSource(cb,jsUndefined(),[error],'cb',true)
  if(jsTruthy(error))jsNodeNextTick(():void=>{emitErrorNT(self,error);emitCloseNT(self)})
  else jsNodeNextTick(():void=>emitCloseNT(self))
 }
 const callback=jsFunctionWithArity('onDestroy',1,(s:JsValue,args:JsValue[]):JsValue=>{onDestroy(jsArg(args,0));return jsUndefined()})
 try{jsCallSource(jsGet(self,'_destroy'),self,[jsTruthy(err)?err:jsNull(),callback],'_destroy',true)}
 catch(error){onDestroy(error as JsValue)}
}
function emitCloseNT(self:JsValue):void {
 const r=stateOf(self)
 r.closeEmitted=true
 if(r.emitClose)emit(self,[jsString('close')])
}
function emitErrorNT(self:JsValue,err:JsValue):void {
 const r=stateOf(self)
 if(r.errorEmitted)return
 r.errorEmitted=true
 emit(self,[jsString('error'),err])
}
function errorOrDestroy(stream:JsValue,err:JsValue):void {
 const r=stateOf(stream)
 if(r.destroyed)return
 if(r.autoDestroy){jsCallSource(jsGet(stream,'destroy'),stream,[err],'destroy',true);return}
 checkError(err,r)
 emitErrorNT(stream,err)
}

// --- end-of-stream.js and readable.js's async iterator ---
function aggregateTwoErrors(inner:JsValue,outer:JsValue):JsValue {
 if(jsTruthy(inner)&&jsTruthy(outer)&&!jsStrictEqual(inner,outer))return boundary('async iteration with two errors (AggregateError)')
 return jsTruthy(inner)?inner:outer
}
function isTrue(value:JsValue):boolean {return value.kind==='boolean'&&value.value}
/** utils.js isWritable: null, as the original's, is false here. */
function isWritableStream(stream:JsValue):boolean {
 return isTrue(jsGet(stream,'writable'))&&!stateOf(stream).destroyed&&jsTypeof(jsGet(stream,'write'))==='function'&&!isTrue(jsGet(stream,'writableEnded'))
}
function isReadableStream(stream:JsValue):boolean {
 const state=stateOf(stream)
 return !state.destroyed&&jsTruthy(jsGet(stream,'readable'))&&!state.endEmitted
}
/** getEosOnCloseError for the readable side: an error, or null. */
function closeError(stream:JsValue,finished:boolean):JsValue {
 const state=stateOf(stream)
 if(state.errored)return state.erroredValue
 if(!finished&&!state.endEmitted&&!(state.ended&&state.length===0))
  return jsNodeError(jsErrorClass(),'ERR_STREAM_PREMATURE_CLOSE','Premature close')
 return jsNull()
}
/** eos(stream, { writable: false }, callback): callback(error or null) once; the result removes it. */
function endOfStream(stream:JsValue,callback:(error:JsValue)=>void):()=>void {
 const state=stateOf(stream)
 let settled=false,finished=state.endEmitted||(state.ended&&state.length===0)
 // willEmitClose also requires a stream without a writable side.
 let willEmitClose=state.autoDestroy&&state.emitClose&&!state.closed&&!jsNodeHasWritableState(stream)&&jsTypeof(jsGet(stream,'write'))!=='function'
 const settle=(error:JsValue):void=>{if(!settled){settled=true;callback(error)}}
 const nop=jsFunctionWithArity('nop',0,(self:JsValue,args:JsValue[]):JsValue=>jsUndefined())
 let immediate=false,result=jsNull()
 if(state.closed){immediate=true;result=closeError(stream,finished)}
 else if(state.errorEmitted){if(!willEmitClose){immediate=true;result=state.errored?state.erroredValue:jsNull()}}
 else if((!willEmitClose||isWritableStream(stream))&&(finished||!isReadableStream(stream))){immediate=true;result=state.errored?state.erroredValue:jsNull()}
 if(immediate){
  jsCallSource(jsGet(stream,'on'),stream,[jsString('error'),nop],'on',true)
  jsNodeNextTick(():void=>settle(result))
  return ():void=>{settled=true;jsCallSource(jsGet(stream,'removeListener'),stream,[jsString('error'),nop],'removeListener',true)}
 }
 const onend=jsFunctionWithArity('onend',0,(self:JsValue,args:JsValue[]):JsValue=>{
  finished=true
  if(jsTruthy(jsGet(stream,'destroyed')))willEmitClose=false
  if(!(willEmitClose&&!jsTruthy(jsGet(stream,'writable'))))settle(jsNull())
  return jsUndefined()
 })
 const onfinish=jsFunctionWithArity('onfinish',0,(self:JsValue,args:JsValue[]):JsValue=>{
  if(jsTruthy(jsGet(stream,'destroyed')))willEmitClose=false
  if(!willEmitClose&&finished)settle(jsNull())
  return jsUndefined()
 })
 const onerror=jsFunctionWithArity('onerror',1,(self:JsValue,args:JsValue[]):JsValue=>{settle(jsArg(args,0));return jsUndefined()})
 const onclose=jsFunctionWithArity('onclose',0,(self:JsValue,args:JsValue[]):JsValue=>{settle(closeError(stream,finished));return jsUndefined()})
 const names=['aborted','end','finish','error','close'],handlers=[onclose,onend,onfinish,onerror,onclose]
 // Not every stream emits 'close' after 'aborted'.
 const first=!willEmitClose&&jsTypeof(jsGet(stream,'aborted'))==='boolean'?0:1
 for(let i=first;i<names.length;i++)jsCallSource(jsGet(stream,'on'),stream,[jsString(names[i]),handlers[i]],'on',true)
 return ():void=>{
  settled=true
  for(let i=0;i<names.length;i++)jsCallSource(jsGet(stream,'removeListener'),stream,[jsString(names[i]),handlers[i]],'removeListener',true)
 }
}
/** destroy.js destroyer(stream, null). */
function destroyer(stream:JsValue):void {
 const state=stateOf(stream)
 if(state.destroyed)return
 let err=jsNull()
 if(isReadableStream(stream)||isWritableStream(stream)){
  const abort=jsErrorNew(jsErrorClass(),'The operation was aborted')
  jsSet(abort,'code',jsString('ABORT_ERR'))
  jsSet(abort,'name',jsString('AbortError'))
  err=abort
 }
 // isServerRequest: an IncomingMessage gives its socket back first.
 if(jsTypeof(jsGet(stream,'_consuming'))==='boolean'&&jsTypeof(jsGet(stream,'_dumped'))==='boolean')jsSet(stream,'socket',jsNull())
 jsCallSource(jsGet(stream,'destroy'),stream,[err],'destroy',true)
}
interface Iteration {stream:JsValue;options:JsValue;waiting:JsValue;error:JsValue;next:JsValue;cleanup:()=>void}
function wakeIteration(i:Iteration):void {
 const resolve=i.waiting
 i.waiting=jsUndefined()
 if(resolve.kind!=='undefined')jsCallSource(resolve,jsUndefined(),[],'callback',true)
}
function finishIteration(i:Iteration,frame:JsAsyncFrame):void {
 const stream=i.stream,options=i.options
 const halfOpen=i.error.kind==='null'&&isTrue(jsGet(stream,'allowHalfOpen'))&&isTrue(jsGet(stream,'writable'))&&!isTrue(jsGet(stream,'writableEnded'))
 const keep=options.kind==='object'&&jsSameValue(jsGet(options,'destroyOnReturn'),jsBoolean(false))
 if((jsTruthy(i.error)||!keep)&&(i.error.kind==='undefined'||stateOf(stream).autoDestroy)&&!halfOpen)destroyer(stream)
 else{
  jsCallSource(jsGet(stream,'off'),stream,[jsString('readable'),i.next],'off',true)
  const cleanup=i.cleanup
  cleanup()
 }
 jsAsyncEndFinally(frame)
}
function iterate(i:Iteration,frame:JsAsyncFrame):void {
 const stream=i.stream
 const chunk=jsTruthy(jsGet(stream,'destroyed'))?jsNull():jsCallSource(jsGet(stream,'read'),stream,[],'read',true)
 if(chunk.kind!=='null'){
  jsAsyncAwait(frame,chunk,(yielded:JsAsyncFrame):void=>jsAsyncGeneratorYield(yielded,yielded.value,(resumed:JsAsyncFrame):void=>iterate(i,resumed)))
  return
 }
 if(jsTruthy(i.error)){jsAsyncThrow(frame,i.error);return}
 if(i.error.kind==='null'){jsAsyncReturn(frame,jsUndefined());return}
 const wait=jsPromiseCapability()
 i.waiting=wait.resolve
 jsAsyncAwait(frame,wait.promise,(resumed:JsAsyncFrame):void=>iterate(i,resumed))
}
function beginIteration(i:Iteration,frame:JsAsyncFrame):void {
 const stream=i.stream
 // next is the 'readable' listener (this === stream) and each wait's executor.
 i.next=jsFunctionWithArity('next',1,(self:JsValue,args:JsValue[]):JsValue=>{
  if(jsStrictEqual(self,stream))wakeIteration(i)
  else i.waiting=jsArg(args,0)
  return jsUndefined()
 })
 jsCallSource(jsGet(stream,'on'),stream,[jsString('readable'),i.next],'on',true)
 i.cleanup=endOfStream(stream,(err:JsValue):void=>{i.error=jsTruthy(err)?aggregateTwoErrors(i.error,err):jsNull();wakeIteration(i)})
 jsAsyncPushFinally(frame,(left:JsAsyncFrame):void=>finishIteration(i,left))
 jsAsyncPushCatch(frame,(caught:JsAsyncFrame):void=>{i.error=aggregateTwoErrors(i.error,caught.value);jsAsyncThrow(caught,i.error)})
 frame.state=(entered:JsAsyncFrame):void=>iterate(i,entered)
}
/** async function* createAsyncIterator(stream, options), as its suspended frames. */
function asyncIterator(stream:JsValue,options:JsValue):JsValue {
 if(!hasState(stream)||jsTypeof(jsGet(stream,'read'))!=='function')return boundary('async iteration of a legacy stream (Readable.wrap)')
 const i:Iteration={stream,options,waiting:jsUndefined(),error:jsUndefined(),next:jsUndefined(),cleanup:():void=>{}}
 const callee=jsAsyncGeneratorFunction('createAsyncIterator',2,'',(self:JsValue,receiver:JsValue,args:JsValue[]):JsValue=>
  jsAsyncGeneratorCreate(self,receiver,args,(frame:JsAsyncFrame):void=>beginIteration(i,frame)))
 const iterator=jsCallSource(callee,jsUndefined(),[stream,options],'createAsyncIterator',true)
 jsSet(iterator,'stream',stream)
 return iterator
}

// --- readable.js ---
function canPushMore(state:RState):boolean {return !state.ended&&(state.length<state.highWaterMark||state.length===0)}
function push(stream:JsValue,chunk:JsValue):boolean {
 const state=stateOf(stream)
 if(state.transformBytes)return jsTransformPush(stream,chunk)
 if(!state.objectMode){
  if(chunk.kind==='null'){state.reading=false;onEofChunk(stream,state);return false}
  if(chunk.kind==='object'&&jsInstanceOf(chunk,jsElectronNodeBuffer()))return pushBytes(stream,state,chunk,jsNodeChunkBytes(chunk))
  boundary('push in byte mode of a chunk other than a Buffer (string, TypedArray or DataView conversion)');return false
 }
 if(chunk.kind==='null'){state.reading=false;onEofChunk(stream,state);return false}
 if(state.ended){errorOrDestroy(stream,jsNodeError(jsErrorClass(),'ERR_STREAM_PUSH_AFTER_EOF','stream.push() after EOF'));return false}
 if(state.destroyed||state.errored)return false
 state.reading=false
 addChunk(stream,state,chunk,false)
 return canPushMore(state)
}
/** readableAddChunkPushByteMode for a Buffer chunk with its bytes. */
function pushBytes(stream:JsValue,state:RState,chunk:JsValue,bytes:number[]):boolean {
 if(bytes.length===0){state.reading=false;maybeReadMore(stream,state);return canPushMore(state)}
 if(state.ended){errorOrDestroy(stream,jsNodeError(jsErrorClass(),'ERR_STREAM_PUSH_AFTER_EOF','stream.push() after EOF'));return false}
 if(state.destroyed||state.errored)return false
 state.reading=false
 let value=chunk
 if(state.hasDecoder){
  const text=utf8Decode(state.decoder,bytes,false)
  if(text.length===0){maybeReadMore(stream,state);return canPushMore(state)}
  value=jsString(text)
 }
 addChunk(stream,state,value,false)
 return canPushMore(state)
}
/** Readable.prototype.unshift: the chunk goes before what is buffered. */
function unshift(stream:JsValue,source:JsValue):boolean {
 const state=stateOf(stream)
 let chunk=source
 if(state.transformBytes){boundary('unshift on a Transform');return false}
 if(chunk.kind==='null'){state.reading=false;onEofChunk(stream,state);return false}
 if(!state.objectMode){
  if(chunk.kind==='string'||state.hasDecoder){boundary('unshift with a string or an encoding');return false}
  if(chunk.kind==='object'&&!jsInstanceOf(chunk,jsElectronNodeBuffer())&&jsNodeIsByteView(chunk))chunk=jsNodeFileBuffer(jsNodeChunkBytes(chunk))
  else if(chunk.kind!=='undefined'&&!(chunk.kind==='object'&&jsInstanceOf(chunk,jsElectronNodeBuffer()))){
   errorOrDestroy(stream,jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "chunk" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received '+jsNodeReceived(chunk)))
   return false
  }
  if(chunk.kind==='undefined'||chunkLength(chunk)===0)return canPushMore(state)
 }
 if(state.endEmitted)errorOrDestroy(stream,jsNodeError(jsErrorClass(),'ERR_STREAM_UNSHIFT_AFTER_END_EVENT','stream.unshift() after end event'))
 else if(state.destroyed||state.errored)return false
 else addChunk(stream,state,chunk,true)
 return canPushMore(state)
}
/** A chunk's length in byte mode: Buffer bytes, or UTF-16 units of a decoded string. */
function chunkLength(chunk:JsValue):number {
 const n=jsGet(chunk,'length')
 return n.kind==='number'?n.value:0
}
function clearAwaitDrain(state:RState):void {
 if(state.multiAwaitDrain)state.awaitDrainSet=[]
 else state.awaitDrain=jsNull()
}
function addChunk(stream:JsValue,state:RState,chunk:JsValue,first:boolean):void {
 if(state.flowing&&!state.sync&&state.dataListening&&state.length===0){
  clearAwaitDrain(state)
  state.dataEmitted=true
  emit(stream,[jsString('data'),chunk])
 }else{
  state.length+=state.objectMode?1:chunkLength(chunk)
  if(!first)state.buffer.push(chunk)
  else if(state.bufferIndex>0){state.bufferIndex--;state.buffer[state.bufferIndex]=chunk}
  else{
   const rest=state.buffer
   state.buffer=[chunk]
   for(let i=0;i<rest.length;i++)state.buffer.push(rest[i])
  }
  if(state.needReadable)emitReadable(stream)
 }
 maybeReadMore(stream,state)
}
function howMuchToRead(n:number,state:RState):number {
 if(n<=0||(state.length===0&&state.ended))return 0
 if(state.objectMode)return 1
 if(n!==n){
  // Only flow one buffer at a time.
  if(state.flowing&&state.length>0)return chunkLength(state.buffer[state.bufferIndex])
  return state.length
 }
 if(n<=state.length)return n
 return state.ended?state.length:0
}
function read(stream:JsValue,raw:JsValue):JsValue {
 let n=0/0
 if(raw.kind==='number')n=raw.value-raw.value%1===raw.value?raw.value:0/0
 else if(raw.kind!=='undefined')return boundary('read with a non-number size')
 if(raw.kind==='number'&&raw.value%1!==0)return boundary('read with a fractional size')
 const state=stateOf(stream)
 if(state.transformBytes)return jsTransformRead(stream,raw)
 const nOrig=n
 if(n>state.highWaterMark)return boundary('read above the high water mark')
 if(n!==0)state.emittedReadable=false
 const stateLength=state.length
 if(n===0&&state.needReadable&&((state.highWaterMark!==0?stateLength>=state.highWaterMark:stateLength>0)||state.ended)){
  if(stateLength===0&&state.ended)endReadable(stream)
  else emitReadable(stream)
  return jsNull()
 }
 n=howMuchToRead(n,state)
 if(n===0&&state.ended){
  if(state.length===0)endReadable(stream)
  return jsNull()
 }
 let doRead=state.needReadable
 if(state.length===0||state.length-n<state.highWaterMark)doRead=true
 if(state.reading||state.ended||state.destroyed||state.errored||!state.constructed)doRead=false
 else if(doRead){
  state.reading=true;state.sync=true
  if(state.length===0)state.needReadable=true
  try{jsCallSource(jsGet(stream,'_read'),stream,[jsNumber(state.highWaterMark)],'_read',true)}
  catch(error){errorOrDestroy(stream,error as JsValue)}
  state.sync=false
  if(!state.reading)n=howMuchToRead(nOrig,state)
 }
 let ret:JsValue=jsNull()
 if(n>0)ret=state.objectMode?fromList(state):fromListBytes(n,state)
 if(ret.kind==='null'){
  if(state.length<=state.highWaterMark)state.needReadable=true
  n=0
 }else{
  state.length-=state.objectMode?1:n
  clearAwaitDrain(state)
 }
 if(state.length===0){
  if(!state.ended)state.needReadable=true
  if(nOrig!==n&&!(nOrig!==nOrig&&n!==n)&&state.ended)endReadable(stream)
 }
 if(ret.kind!=='null'&&!state.errorEmitted&&!state.closeEmitted){
  state.dataEmitted=true
  emit(stream,[jsString('data'),ret])
 }
 return ret
}
function fromList(state:RState):JsValue {
 if(state.length===0)return jsNull()
 // Object mode: the chunk at bufferIndex; the consumed prefix is compacted
 // as Node's buffer index does, without observable effect here.
 const ret=state.buffer[state.bufferIndex]
 state.bufferIndex++
 if(state.bufferIndex===state.buffer.length){state.buffer=[];state.bufferIndex=0}
 return ret
}
/** fromList(n, state) in byte mode: every buffered chunk, or the head chunk whole. */
function fromListBytes(n:number,state:RState):JsValue {
 if(state.length===0)return jsNull()
 const first=state.bufferIndex,count=state.buffer.length
 let ret:JsValue=jsNull()
 if(n>=state.length){
  if(state.hasDecoder){
   let text=''
   for(let i=first;i<count;i++){const part=state.buffer[i];if(part.kind==='string')text+=part.value}
   ret=jsString(text)
  }else if(count-first===1)ret=state.buffer[first]
  else{
   const all:number[]=[]
   for(let i=first;i<count;i++){const part=jsNodeChunkBytes(state.buffer[i]);for(let j=0;j<part.length;j++)all.push(part[j])}
   ret=jsNodeFileBuffer(all)
  }
  state.buffer=[];state.bufferIndex=0
  return ret
 }
 if(n===chunkLength(state.buffer[first])){
  ret=state.buffer[first]
  state.bufferIndex++
  if(state.bufferIndex===state.buffer.length){state.buffer=[];state.bufferIndex=0}
  return ret
 }
 return boundary('read of part of a buffered chunk')
}
function onEofChunk(stream:JsValue,state:RState):void {
 if(state.ended)return
 if(state.hasDecoder){
  const rest=utf8Decode(state.decoder,[],true)
  if(rest.length>0){state.buffer.push(jsString(rest));state.length+=state.objectMode?1:rest.length}
 }
 state.ended=true
 if(state.sync)emitReadable(stream)
 else{state.needReadable=false;state.emittedReadable=true;emitReadableNT(stream)}
}
function emitReadable(stream:JsValue):void {
 const state=stateOf(stream)
 state.needReadable=false
 if(!state.emittedReadable){state.emittedReadable=true;jsNodeNextTick(():void=>emitReadableNT(stream))}
}
function emitReadableNT(stream:JsValue):void {
 const state=stateOf(stream)
 if(!state.destroyed&&!state.errored&&(state.length>0||state.ended)){emit(stream,[jsString('readable')]);state.emittedReadable=false}
 if(!state.flowing&&!state.ended&&state.length<=state.highWaterMark)state.needReadable=true
 flow(stream)
}
function maybeReadMore(stream:JsValue,state:RState):void {
 if(!state.readingMore&&!state.reading&&state.constructed){state.readingMore=true;jsNodeNextTick(():void=>maybeReadMoreNT(stream,state))}
}
function maybeReadMoreNT(stream:JsValue,state:RState):void {
 while(!state.reading&&!state.ended&&(state.length<state.highWaterMark||(state.flowing&&state.length===0))){
  const len=state.length
  jsCallSource(jsGet(stream,'read'),stream,[jsNumber(0)],'read',true)
  if(len===state.length)break
 }
 state.readingMore=false
}
function on(r:StreamRealm,stream:JsValue,args:JsValue[]):JsValue {
 const res=jsCallSource(jsGet(r.emitter.prototype,'on'),stream,args,'on',true)
 const state=stateOf(stream)
 const ev=jsArg(args,0)
 if(state.transformBytes&&ev.kind==='string'&&(ev.value==='data'||ev.value==='readable'))return boundary('flowing or readable-event Transform')
 if(ev.kind==='string'&&ev.value==='data'){
  state.dataListening=true
  if(listenerCount(stream,'readable')>0)state.readableListening=true
  if(!(state.hasFlowing&&!state.flowing))jsCallSource(jsGet(stream,'resume'),stream,[],'resume',true)
 }else if(ev.kind==='string'&&ev.value==='readable'){
  if(!state.endEmitted&&!state.readableListening){
   state.readableListening=true;state.needReadable=true;state.hasFlowing=true
   state.flowing=false;state.emittedReadable=false
   if(state.length>0)emitReadable(stream)
   else if(!state.reading)jsNodeNextTick(():void=>{jsCallSource(jsGet(stream,'read'),stream,[jsNumber(0)],'read',true)})
  }
 }
 return res
}
function removeListener(r:StreamRealm,stream:JsValue,args:JsValue[]):JsValue {
 const state=stateOf(stream)
 const res=jsCallSource(jsGet(r.emitter.prototype,'removeListener'),stream,args,'removeListener',true)
 const ev=jsArg(args,0)
 if(ev.kind==='string'&&ev.value==='readable')jsNodeNextTick(():void=>updateReadableListening(stream))
 else if(ev.kind==='string'&&ev.value==='data'&&listenerCount(stream,'data')===0)state.dataListening=false
 return res
}
function removeAllListeners(r:StreamRealm,stream:JsValue,args:JsValue[]):JsValue {
 const res=jsCallSource(jsGet(r.emitter.prototype,'removeAllListeners'),stream,args,'removeAllListeners',true)
 const ev=jsArg(args,0)
 if(args.length===0||ev.kind==='undefined'||(ev.kind==='string'&&ev.value==='readable'))jsNodeNextTick(():void=>updateReadableListening(stream))
 return res
}
function updateReadableListening(self:JsValue):void {
 const state=stateOf(self)
 state.readableListening=listenerCount(self,'readable')>0
 if(state.hasPaused&&!state.paused&&state.resumeScheduled){state.hasFlowing=true;state.flowing=true}
 else if(state.dataListening)jsCallSource(jsGet(self,'resume'),self,[],'resume',true)
 else if(!state.readableListening){state.hasFlowing=false;state.flowing=false}
}
function resume(stream:JsValue):JsValue {
 const state=stateOf(stream)
 if(!state.flowing){
  state.hasFlowing=true
  state.flowing=!state.readableListening
  if(!state.resumeScheduled){state.resumeScheduled=true;jsNodeNextTick(():void=>resumeNT(stream,state))}
 }
 state.hasPaused=true;state.paused=false
 return stream
}
function resumeNT(stream:JsValue,state:RState):void {
 if(!state.reading)jsCallSource(jsGet(stream,'read'),stream,[jsNumber(0)],'read',true)
 state.resumeScheduled=false
 emit(stream,[jsString('resume')])
 flow(stream)
 if(state.flowing&&!state.reading)jsCallSource(jsGet(stream,'read'),stream,[jsNumber(0)],'read',true)
}
function pause(stream:JsValue):JsValue {
 const state=stateOf(stream)
 if(!(state.hasFlowing&&!state.flowing)){state.hasFlowing=true;state.flowing=false;emit(stream,[jsString('pause')])}
 state.hasPaused=true;state.paused=true
 return stream
}
function flow(stream:JsValue):void {
 const state=stateOf(stream)
 while(state.flowing&&jsCallSource(jsGet(stream,'read'),stream,[],'read',true).kind!=='null'){}
}
// --- readable.js pipe and unpipe ---
function indexOfStrict(list:JsValue[],value:JsValue):number {
 for(let i=0;i<list.length;i++)if(jsStrictEqual(list[i],value))return i
 return -1
}
function without(list:JsValue[],index:number):JsValue[] {
 const out:JsValue[]=[]
 for(let i=0;i<list.length;i++)if(i!==index)out.push(list[i])
 return out
}
function listen(target:JsValue,method:string,event:string,fn:JsValue):void {jsCallSource(jsGet(target,method),target,[jsString(event),fn],method,true)}
function pipeOnDrain(src:JsValue,dest:JsValue):JsValue {
 return jsFunctionWithArity('pipeOnDrainFunctionResult',0,(self:JsValue,args:JsValue[]):JsValue=>{
  const state=stateOf(src)
  // A SafeSet is never the writer itself.
  if(!state.multiAwaitDrain&&jsStrictEqual(state.awaitDrain,dest))state.awaitDrain=jsNull()
  else if(state.multiAwaitDrain){const i=indexOfStrict(state.awaitDrainSet,dest);if(i>=0)state.awaitDrainSet=without(state.awaitDrainSet,i)}
  const drained=state.multiAwaitDrain?state.awaitDrainSet.length===0:!jsTruthy(state.awaitDrain)
  if(drained&&state.dataListening)jsCallSource(jsGet(src,'resume'),src,[],'resume',true)
  return jsUndefined()
 })
}
function pipe(src:JsValue,dest:JsValue,pipeOpts:JsValue):JsValue {
 const state=stateOf(src)
 if(state.pipes.length===1&&!state.multiAwaitDrain){
  state.multiAwaitDrain=true
  state.awaitDrainSet=jsTruthy(state.awaitDrain)?[state.awaitDrain]:[]
 }
 state.pipes.push(dest)
 let doEnd=true
 if(jsTruthy(pipeOpts)){const end=jsGet(pipeOpts,'end');if(end.kind==='boolean'&&!end.value)doEnd=false}
 if(doEnd&&jsNodeIsProcessStdout(dest))doEnd=false
 let cleanedUp=false
 let ondrain:JsValue=jsUndefined(),onunpipe:JsValue=jsUndefined(),ondata:JsValue=jsUndefined(),onerror:JsValue=jsUndefined()
 let onclose:JsValue=jsUndefined(),onfinish:JsValue=jsUndefined()
 const unpipeFn=jsFunctionWithArity('unpipe',0,(self:JsValue,args:JsValue[]):JsValue=>{jsCallSource(jsGet(src,'unpipe'),src,[dest],'unpipe',true);return jsUndefined()})
 const onend=jsFunctionWithArity('onend',0,(self:JsValue,args:JsValue[]):JsValue=>{jsCallSource(jsGet(dest,'end'),dest,[],'end',true);return jsUndefined()})
 const endFn=doEnd?onend:unpipeFn
 if(state.endEmitted)jsNodeNextTick(():void=>{jsCallSource(endFn,jsUndefined(),[],'endFn',true)})
 else listen(src,'once','end',endFn)
 const cleanup=():void=>{
  listen(dest,'removeListener','close',onclose)
  listen(dest,'removeListener','finish',onfinish)
  if(ondrain.kind!=='undefined')listen(dest,'removeListener','drain',ondrain)
  listen(dest,'removeListener','error',onerror)
  listen(dest,'removeListener','unpipe',onunpipe)
  listen(src,'removeListener','end',onend)
  listen(src,'removeListener','end',unpipeFn)
  listen(src,'removeListener','data',ondata)
  cleanedUp=true
  if(ondrain.kind!=='undefined'&&(state.multiAwaitDrain||jsTruthy(state.awaitDrain))&&jsNodeWritableNeedDrain(dest))
   jsCallSource(ondrain,jsUndefined(),[],'ondrain',true)
 }
 onunpipe=jsFunctionWithArity('onunpipe',2,(self:JsValue,args:JsValue[]):JsValue=>{
  const info=jsArg(args,1)
  if(jsStrictEqual(jsArg(args,0),src)&&jsTruthy(info)){
   const unpiped=jsGet(info,'hasUnpiped')
   if(unpiped.kind==='boolean'&&!unpiped.value){jsSet(info,'hasUnpiped',jsBoolean(true));cleanup()}
  }
  return jsUndefined()
 })
 listen(dest,'on','unpipe',onunpipe)
 const pause=():void=>{
  if(!cleanedUp){
   if(state.pipes.length===1&&jsStrictEqual(state.pipes[0],dest)){state.awaitDrain=dest;state.multiAwaitDrain=false}
   else if(state.pipes.length>1&&indexOfStrict(state.pipes,dest)>=0&&indexOfStrict(state.awaitDrainSet,dest)<0)state.awaitDrainSet.push(dest)
   jsCallSource(jsGet(src,'pause'),src,[],'pause',true)
  }
  if(ondrain.kind==='undefined'){
   ondrain=pipeOnDrain(src,dest)
   listen(dest,'on','drain',ondrain)
  }
 }
 ondata=jsFunctionWithArity('ondata',1,(self:JsValue,args:JsValue[]):JsValue=>{
  try{
   const ret=jsCallSource(jsGet(dest,'write'),dest,[jsArg(args,0)],'write',true)
   if(ret.kind==='boolean'&&!ret.value)pause()
  }catch(error){jsCallSource(jsGet(dest,'destroy'),dest,[error as JsValue],'destroy',true)}
  return jsUndefined()
 })
 listen(src,'on','data',ondata)
 onerror=jsFunctionWithArity('onerror',1,(self:JsValue,args:JsValue[]):JsValue=>{
  const er=jsArg(args,0)
  jsCallSource(unpipeFn,jsUndefined(),[],'unpipe',true)
  listen(dest,'removeListener','error',onerror)
  if(listenerCount(dest,'error')===0){
   // const s = dest._writableState || dest._readableState
   if(jsNodeHasWritableState(dest)){
    if(!jsNodeWritableErrorEmitted(dest))jsNodeDuplexErrorOrDestroy(dest,er)
    else emit(dest,[jsString('error'),er])
   }else if(hasState(dest)&&!stateOf(dest).errorEmitted)errorOrDestroy(dest,er)
   else emit(dest,[jsString('error'),er])
  }
  return jsUndefined()
 })
 // prependListener(dest, 'error', onerror) of internal/streams/legacy.js.
 if(jsTypeof(jsGet(dest,'prependListener'))!=='function')return boundary('pipe into an emitter without prependListener')
 listen(dest,'prependListener','error',onerror)
 onclose=jsFunctionWithArity('onclose',0,(self:JsValue,args:JsValue[]):JsValue=>{
  listen(dest,'removeListener','finish',onfinish)
  jsCallSource(unpipeFn,jsUndefined(),[],'unpipe',true)
  return jsUndefined()
 })
 listen(dest,'once','close',onclose)
 onfinish=jsFunctionWithArity('onfinish',0,(self:JsValue,args:JsValue[]):JsValue=>{
  listen(dest,'removeListener','close',onclose)
  jsCallSource(unpipeFn,jsUndefined(),[],'unpipe',true)
  return jsUndefined()
 })
 listen(dest,'once','finish',onfinish)
 emit(dest,[jsString('pipe'),src])
 const needDrain=jsGet(dest,'writableNeedDrain')
 if(needDrain.kind==='boolean'&&needDrain.value)pause()
 else if(!state.flowing)jsCallSource(jsGet(src,'resume'),src,[],'resume',true)
 return dest
}
function unpipe(self:JsValue,dest:JsValue):JsValue {
 const state=stateOf(self)
 const info=jsObjectNew()
 jsSet(info,'hasUnpiped',jsBoolean(false))
 if(state.pipes.length===0)return self
 if(!jsTruthy(dest)){
  const dests=state.pipes
  state.pipes=[]
  jsCallSource(jsGet(self,'pause'),self,[],'pause',true)
  for(let i=0;i<dests.length;i++){
   const each=jsObjectNew()
   jsSet(each,'hasUnpiped',jsBoolean(false))
   emit(dests[i],[jsString('unpipe'),self,each])
  }
  return self
 }
 const index=indexOfStrict(state.pipes,dest)
 if(index===-1)return self
 state.pipes=without(state.pipes,index)
 if(state.pipes.length===0)jsCallSource(jsGet(self,'pause'),self,[],'pause',true)
 emit(dest,[jsString('unpipe'),self,info])
 return self
}
function endReadable(stream:JsValue):void {
 const state=stateOf(stream)
 if(!state.endEmitted&&!state.endScheduled){state.ended=true;state.endScheduled=true;jsNodeNextTick(():void=>endReadableNT(state,stream))}
}
function endReadableNT(state:RState,stream:JsValue):void {
 state.endScheduled=false
 if(!state.errored&&!state.closeEmitted&&!state.endEmitted&&state.length===0){
  state.endEmitted=true
  emit(stream,[jsString('end')])
  // A Duplex hands its writable side over (endWritableNT or the joint autoDestroy).
  if(jsNodeDuplexEnded(stream,state.autoDestroy))return
  if(state.autoDestroy)jsCallSource(jsGet(stream,'destroy'),stream,[],'destroy',true)
 }
}

/** getHighWaterMark(state, options, 'readableHighWaterMark', false). */
function highWaterMark(options:JsValue,objectMode:boolean):number {
 const raw=jsGet(options,'highWaterMark')
 if(raw.kind==='undefined'||raw.kind==='null')return objectMode?16:65536
 if(raw.kind!=='number'||raw.value!==raw.value||raw.value<0||raw.value-raw.value%1!==raw.value){
  boundary('highWaterMark validation (ERR_INVALID_ARG_VALUE with inspect)');return 0
 }
 return raw.value
}

/** function Readable(options). */
function construct(r:StreamRealm,self:JsValue,options:JsValue):JsValue {
 if(self.kind!=='object'||!jsInstanceOf(self,r.readable))return boundary('called without new')
 // Its process.nextTick work runs in the Node session's tick queue.
 jsInstallNodeSession()
 const events=jsGet(self,'_events')
 if(events.kind==='undefined'||events.kind==='null'){
  const shape=jsObjectNew()
  const keys=['close','error','data','end','readable']
  for(let i=0;i<keys.length;i++)jsSet(shape,keys[i],jsUndefined())
  jsSet(self,'_events',shape)
 }
 const state=blank()
 const present=options.kind!=='undefined'&&options.kind!=='null'
 state.objectMode=present&&jsTruthy(jsGet(options,'objectMode'))
 state.highWaterMark=present?highWaterMark(options,state.objectMode):65536
 if(present&&jsSameValue(jsGet(options,'emitClose'),{kind:'boolean',value:false}))state.emitClose=false
 if(present&&jsSameValue(jsGet(options,'autoDestroy'),{kind:'boolean',value:false}))state.autoDestroy=false
 if(present){
  const encoding=jsGet(options,'defaultEncoding')
  if(!(encoding.kind==='undefined'||encoding.kind==='null'||(encoding.kind==='string'&&(encoding.value==='utf8'||encoding.value==='utf-8'))))return boundary('defaultEncoding')
  if(jsTruthy(jsGet(options,'encoding')))return boundary('encoding (StringDecoder)')
 }
 attachState(self,state)
 if(present){
  const readFn=jsGet(options,'read');if(jsTypeof(readFn)==='function')jsSet(self,'_read',readFn)
  const destroyFn=jsGet(options,'destroy');if(jsTypeof(destroyFn)==='function')jsSet(self,'_destroy',destroyFn)
  const constructFn=jsGet(options,'construct');if(jsTypeof(constructFn)==='function')return boundary('construct option')
  if(jsTruthy(jsGet(options,'signal')))return boundary('signal option')
 }
 // Stream.call(this, options): EE.call(this, opts).
 jsCallSource(r.emitter.value,self,[options],'EventEmitter',true)
 const own=jsGet(self,'_construct')
 if(own.kind!=='undefined'&&own.kind!=='null')return boundary('_construct')
 return jsUndefined()
}

function member(row:NodeStreamMember,call:(self:JsValue,args:JsValue[])=>JsValue):JsValue {
 return jsSourceCallable(row.name,row.length,row.text,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>call(self,args))
}
function getter(row:NodeStreamMember,get:(self:JsValue)=>JsValue):JsValue {
 return jsSourceCallable(row.name,0,row.text,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>get(self))
}
function setterOf(row:NodeStreamMember,set:(self:JsValue,value:JsValue)=>void):JsValue {
 return jsSourceCallable('set',1,row.setText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{set(self,jsArg(args,0));return jsUndefined()})
}
function memberKey(key:string):JsValue {
 if(key==='@@nodejs.rejection')return jsRegisteredSymbol('nodejs.rejection')
 if(key==='@@Stream.toAsyncStreamable')return jsRegisteredSymbol('Stream.toAsyncStreamable')
 if(key==='@@Symbol.asyncDispose')return jsWellKnownSymbol('asyncDispose')
 if(key==='@@Symbol.asyncIterator')return jsWellKnownSymbol('asyncIterator')
 return jsString(key)
}
function readGetter(key:string,self:JsValue):JsValue {
 if(!hasState(self)){
  if(key==='destroyed'||key==='readableEnded'||key==='readable')return {kind:'boolean',value:false}
  return boundary('getter '+key+' without a ReadableState')
 }
 const s=stateOf(self)
 if(key==='destroyed')return {kind:'boolean',value:s.destroyed}
 if(key==='readableEnded')return {kind:'boolean',value:s.endEmitted}
 if(key==='readableFlowing')return s.hasFlowing?{kind:'boolean',value:s.flowing}:jsNull()
 if(key==='readableLength')return jsNumber(s.length)
 if(key==='readableObjectMode')return {kind:'boolean',value:s.objectMode}
 if(key==='readableHighWaterMark')return jsNumber(s.highWaterMark)
 if(key==='readableEncoding')return s.hasDecoder?jsString(s.encoding):jsNull()
 if(key==='errored')return s.errored?s.erroredValue:jsNull()
 if(key==='closed')return {kind:'boolean',value:s.closed}
 if(key==='readableDidRead')return {kind:'boolean',value:s.dataEmitted}
 if(key==='readable')return {kind:'boolean',value:!s.destroyed&&!s.errored&&!s.endEmitted}
 return boundary('getter '+key)
}
function writeSetter(key:string,self:JsValue,value:JsValue):void {
 if(!hasState(self))return
 const s=stateOf(self)
 if(key==='destroyed'){s.destroyed=jsTruthy(value);return}
 if(key==='readable'){if(jsTruthy(value))boundary('setting readable true');else{s.ended=true;s.endEmitted=true;s.readingMore=false;s.readableListening=false;s.needReadable=false;s.emittedReadable=false}return}
 boundary('setter '+key)
}

/** Readable.prototype.setEncoding(enc) with new StringDecoder(enc); UTF-8 only here. */
function setEncoding(stream:JsValue,enc:JsValue):JsValue {
 let utf8=enc.kind==='undefined'||enc.kind==='null'||(enc.kind==='string'&&enc.value==='')
 if(enc.kind==='string'){const v=enc.value;utf8=utf8||v==='utf8'||v==='utf-8'||v==='UTF8'||v==='UTF-8'||v==='Utf8'||v==='Utf-8'}
 if(!utf8)return boundary('setEncoding for an encoding other than UTF-8 (StringDecoder)')
 const state=stateOf(stream)
 if(state.transformBytes)return boundary('setEncoding on a Transform')
 const decoder=utf8Decoder()
 state.hasDecoder=true;state.decoder=decoder;state.encoding='utf8'
 // Convert the Buffers already stored.
 let content=''
 for(let i=state.bufferIndex;i<state.buffer.length;i++){
  const part=state.buffer[i]
  content+=part.kind==='string'?part.value:utf8Decode(decoder,jsNodeChunkBytes(part),false)
 }
 state.buffer=[];state.bufferIndex=0
 if(content!=='')state.buffer.push(jsString(content))
 state.length=content.length
 return stream
}
function installMember(r:StreamRealm,proto:JsObject,row:NodeStreamMember):void {
 const key=memberKey(row.key)
 if(row.accessor){
  const get=getter(row,(self:JsValue):JsValue=>readGetter(row.key,self))
  const set=row.setter?setterOf(row,(self:JsValue,value:JsValue):void=>writeSetter(row.key,self,value)):jsUndefined()
  defineAccessorKey(proto,key,get,set,row.enumerable)
  return
 }
 let call:(self:JsValue,args:JsValue[])=>JsValue=(self:JsValue,args:JsValue[]):JsValue=>boundary(row.key)
 const k=row.key
 if(k==='destroy')call=(self:JsValue,args:JsValue[]):JsValue=>destroy(self,jsArg(args,0),jsArg(args,1))
 else if(k==='_destroy')call=(self:JsValue,args:JsValue[]):JsValue=>jsCallSource(jsArg(args,1),jsUndefined(),[jsArg(args,0)],'cb',true)
 else if(k==='unshift')call=(self:JsValue,args:JsValue[]):JsValue=>({kind:'boolean',value:unshift(self,jsArg(args,0))})
 else if(k==='push')call=(self:JsValue,args:JsValue[]):JsValue=>({kind:'boolean',value:push(self,jsArg(args,0))})
 else if(k==='isPaused')call=(self:JsValue,args:JsValue[]):JsValue=>{const s=stateOf(self);return {kind:'boolean',value:s.paused||(s.hasFlowing&&!s.flowing)}}
 else if(k==='read')call=(self:JsValue,args:JsValue[]):JsValue=>read(self,jsArg(args,0))
 else if(k==='pipe')call=(self:JsValue,args:JsValue[]):JsValue=>pipe(self,jsArg(args,0),jsArg(args,1))
 else if(k==='unpipe')call=(self:JsValue,args:JsValue[]):JsValue=>unpipe(self,jsArg(args,0))
 else if(k==='setEncoding')call=(self:JsValue,args:JsValue[]):JsValue=>setEncoding(self,jsArg(args,0))
 else if(k==='_read')call=(self:JsValue,args:JsValue[]):JsValue=>jsThrow(jsNodeError(jsErrorClass(),'ERR_METHOD_NOT_IMPLEMENTED','The _read() method is not implemented'))
 else if(k==='on'||k==='addListener')call=(self:JsValue,args:JsValue[]):JsValue=>on(r,self,args)
 else if(k==='removeListener'||k==='off')call=(self:JsValue,args:JsValue[]):JsValue=>removeListener(r,self,args)
 else if(k==='removeAllListeners')call=(self:JsValue,args:JsValue[]):JsValue=>removeAllListeners(r,self,args)
 else if(k==='resume')call=(self:JsValue,args:JsValue[]):JsValue=>resume(self)
 else if(k==='pause')call=(self:JsValue,args:JsValue[]):JsValue=>pause(self)
 else if(k==='@@Symbol.asyncIterator')call=(self:JsValue,args:JsValue[]):JsValue=>asyncIterator(self,jsUndefined())
 else if(k==='iterator')call=(self:JsValue,args:JsValue[]):JsValue=>{
  const options=jsArg(args,0)
  if(options.kind!=='undefined'&&options.kind!=='object')return boundary('iterator options validation')
  return asyncIterator(self,options)
 }
 else if(k==='@@nodejs.rejection')call=(self:JsValue,args:JsValue[]):JsValue=>jsCallSource(jsGet(self,'destroy'),self,[jsArg(args,0)],'destroy',true)
 // addListener and off share their originals' function objects.
 if(k==='addListener'){defineDataKey(proto,key,jsGet(jsObjectValue(proto),'on'),row.enumerable,true,row.configurable);return}
 if(k==='off'){defineDataKey(proto,key,jsGet(jsObjectValue(proto),'removeListener'),row.enumerable,true,row.configurable);return}
 defineDataKey(proto,key,member(row,call),row.enumerable,true,row.configurable)
}

function boundaryStatics(target:JsValue,names:string[],label:string):void {
 if(target.kind!=='object')return
 for(let i=0;i<names.length;i++){
  const name=names[i]
  defineData(target.value,name,jsSourceCallable(name,0,'function '+name+'() { [native code] }',false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>
   jsFault('t2p: node:stream '+label+'.'+name+' is not translated yet')),true,true,true)
 }
}

function realm():StreamRealm {
 if(realms.length>0)return realms[0]
 const emitter=jsElectronNodeEmitter()
 const r:StreamRealm={emitter,readable:jsUndefined(),readablePrototype:jsUndefined(),stream:jsUndefined(),streamPrototype:jsUndefined()}
 realms.push(r)
 // legacy.js: function Stream(opts) { EE.call(this, opts) }, inheriting EventEmitter.
 const stream=jsSourceCallable('Stream',1,nodeStreamText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
  jsCallSource(emitter.value,self,[jsArg(args,0)],'EventEmitter',true);return jsUndefined()})
 const streamPrototype=jsGet(stream,'prototype')
 if(stream.kind!=='object'||streamPrototype.kind!=='object'||emitter.value.kind!=='object'||emitter.prototype.kind!=='object'){jsFault('t2p: node:stream realm storage unavailable');return r}
 stream.value.proto=emitter.value
 streamPrototype.value.proto=emitter.prototype
 const streamRows=nodeStreamMembers()
 for(let i=0;i<streamRows.length;i++){
  const row=streamRows[i]
  defineData(streamPrototype.value,row.key,member(row,(self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: node:stream Stream.prototype.'+row.key+' is not translated yet')),row.enumerable,true,row.configurable)
 }
 r.stream=stream;r.streamPrototype=streamPrototype
 const readable=jsSourceCallable('Readable',1,nodeReadableText,true,false,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>construct(r,self,jsArg(args,0)))
 const readablePrototype=jsGet(readable,'prototype')
 if(readable.kind!=='object'||readablePrototype.kind!=='object'){jsFault('t2p: node:stream Readable storage unavailable');return r}
 r.readable=readable;r.readablePrototype=readablePrototype
 // ObjectSetPrototypeOf(Readable.prototype, Stream.prototype); ObjectSetPrototypeOf(Readable, Stream).
 readable.value.proto=stream
 readablePrototype.value.proto=streamPrototype
 const rows=nodeReadableMembers()
 for(let i=0;i<rows.length;i++)installMember(r,readablePrototype.value,rows[i])
 boundaryStatics(readable,nodeReadableStatics,'Readable')
 for(let i=0;i<nodeStreamStatics.length;i++){
  const key=nodeStreamStatics[i],empty=jsUndefined()
  stream.value.props.push({key:jsString(key),value:empty,getter:empty,setter:empty,accessor:key==='promises',enumerable:true,writable:key!=='promises',configurable:true,unimplemented:'node:stream.'+key})
 }
 defineData(stream.value,'isDestroyed',jsFunctionWithArity('isDestroyed',1,(self:JsValue,args:JsValue[]):JsValue=>{
  const source=jsArg(args,0)
  if(source.kind!=='object')return jsNull()
  const reading=jsGet(source,'_readableState'),writing=jsGet(source,'_writableState')
  if(reading.kind!=='object'&&writing.kind!=='object')return jsNull()
  return {kind:'boolean',value:jsTruthy(jsGet(source,'destroyed'))}
 }),true,true,true)
 defineData(stream.value,'Stream',stream,true,true,true)
 defineData(stream.value,'Readable',readable,true,true,true)
 jsInstallTransformTypes(stream,readable)
 return r
}

export function jsNodeReadable():JsValue {return realm().readable}

export function jsNodeStream(): JsValue { return realm().stream }

export function jsInitTransformReadable(self: JsValue): void {
 const state=blank()
 state.transformBytes=true;state.objectMode=false;state.highWaterMark=65536;state.sync=false
 attachState(self,state)
}

export function jsTransformReadableLength(self:JsValue, length:number, consumed:boolean):void {
 const state=stateOf(self)
 state.length=length
 if(consumed)state.dataEmitted=true
}

/** A byte-mode ReadableState for a Duplex constructed natively (net.Socket):
 * emitClose and autoDestroy as its options set them, the default 64 KiB mark. */
export function jsNodeReadableInitBytes(self:JsValue,emitClose:boolean,autoDestroy:boolean):void {
 jsInstallNodeSession()
 const state=blank()
 state.objectMode=false;state.highWaterMark=65536;state.emitClose=emitClose;state.autoDestroy=autoDestroy
 attachState(self,state)
}
/** The stream's ReadableState record, for the Duplex members that share it. */
export function jsNodeReadableState(stream:JsValue):RState {return stateOf(stream)}
/** onStreamRead's stream.push(buf) with a fresh Buffer over native bytes. */
export function jsNodeReadablePushBytes(stream:JsValue,bytes:number[]):boolean {
 const state=stateOf(stream)
 if(bytes.length===0)return pushBytes(stream,state,jsNull(),bytes)
 return pushBytes(stream,state,jsNodeFileBuffer(bytes),bytes)
}
/** Readable.prototype for the Duplex prototype chain. */
export function jsNodeReadablePrototype():JsValue {return realm().readablePrototype}
/** The Stream constructor's EventEmitter, which Duplex's Stream.call reaches. */
export function jsNodeStreamEmitter():JsNode24Emitter {return realm().emitter}
