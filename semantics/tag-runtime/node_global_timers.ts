'use t2 static'
// The global setTimeout, clearTimeout, setInterval and clearInterval of
// Electron 44.7.0 run as Node 24.21.0, from lib/timers.js and
// internal/timers.js: Timeout objects over the session's timer lists, with
// Node's coalesced delays, reference counting (unref/ref/hasRef), refresh,
// close, repeat re-insertion at the loop time before the callback, and
// clearTimeout's unenroll deleting a referenced timer's empty list. A Timeout
// is a host object: its internal fields (_idleTimeout, _idleStart, ...) and
// async ids are not observable, so [Symbol.toPrimitive], clearing by id,
// inspection and the TimeoutNegative/NaN/Overflow warnings keep named
// boundaries.
import {type JsValue,type JsObject,jsUndefined,jsNull,jsString,jsNumber,jsFault,jsThrow,jsGet,jsTypeof,jsToNumber,
 jsSourceCallable,newObject,objectPrototype,defineAccessor,jsPartialHostObject,jsObjectValue,defineData,defineDataKey,defineAccessorKey,jsCallSource,jsWellKnownSymbol,
 jsRegisteredSymbol,jsTypeErrorClass,jsArg,jsCall,jsEnqueueJob,jsContinuationJob,jsContinuationData,jsSetContinuationData,jsExchangeContinuationData} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {type JsNodeTimerItem,jsNodeTimerNow,jsNodeTimerSchedule,jsNodeTimerUnlink,jsNodeTimerCount} from './node_timers.ts'
import {jsInstallNodeSession} from './node_session.ts'
import {nodeTimeoutText,nodeTimeoutMembers,nodeSetTimeoutText,nodeClearTimeoutText,nodeSetIntervalText,nodeClearIntervalText,nodeSetTimeoutPromisifyGetterText,nodeQueueMicrotaskText} from './node_global_timers_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V

const TIMEOUT_MAX=2147483647
// One Timeout: _idleTimeout (after, -1 once unenrolled), _onTimeout (null once
// cleared), _timerArgs, _repeat (0 for none), _destroyed and [kRefed].
interface TimeoutState {
 after:number;callback:JsValue;cleared:boolean;args:JsValue[];hasArgs:boolean;repeat:number;destroyed:boolean;refed:boolean;item:JsNodeTimerItem[];object:JsValue
 // this[async_context_frame], captured by the Timeout constructor.
 frame:JsValue
}
const timeouts=weakMapNewIntrinsic<JsObject,TimeoutState>()
interface TimersRealm {timeout:JsValue;prototype:JsValue;setTimeout:JsValue;clearTimeout:JsValue;setInterval:JsValue;clearInterval:JsValue}
const realms:TimersRealm[]=[]
const blocked=['_idleTimeout','_idlePrev','_idleNext','_idleStart','_onTimeout','_timerArgs','_repeat','_destroyed']

function stateOf(value:JsValue):TimeoutState[] {
 if(value.kind==='object'&&weakMapHasIntrinsic(timeouts,value.value))return [weakMapGetIntrinsic(timeouts,value.value,dummy())]
 return []
}
function dummy():TimeoutState {return {after:1,callback:jsUndefined(),cleared:true,args:[],hasArgs:false,repeat:0,destroyed:true,refed:false,item:[],object:jsUndefined(),frame:jsUndefined()}}

/** validateFunction(callback, 'callback'). */
function validateCallback(callback:JsValue):void {
 if(jsTypeof(callback)!=='function')jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "callback" argument must be of type function. Received '+jsNodeReceived(callback)))
}
/** The Timeout constructor's coalescing of `after`. */
function coalesce(raw:JsValue):number {
 if(raw.kind==='undefined')return 1
 const after=jsToNumber(raw)
 if(after>=1&&after<=TIMEOUT_MAX)return after
 if(after>TIMEOUT_MAX){jsFault('t2p: a timer above 2**31-1 needs process.emitWarning (TimeoutOverflowWarning)');return 1}
 if(after<0){jsFault('t2p: a negative timer delay needs process.emitWarning (TimeoutNegativeWarning)');return 1}
 if(after!==after){jsFault('t2p: a NaN timer delay needs process.emitWarning (TimeoutNaNWarning)');return 1}
 return 1
}

