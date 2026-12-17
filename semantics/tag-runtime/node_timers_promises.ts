'use t2 static'
// Original Node22 timers/promises.setTimeout over the shared timer lists.
// Electron run as Node 24.21 also has scheduler.yield and scheduler.wait.
// AbortSignal cancellation and the other exports keep named boundaries.
import {type JsValue,jsUndefined,jsArg,jsCall,jsBoolean,jsGetKey,jsObjectValue,jsSymbolDescribed,newObject,objectPrototype,defineData,defineDataKey,jsDeferredProperty,jsGet,jsThrow,jsFault,jsIsArray,jsIsCallable,jsObjectNew,jsSourceCallable,jsTruthy,jsTypeErrorClass} from './core.ts'
import {jsPromiseCapability,jsPromiseRejectIntrinsic} from './promise.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {jsNodeTimerInsert} from './node_timers.ts'
import {jsInstallNodeSession} from './node_session.ts'
import {jsNodeImmediate} from './node_immediates.ts'
import {nodeSchedulerYieldText,nodeSchedulerWaitText} from './node_file_handle_metadata.ts'
import {nodeTimersSetTimeoutText} from './node_timers_metadata.ts'
// validateNumber/validateObject/validateBoolean in their original order. The
// options object is read as the original does: signal, ref, then ref again
// when it is defined.
function validate(after:JsValue,options:JsValue):void {
 if(after.kind!=='undefined'&&after.kind!=='number'){
  jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "delay" argument must be of type number. Received ${jsNodeReceived(after)}`));return
 }
 if(options.kind!=='object'||jsIsArray(options)||jsIsCallable(options)){
  jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "options" argument must be of type object. Received ${jsNodeReceived(options)}`));return
 }
 if(jsGet(options,'signal').kind!=='undefined'){jsFault('t2p: timers/promises AbortSignal cancellation requires its original Node event protocol');return}
 if(jsGet(options,'ref').kind!=='undefined'){
  const ref=jsGet(options,'ref')
  if(ref.kind!=='boolean')jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "options.ref" property must be of type boolean. Received ${jsNodeReceived(ref)}`))
 }
}
function setTimeoutCall(self:JsValue,args:JsValue[]):JsValue {return setTimeoutFrom(args,false)}
function electronSetTimeoutCall(self:JsValue,args:JsValue[]):JsValue {return setTimeoutFrom(args,true)}
function setTimeoutFrom(args:JsValue[],electron:boolean):JsValue {
 const after=jsArg(args,0),value=jsArg(args,1)
 // options = kEmptyObject applies to an omitted or undefined argument only.
 const supplied=jsArg(args,2)
 const options=supplied.kind==='undefined'?jsObjectNew():supplied
 try {validate(after,options)}
 catch(error){return jsPromiseRejectIntrinsic(error as JsValue)}
 // const { signal, ref = true } = options: a second observation of both.
 if(jsGet(options,'signal').kind!=='undefined')return jsFault('t2p: timers/promises AbortSignal cancellation requires its original Node event protocol')
 const selected=jsGet(options,'ref')
 // Timeout tests the destructured value by truthiness; the default is true.
 const referenced=selected.kind==='undefined'?true:jsTruthy(selected)
 // Node 24.21's Timeout constructor warns once per process for a negative or
 // NaN delay (TimeoutNegativeWarning, TimeoutNaNWarning) before using 1.
 if(electron&&after.kind==='number'&&(after.value!==after.value||after.value<0))return jsFault('t2p: Node 24 TimeoutNegativeWarning/TimeoutNaNWarning requires the original process warning protocol')
 const result=jsPromiseCapability()
 jsInstallNodeSession()
 // after *= 1: undefined and NaN select the minimum delay inside the timer source.
 jsNodeTimerInsert(after.kind==='number'?after.value:0/0,referenced,():void=>{jsCall(result.resolve,jsUndefined(),[value])})
 return result.promise
}
let setTimeoutValue:JsValue=jsUndefined()
export function jsNodeTimersPromisesBinding(name:string):JsValue {
 if(name==='setTimeout'){
  if(setTimeoutValue.kind==='undefined')setTimeoutValue=jsSourceCallable('setTimeout',2,nodeTimersSetTimeoutText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>setTimeoutCall(self,args))
  return setTimeoutValue
 }
 return jsFault('t2p: timers/promises.'+name+' is not translated yet')
}
/** timers/promises setImmediate() without arguments. */
function immediatePromise():JsValue {
 const result=jsPromiseCapability()
 jsInstallNodeSession()
 jsNodeImmediate(():void=>{jsCall(result.resolve,jsUndefined(),[jsUndefined()])},true)
 return result.promise
}
let schedulerValue:JsValue=jsUndefined()
/** The only Scheduler: {[kScheduler]: true} over Scheduler.prototype. */
function scheduler():JsValue {
 if(schedulerValue.kind!=='undefined')return schedulerValue
 const proto=newObject(jsObjectValue(objectPrototype),{kind:'ordinary'}),value=newObject(jsObjectValue(proto),{kind:'ordinary'})
 const kScheduler=jsSymbolDescribed('kScheduler')
 const member=(name:string,length:number,text:string):void=>defineData(proto,name,jsSourceCallable(name,length,text,false,true,
  (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
   if(!jsTruthy(jsGetKey(self,kScheduler)))return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_THIS','Value of "this" must be of type Scheduler'))
   return name==='yield'?immediatePromise():setTimeoutFrom([jsArg(args,0),jsUndefined(),jsArg(args,1)],true)
  }),false,true,true)
 jsDeferredProperty(jsObjectValue(proto),'constructor','timers/promises Scheduler',false,false)
 member('yield',0,nodeSchedulerYieldText)
 member('wait',2,nodeSchedulerWaitText)
 defineDataKey(value,kScheduler,jsBoolean(true),true,true,true)
 schedulerValue=jsObjectValue(value)
 return schedulerValue
}
let electronSetTimeoutValue:JsValue=jsUndefined()
/** Electron 44.7.0 run as Node: Node 24.21's timers/promises over the same timer lists. */
export function jsElectronNodeTimersPromisesBinding(name:string):JsValue {
 if(name==='setTimeout'){
  if(electronSetTimeoutValue.kind==='undefined')electronSetTimeoutValue=jsSourceCallable('setTimeout',2,nodeTimersSetTimeoutText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>electronSetTimeoutCall(self,args))
  return electronSetTimeoutValue
 }
 if(name==='scheduler')return scheduler()
 return jsFault('t2p: Electron run-as-Node timers/promises.'+name+' is not translated yet')
}
