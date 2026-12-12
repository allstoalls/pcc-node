'use t2 static'
// Caller-thread ownership for native child events. This is not ChildProcess API admission.
import {type JsValue,jsUndefined,jsFault,jsCurrentExecutionScope} from './core.ts'
import {type HostChildStart,type HostChildEvent,hostChildPoll,hostChildSignal,hostChildRelease} from './host_child.ts'
import {type JsNodeTaskSource,jsNodeTaskInbox,jsNodeTaskStart,jsNodeTaskRef,jsNodeTaskClose,jsNodeTaskSignal} from './node_tasks.ts'
import {jsInstallNodeSession} from './node_session.ts'
export interface JsOwnedChild {key:number;source:JsNodeTaskSource;pending:HostChildEvent;deliver:(event:HostChildEvent)=>void;closed:boolean}
let owned:JsOwnedChild[]=[]
function untrack(child:JsOwnedChild):void {
 const kept:JsOwnedChild[]=[]
 for(let i=0;i<owned.length;i++)if(owned[i]!==child)kept.push(owned[i])
 owned=kept
}
export function jsNodeChildrenUpdate():void {
 for(let i=0;i<owned.length;i++){
  const child=owned[i]
  if(child.key!==0&&child.pending.kind===0)child.pending=hostChildPoll(child.key)
  if(child.pending.kind!==0)jsNodeTaskSignal(child.source)
 }
}
function empty():HostChildEvent {return {kind:0,data:[],exitKind:0,value:0}}
function discard(event:HostChildEvent):void {}
function retire(child:JsOwnedChild):void {
 const key=child.key;child.key=0;child.closed=true;child.pending=empty();child.deliver=discard
 untrack(child)
 if(key!==0)hostChildRelease(key)
}
export function jsOwnNativeChild(start:HostChildStart,owner:JsValue,deliver:(event:HostChildEvent)=>void):JsOwnedChild {
 if(start.code!==''||start.child===0){jsFault('t2p: child task requires a successfully owned process');throw ''}
 jsInstallNodeSession()
 // The inbox closures obtain the assigned state only after installation.
 const children:JsOwnedChild[]=[]
 const peek=():number=>{
  const child=children[0]
  if(child.key!==0&&child.pending.kind===0)child.pending=hostChildPoll(child.key)
  return child.pending.kind===0?0:1
 }
 const source=jsNodeTaskInbox(peek,peek,():boolean=>{
  const child=children[0],event=child.pending;child.pending=empty()
  if(event.kind===0)return false
  if(event.kind===6){
   hostChildRelease(child.key);child.key=0;child.closed=true
   untrack(child)
   jsNodeTaskClose(child.source,():void=>{try{child.deliver(event)}finally{child.deliver=discard}})
  }else child.deliver(event)
  return true
 })
 const scope=jsCurrentExecutionScope()
 const child:JsOwnedChild={key:start.child,source,pending:empty(),closed:false,deliver:(event:HostChildEvent):void=>{scope.invoke(()=>{deliver(event);return jsUndefined()})}}
 children.push(child);owned.push(child);source.owner=owner;source.retire=():void=>retire(child);jsNodeTaskRef(source,true);jsNodeTaskStart(source)
 return child
}
export function jsOwnedChildSignal(child:JsOwnedChild,kill:boolean):boolean {if(child.key===0)return false;return hostChildSignal(child.key,kill)}
export function jsOwnedChildCancel(child:JsOwnedChild):void {
 if(child.closed)return
 retire(child);jsNodeTaskClose(child.source,():void=>{})
}
