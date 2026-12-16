'use t2 static'
// Caller-thread ownership of native stream handles (uv_tcp_t and an IPC uv_pipe_t)
// for Electron 44.7.0 run as Node 24.21.0. One native worker waits for readiness and
// publishes a wake; every accept, read and write happens here, on the caller thread,
// in a task turn and in the execution scope that created the handle. A write first
// tries the kernel directly, as uv_try_write does, and keeps only the rest. A handle
// is active, and can keep the loop alive, while it reads, writes or has a completion
// to deliver. Closing releases the descriptor at once; callbacks run in the close phase.
import {type JsJob,type JsValue,jsUndefined,jsFault,jsCurrentExecutionScope,type JsExecutionScope} from './core.ts'
import {hostTcpSend,hostTcpReceive,hostTcpClose,hostTcpWatch,hostTcpReady,hostTcpShutdown} from './host_tcp.ts'
import {type JsNodeTaskSource,jsNodeTaskInbox,jsNodeTaskStart,jsNodeTaskRef,jsNodeTaskClose,jsNodeTaskSignal} from './node_tasks.ts'
import {jsInstallNodeSession,jsNodeSessionPoll} from './node_session.ts'

export interface JsTcpHandle {
 key:number;source:JsNodeTaskSource;scope:JsExecutionScope;closed:boolean;refed:boolean
 // Interest already requested from the worker, and readiness it has reported.
 askedRead:boolean;askedWrite:boolean;canRead:boolean;canWrite:boolean
 // reading: uv_read_start or uv_listen. ready() is called once per readable turn.
 reading:boolean;ready:JsJob
 // The unsent rest of one asynchronous write and its completion (a code, or '').
 writing:boolean;rest:number[];sent:number;written:(code:string)=>void
 jobs:JsJob[]
}
/** One receive: bytes, or an empty chunk with 'pending', 'eof' or an error code. */
export interface JsTcpChunk {bytes:number[];state:string}
let owned:JsTcpHandle[]=[]
let polling=false
function nothing():void {}
function ignore(code:string):void {}
function untrack(handle:JsTcpHandle):void {
 const kept:JsTcpHandle[]=[]
 for(let i=0;i<owned.length;i++)if(owned[i]!==handle)kept.push(owned[i])
 owned=kept
}
function waiting(handle:JsTcpHandle):number {
 return handle.jobs.length+(handle.canRead&&handle.reading?1:0)+(handle.canWrite&&handle.writing?1:0)
}
function refresh(handle:JsTcpHandle):void {
 if(handle.closed)return
 jsNodeTaskRef(handle.source,handle.refed&&(handle.reading||handle.writing||handle.jobs.length>0))
}
function wantRead(handle:JsTcpHandle):void {
 if(handle.closed||handle.askedRead||handle.canRead)return
 handle.askedRead=true
 const reply=hostTcpWatch(handle.key,1)
 if(reply.code!==''||reply.stage==='unsupported')jsFault('t2p: native stream readiness is not implemented on this target ('+reply.code+')')
}
function wantWrite(handle:JsTcpHandle):void {
 if(handle.closed||handle.askedWrite||handle.canWrite)return
 handle.askedWrite=true
 const reply=hostTcpWatch(handle.key,2)
 if(reply.code!==''||reply.stage==='unsupported')jsFault('t2p: native stream readiness is not implemented on this target ('+reply.code+')')
}
/** Collect published readiness; called on every loop turn. */
export function jsNodeTcpUpdate():void {
 for(let i=0;i<owned.length;i++){
  const handle=owned[i]
  if(handle.closed)continue
  if(handle.askedRead||handle.askedWrite){
   const mask=hostTcpReady(handle.key).count
   if(mask===1||mask===3){handle.canRead=true;handle.askedRead=false}
   if(mask===2||mask===3){handle.canWrite=true;handle.askedWrite=false}
  }
  if(waiting(handle)>0)jsNodeTaskSignal(handle.source)
 }
}
function inScope(handle:JsTcpHandle,job:JsJob):void {handle.scope.invoke(():JsValue=>{job();return jsUndefined()})}
interface TcpStep {at:number;code:string}
/** Send as much of bytes[from..] as the kernel takes: the new offset, or a code. */
function push(handle:JsTcpHandle,bytes:number[],from:number):TcpStep {
 let at=from
 while(at<bytes.length){
  let part=bytes
  if(at>0||bytes.length>65536){
   part=[]
   for(let i=at;i<bytes.length&&part.length<65536;i++)part.push(bytes[i])
  }
  const reply=hostTcpSend(handle.key,part)
  if(reply.code!=='')return {at,code:reply.code}
  if(reply.stage==='pending')return {at,code:''}
  at+=reply.count
 }
 return {at,code:''}
}
function continueWrite(handle:JsTcpHandle):void {
 const step=push(handle,handle.rest,handle.sent)
 handle.sent=step.at
 if(step.code===''&&step.at<handle.rest.length){wantWrite(handle);return}
 const done=handle.written
 handle.writing=false;handle.rest=[];handle.sent=0;handle.written=ignore
 refresh(handle)
 inScope(handle,():void=>done(step.code))
}
function retire(handle:JsTcpHandle):void {
 if(handle.closed)return
 handle.closed=true;handle.reading=false;handle.canRead=false;handle.canWrite=false;handle.ready=nothing
 untrack(handle)
 const key=handle.key
 handle.key=0
 hostTcpClose(key)
}
/** Own a native stream, listener or adopted descriptor. ready() serves one
 * readable turn; it must read or accept, and the handle asks again by itself. */