/** insert(timer, msecs, start). */
function insert(state:TimeoutState,start:number):void {
 if(enrolled(state))jsNodeTimerUnlink(state.item[0],false)
 const msecs=state.after-state.after%1
 state.item=[jsNodeTimerSchedule(msecs,start,():void=>fire(state))]
}
function enrolled(state:TimeoutState):boolean {return state.item.length>0&&state.item[0].enrolled}

/** listOnTimeout for one timer, after L.remove(timer). */
function fire(state:TimeoutState):void {
 // A nextTick can refresh the already selected Timeout. Native L.remove(timer)
 // then removes its new list membership before calling the original callback.
 if(enrolled(state))jsNodeTimerUnlink(state.item[0],false)
 if(state.cleared){
  if(!state.destroyed){state.destroyed=true;if(state.refed)jsNodeTimerCount(-1)}
  return
 }
 const start=state.repeat!==0?jsNodeTimerNow():0
 const prior=jsExchangeContinuationData(state.frame)
 try{jsCallSource(state.callback,state.object,state.hasArgs?state.args:[],'_onTimeout',true)}
 finally{
  if(state.repeat!==0&&state.after!==-1){state.after=state.repeat;insert(state,start)}
  else if(!enrolled(state)&&!state.destroyed){
   state.destroyed=true
   if(state.refed)jsNodeTimerCount(-1)
  }
  jsSetContinuationData(prior)
 }
}

/** unenroll(item) after clearTimeout set _onTimeout to null. */
function unenroll(state:TimeoutState):void {
 if(state.destroyed)return
 state.destroyed=true
 if(state.item.length>0)jsNodeTimerUnlink(state.item[0],state.refed)
 if(state.refed)jsNodeTimerCount(-1)
 state.after=-1
}

function create(r:TimersRealm,callback:JsValue,after:JsValue,args:JsValue[],repeat:boolean):JsValue {
 validateCallback(callback)
 jsInstallNodeSession()
 const delay=coalesce(after)
 const object=jsPartialHostObject(r.prototype,'Timeout',blocked)
 const state:TimeoutState={after:delay,callback,cleared:false,args,hasArgs:args.length>0,repeat:repeat?delay:0,destroyed:false,refed:true,item:[],object,frame:jsContinuationData()}
 if(object.kind==='object')weakMapSetIntrinsic(timeouts,object.value,state)
 // incRefCount in the constructor, then insert at the cached loop time.
 jsNodeTimerCount(1)
 insert(state,jsNodeTimerNow())
 return object
}
function clear(timer:JsValue):JsValue {
 const states=stateOf(timer)
 if(states.length>0){
  const state=states[0]
  if(state.cleared)return jsUndefined()
  state.cleared=true
  state.callback=jsNull()
  unenroll(state)
  return jsUndefined()
 }
 if(timer.kind==='object'){
  const onTimeout=jsGet(timer,'_onTimeout')
  if(onTimeout.kind!=='undefined'&&onTimeout.kind!=='null'&&!(onTimeout.kind==='boolean'&&!onTimeout.value))return jsFault('t2p: clearTimeout of a non-Timeout object needs the original unenroll protocol')
 }
 // A number or string clears through knownTimersById, filled only by
 // [Symbol.toPrimitive], which keeps a boundary: nothing is registered.
 return jsUndefined()
}

function method(r:TimersRealm,key:string,self:JsValue):JsValue {
 const states=stateOf(self)
 if(states.length===0)return jsFault('t2p: Timeout.prototype.'+key+' on a non-Timeout receiver needs the original field protocol')
 const s=states[0]
 if(key==='unref'){if(s.refed){s.refed=false;if(!s.destroyed)jsNodeTimerCount(-1)}return self}
 if(key==='ref'){if(!s.refed){s.refed=true;if(!s.destroyed)jsNodeTimerCount(1)}return self}
 if(key==='hasRef')return {kind:'boolean',value:s.refed}
 if(key==='refresh'){
  // active(this) / unrefActive(this): insertGuarded(item, refed, getLibuvNow()).
  if(s.after<0)return self
  insert(s,jsNodeTimerNow())
  if(s.destroyed){s.destroyed=false;if(s.refed)jsNodeTimerCount(1)}
  return self
 }
 if(key==='close'||key==='@@Symbol.dispose'){clear(self);return key==='close'?self:jsUndefined()}
 return jsFault('t2p: Timeout.prototype['+key+'] needs async ids and util.inspect')
}

function rest(args:JsValue[],from:number):JsValue[] {
 const out:JsValue[]=[]
 for(let i=from;i<args.length;i++)out.push(args[i])
 return out
}

