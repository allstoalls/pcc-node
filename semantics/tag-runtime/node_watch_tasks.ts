'use t2 static'
// Caller-thread ownership for native path watch events (uv_fs_event handles).
// Native workers publish and wake; events are delivered on the caller thread
// in a task turn, in the execution scope that started the watch.
import {type JsValue,jsUndefined,jsFault,jsCurrentExecutionScope} from './core.ts'
import {type HostWatchEvent,hostWatchPoll,hostWatchRelease} from './host_watch.ts'
import {type JsNodeTaskSource,jsNodeTaskInbox,jsNodeTaskStart,jsNodeTaskRef,jsNodeTaskClose,jsNodeTaskSignal} from './node_tasks.ts'
import {jsInstallNodeSession} from './node_session.ts'
export interface JsOwnedWatch {key:number;source:JsNodeTaskSource;pending:HostWatchEvent;deliver:(event:HostWatchEvent)=>void;closed:boolean}
let owned:JsOwnedWatch[]=[]
function untrack(watch:JsOwnedWatch):void {
 const kept:JsOwnedWatch[]=[]
 for(let i=0;i<owned.length;i++)if(owned[i]!==watch)kept.push(owned[i])
 owned=kept
}
function empty():HostWatchEvent {return {kind:0,code:0,named:0,name:''}}
function discard(event:HostWatchEvent):void {}
export function jsNodeWatchesUpdate():void {
 for(let i=0;i<owned.length;i++){
  const watch=owned[i]
  if(watch.key!==0&&watch.pending.kind===0)watch.pending=hostWatchPoll(watch.key)
  if(watch.pending.kind!==0)jsNodeTaskSignal(watch.source)
 }
}
function retire(watch:JsOwnedWatch):void {
 const key=watch.key;watch.key=0;watch.closed=true;watch.pending=empty();watch.deliver=discard
 untrack(watch)
 if(key!==0)hostWatchRelease(key)
}
/** Own a started native watch. persistent selects whether it keeps the loop alive. */
export function jsOwnNativeWatch(key:number,owner:JsValue,persistent:boolean,deliver:(event:HostWatchEvent)=>void):JsOwnedWatch {
 if(key===0){jsFault('t2p: watch task requires a successfully owned native watch');throw ''}
 jsInstallNodeSession()
 const watches:JsOwnedWatch[]=[]
 const peek=():number=>{
  const watch=watches[0]
  if(watch.key!==0&&watch.pending.kind===0)watch.pending=hostWatchPoll(watch.key)
  return watch.pending.kind===0?0:1
 }
 const source=jsNodeTaskInbox(peek,peek,():boolean=>{
  const watch=watches[0],event=watch.pending;watch.pending=empty()
  if(event.kind===0)return false
  watch.deliver(event)
  return true
 })
 const scope=jsCurrentExecutionScope()
 const watch:JsOwnedWatch={key,source,pending:empty(),closed:false,deliver:(event:HostWatchEvent):void=>{scope.invoke(()=>{deliver(event);return jsUndefined()})}}
 watches.push(watch);owned.push(watch);source.owner=owner;source.retire=():void=>retire(watch);jsNodeTaskRef(source,persistent);jsNodeTaskStart(source)
 return watch
}
export function jsOwnedWatchRef(watch:JsOwnedWatch,referenced:boolean):void {if(!watch.closed)jsNodeTaskRef(watch.source,referenced)}
/** uv_close: no further events are delivered, including ones already queued. */
export function jsOwnedWatchClose(watch:JsOwnedWatch):void {
 if(watch.closed)return
 retire(watch);jsNodeTaskClose(watch.source,():void=>{})
}
