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
// native producer owns flow control). Writes, cork, construction by
// application code, timeouts, ref/unref, addresses and byte counters keep
// named boundaries.
import {type JsValue,type JsObject,jsUndefined,jsNull,jsString,jsNumber,jsBoolean,jsFault,jsGet,jsSet,jsGetKey,jsSetKey,jsTypeof,jsTruthy,
 jsObjectNew,jsSourceCallable,jsFunctionWithArity,jsHostObject,newObject,jsObjectValue,defineData,defineDataKey,defineAccessorKey,jsCallSource,
 jsWellKnownSymbol,jsSymbolDescribed,jsErrorClass,jsArg} from './core.ts'
import {jsNodeError} from './node_errors.ts'
import {jsNodeNextTick} from './node_ticks.ts'
import {type JsNodeTaskSource,jsNodeTaskSource,jsNodeTaskStart,jsNodeTaskPost,jsNodeTaskRef,jsNodeTaskClose} from './node_tasks.ts'
import {type RState,jsNodeReadableInitBytes,jsNodeReadableState,jsNodeReadablePushBytes,jsNodeReadablePrototype,jsNodeReadable,jsNodeStreamEmitter} from './node_readable.ts'
import {type NodeChildMember,nodeSocketCallable,nodeDuplexCallable,nodeSocketMembers,nodeDuplexMembers} from './node_child_process_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V

// WritableState's kState bits used by a stream that is ended without writes.
interface WState {
 ending:boolean;ended:boolean;finished:boolean;prefinished:boolean;finalCalled:boolean;destroyed:boolean;closed:boolean;closeEmitted:boolean
 errored:boolean;erroredValue:JsValue;errorEmitted:boolean;autoDestroy:boolean;emitClose:boolean;sync:boolean;pendingcb:number;writable:boolean
 onFinished:JsValue[]
}
const writableStates=weakMapNewIntrinsic<JsObject,WState>()
const noWritable:WState={ending:false,ended:false,finished:false,prefinished:false,finalCalled:false,destroyed:false,closed:false,closeEmitted:false,
 errored:false,erroredValue:{kind:'undefined'},errorEmitted:false,autoDestroy:false,emitClose:false,sync:false,pendingcb:0,writable:false,onFinished:[]}
// A Pipe handle (PipeWrap) whose bytes the child owner delivers.
interface PipeState {socket:JsValue;reading:boolean;closed:boolean;bytesRead:number;source:JsNodeTaskSource}
const pipes=weakMapNewIntrinsic<JsObject,PipeState>()
const closedSource:JsNodeTaskSource={jobs:[],cursor:0,scheduled:false,receiving:false,referenced:false,open:false,owner:{kind:'undefined'},retire:():void=>{},provider:{kind:'jobs'}}
const noPipe:PipeState={socket:{kind:'undefined'},reading:false,closed:true,bytesRead:0,source:closedSource}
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
 return w.ending&&!w.destroyed&&!w.finished&&!w.errorEmitted&&!w.closeEmitted&&!w.errored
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
  if(key==='writable'||key==='writableFinished'||key==='writableEnded'||key==='destroyed')return jsBoolean(false)
  return boundary('Duplex getter '+key+' without a WritableState')
 }
 const w=writableOf(self)
 if(key==='writable')return jsBoolean(w.writable&&!w.destroyed&&!w.errored&&!w.ending&&!w.ended)
 if(key==='writableFinished')return jsBoolean(w.finished)
 if(key==='writableEnded')return jsBoolean(w.ending)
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
 if(pipe.length===0||pipe[0].closed)return jsCallSource(cb,jsUndefined(),[],'cb',true)
 // uv_shutdown completes in a later loop turn; afterShutdown ignores its status.
 const state=pipe[0]
 jsNodeTaskRef(state.source,true)
 jsNodeTaskPost(state.source,():void=>{jsNodeTaskRef(state.source,false);jsCallSource(cb,jsUndefined(),[],'cb',true)})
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
  else if(k==='_destroy')call=(self:JsValue,args:JsValue[]):JsValue=>socketDestroy(r,self,args)
  else if(k==='_handle'){get=(self:JsValue):JsValue=>handleOf(r,self);set=(self:JsValue,value:JsValue):void=>{jsSetKey(self,r.kHandle,value)}}
  install(socketPrototype.value,rowKey(row),row,call,get,set)
 }
 return r
}

/** createSocket(pipe, readable): net.Socket({handle: pipe, readable}) over a
 * Pipe handle the child process owner feeds; the socket starts reading. */
export function jsNodeChildPipeSocket(readable:boolean):JsValue {
 const r=realm()
 const self=jsObjectValue(newObject(r.socketPrototype,{kind:'ordinary'}))
 const source=jsNodeTaskSource()
 jsNodeTaskStart(source)
 const handle=jsHostObject(jsNull(),'Pipe',[],false)
 const pipe:PipeState={socket:self,reading:false,closed:false,bytesRead:0,source:source}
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
 const wstate:WState={ending:false,ended:false,finished:false,prefinished:false,finalCalled:false,destroyed:false,
  closed:false,closeEmitted:false,errored:false,erroredValue:jsUndefined(),errorEmitted:false,autoDestroy:true,emitClose:false,sync:true,pendingcb:0,writable:true,onFinished:[]}
 if(holder.kind==='object')weakMapSetIntrinsic(writableStates,holder.value,wstate)
 jsSet(self,'_writableState',holder)
 jsSet(self,'allowHalfOpen',jsBoolean(false))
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