function realm():TimersRealm {
 if(realms.length>0)return realms[0]
 const timeout=jsSourceCallable('Timeout',5,nodeTimeoutText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>
  jsFault('t2p: constructing Timeout directly needs the internal timer list protocol'))
 const prototype=jsGet(timeout,'prototype')
 const r:TimersRealm={timeout,prototype,setTimeout:jsUndefined(),clearTimeout:jsUndefined(),setInterval:jsUndefined(),clearInterval:jsUndefined()}
 realms.push(r)
 if(prototype.kind!=='object'){jsFault('t2p: Timeout realm storage unavailable');return r}
 const rows=nodeTimeoutMembers()
 for(let i=0;i<rows.length;i++){
  const row=rows[i]
  let key:JsValue=jsString(row.key)
  if(row.key==='@@nodejs.util.inspect.custom')key=jsRegisteredSymbol('nodejs.util.inspect.custom')
  else if(row.key==='@@Symbol.dispose')key=jsWellKnownSymbol('dispose')
  else if(row.key==='@@Symbol.toPrimitive')key=jsWellKnownSymbol('toPrimitive')
  const name=row.key
  defineDataKey(prototype.value,key,jsSourceCallable(row.name,row.length,row.text,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>method(r,name,self)),row.enumerable,true,true)
 }
 r.setTimeout=jsSourceCallable('setTimeout',2,nodeSetTimeoutText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>create(r,jsArg(args,0),jsArg(args,1),rest(args,2),false))
 r.clearTimeout=jsSourceCallable('clearTimeout',1,nodeClearTimeoutText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>clear(jsArg(args,0)))
 r.setInterval=jsSourceCallable('setInterval',2,nodeSetIntervalText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>create(r,jsArg(args,0),jsArg(args,1),rest(args,2),true))
 r.clearInterval=jsSourceCallable('clearInterval',1,nodeClearIntervalText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>clear(jsArg(args,0)))
 // setTimeout[util.promisify.custom] is timers/promises' setTimeout.
 if(r.setTimeout.kind==='object')defineAccessorKey(r.setTimeout.value,jsRegisteredSymbol('nodejs.util.promisify.custom'),
  jsSourceCallable('get',0,nodeSetTimeoutPromisifyGetterText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>
   jsFault('t2p: setTimeout[util.promisify.custom] needs the timers/promises module value')),jsUndefined(),true)
 return r
}

export function jsNodeGlobalTimer(name:string):JsValue {
 const r=realm()
 if(name==='setTimeout')return r.setTimeout
 if(name==='clearTimeout')return r.clearTimeout
 if(name==='setInterval')return r.setInterval
 if(name==='clearInterval')return r.clearInterval
 return jsFault('t2p: Node global.'+name+' is not translated yet')
}

let microtask:JsValue=jsUndefined()
/** queueMicrotask(callback) of internal/process/task_queues.js: its
 * AsyncResource keeps the caller's async context frame for the callback. */
export function jsNodeQueueMicrotask():JsValue {
 if(microtask.kind==='undefined')microtask=jsSourceCallable('queueMicrotask',1,nodeQueueMicrotaskText,true,true,
  (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
   const callback=jsArg(args,0)
   validateCallback(callback)
   jsEnqueueJob(jsContinuationJob(():void=>{jsCall(callback,jsUndefined(),[])}))
   return jsUndefined()
  })
 return microtask
}

let timersModule:JsValue=jsUndefined()
export function jsNodeTimersModule():JsValue {
 if(timersModule.kind!=='undefined')return timersModule
 const object=newObject(jsObjectValue(objectPrototype),{kind:'ordinary'})
 const keys=['setTimeout','clearTimeout','setImmediate','clearImmediate','setInterval','clearInterval']
 const empty=jsUndefined()
 for(let i=0;i<keys.length;i++){
  const name=keys[i]
  if(name==='setImmediate'||name==='clearImmediate'){
   object.props.push({key:jsString(name),value:empty,getter:empty,setter:empty,accessor:false,
    enumerable:true,writable:true,configurable:true,unimplemented:'node:timers.'+name})
  }else defineData(object,name,jsNodeGlobalTimer(name),true,true,true)
 }
 const getter=jsSourceCallable('get',0,"get() {\n      timersPromises ??= require('timers/promises');\n      return timersPromises;\n    }",false,true,
  (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: node:timers.promises needs the timers/promises module object'))
 defineAccessor(object,'promises',getter,empty,true)
 timersModule=jsObjectValue(object)
 return timersModule
}