export function jsOwnNativeTcp(key:number,owner:JsValue,ready:JsJob):JsTcpHandle {
 if(key===0)jsFault('t2p: a stream task requires a successfully opened native handle')
 jsInstallNodeSession()
 if(!polling){polling=true;jsNodeSessionPoll(jsNodeTcpUpdate)}
 const handles:JsTcpHandle[]=[]
 const count=():number=>waiting(handles[0])
 const head=():number=>waiting(handles[0])===0?0:1
 const source=jsNodeTaskInbox(count,head,():boolean=>{
  const handle=handles[0]
  if(handle.jobs.length>0){
   const job=handle.jobs[0],rest:JsJob[]=[]
   for(let i=1;i<handle.jobs.length;i++)rest.push(handle.jobs[i])
   handle.jobs=rest
   refresh(handle)
   inScope(handle,job)
   return true
  }
  // uv__stream_io serves readability before writability.
  if(handle.canRead&&handle.reading){
   handle.canRead=false
   inScope(handle,handle.ready)
   if(handle.reading)wantRead(handle)
   return true
  }
  if(handle.canWrite&&handle.writing){handle.canWrite=false;continueWrite(handle);return true}
  return false
 })
 const handle:JsTcpHandle={key,source,scope:jsCurrentExecutionScope(),closed:false,refed:true,askedRead:false,askedWrite:false,canRead:false,canWrite:false,
  reading:false,ready,writing:false,rest:[],sent:0,written:ignore,jobs:[]}
 handles.push(handle);owned.push(handle);source.owner=owner;source.retire=():void=>retire(handle)
 jsNodeTaskStart(source)
 refresh(handle)
 return handle
}
/** uv_read_start, or uv_listen for a listener. */
export function jsTcpReadStart(handle:JsTcpHandle):void {
 if(handle.closed||handle.reading)return
 handle.reading=true
 refresh(handle)
 wantRead(handle)
}
/** uv_read_stop: readiness already reported is kept for the next start. */
export function jsTcpReadStop(handle:JsTcpHandle):void {
 if(handle.closed)return
 handle.reading=false
 refresh(handle)
}
/** Up to 64 KiB, the buffer Node's stream listener allocates. */
export function jsTcpReceive(handle:JsTcpHandle):JsTcpChunk {
 let bytes:number[]=[]
 for(let round=0;round<4;round++){
  const reply=hostTcpReceive(handle.key)
  // An end or error after data is seen again by the next readable turn.
  if(reply.code!=='')return bytes.length>0?{bytes,state:''}:{bytes,state:reply.code}
  if(reply.stage==='pending')return bytes.length>0?{bytes,state:''}:{bytes,state:'pending'}
  if(reply.stage==='eof')return bytes.length>0?{bytes,state:''}:{bytes,state:'eof'}
  if(bytes.length===0)bytes=reply.data
  else for(let i=0;i<reply.data.length;i++)bytes.push(reply.data[i])
  if(reply.data.length<16384)break
 }
 return {bytes,state:''}
}
/** The immediate result of a write: an error code, or whether done() comes later. */
export interface JsTcpWrite {code:string;async:boolean}
export function jsTcpWrite(handle:JsTcpHandle,bytes:number[],done:(code:string)=>void):JsTcpWrite {
 if(handle.writing){jsFault('t2p: a native stream holds one pending write');return {code:'EINVAL',async:false}}
 const step=push(handle,bytes,0)
 if(step.code!=='')return {code:step.code,async:false}
 if(step.at===bytes.length)return {code:'',async:false}
 handle.writing=true;handle.rest=bytes;handle.sent=step.at;handle.written=done
 refresh(handle)
 wantWrite(handle)
 return {code:'',async:true}
}
/** uv_shutdown: performed now and completed in a later loop turn. */
export function jsTcpShutdown(handle:JsTcpHandle,done:(code:string)=>void):void {
 const code=hostTcpShutdown(handle.key).code
 jsTcpPost(handle,():void=>done(code))
}
export function jsTcpPost(handle:JsTcpHandle,job:JsJob):void {
 if(handle.closed)return
 handle.jobs.push(job)
 refresh(handle)
 jsNodeTaskSignal(handle.source)
}
export function jsTcpRef(handle:JsTcpHandle,referenced:boolean):void {handle.refed=referenced;refresh(handle)}
/** uv_close: an unfinished write completes with ECANCELED before closed(). */
export function jsTcpClose(handle:JsTcpHandle,closed:JsJob):void {
 if(handle.closed)return
 const writing=handle.writing,done=handle.written
 handle.writing=false;handle.rest=[];handle.written=ignore;handle.jobs=[]
 retire(handle)
 jsNodeTaskClose(handle.source,():void=>inScope(handle,():void=>{
  if(writing)done('ECANCELED')
  closed()
 }))
}
