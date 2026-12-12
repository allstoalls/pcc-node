'use t2 static'
import { jsObjectPrototype } from './core.ts'
// Original Node public argument/property order over the shared listener state.
import { type JsValue, type JsObject, type JsCall, jsUndefined, jsNull, jsString,
  jsNumber, jsBoolean, jsArg, jsGet, jsGetProperty, jsCall, jsIsCallable,
  jsTruthy, jsToString, jsToNumber, jsSameValue, jsInstanceOf, jsIn,
  jsObjectValue, newObject, objectPrototype, defineData, defineDataKey,
  jsArrayNew, jsConstruct, jsThrow, jsThrowTypeError, jsFault,
  jsTypeErrorClass, jsErrorClass, jsRangeErrorClass, jsStringGlobal,
  jsInstallEntryCheck } from './core.ts'
import { jsNodeError, jsNodeReceived } from './node_errors.ts'
import { type JsNodeTarget, jsNodeTarget, jsNodeAdd, jsNodeAddWithWeak, jsNodeRemove,
  jsNodeRemoveAll, jsNodeListenerCount, jsNodeEventNames, jsNodeHybridDispatch,
  jsNodeEventWriteSlot, jsNodeEmptyEvent } from './node_events.ts'
import { jsEventClass, jsCustomEventClass, jsEventDispatchState,
  jsEventPrivateKey, jsEventNativeKey, jsEventNativeMethod,
  jsEventNativeConstructor, jsEventInstallInventory } from './event_values.ts'
import { eventNativeProperties, eventNativeSlot } from './event_metadata.ts'
import { jsNodeTicksPending } from './node_ticks.ts'

declare function weakMapNewIntrinsic<K extends object, V>(): WeakMap<K, V>
declare function weakMapSetIntrinsic<K extends object, V>(map: WeakMap<K, V>, key: K, value: V): void
declare function weakMapHasIntrinsic<K extends object, V>(map: WeakMap<K, V>, key: K): boolean
declare function weakMapGetIntrinsic<K extends object, V>(map: WeakMap<K, V>, key: K, fallback: V): V
const targets = weakMapNewIntrinsic<JsObject, JsNodeTarget>()
const emptyTarget = jsNodeTarget(jsUndefined())
const emptyOptions = jsObjectValue(newObject(jsNull(), {kind:'ordinary'}))
const targetPrototype = newObject(jsObjectValue(objectPrototype), {kind:'ordinary'})
const nodePrototype = newObject(jsObjectValue(targetPrototype), {kind:'ordinary'})
let targetConstructor: JsValue = jsUndefined()
let nodeConstructor: JsValue = jsUndefined()
let installed = false

function key(role: string): JsValue { return jsEventPrivateKey('target_' + role) }
function field(self: JsValue, role: string): JsValue { return jsGetProperty(self, key(role)) }
function put(self: JsValue, role: string, value: JsValue): void { jsNodeEventWriteSlot(self, key(role), value) }
function invalid(name: string, type: string, value: JsValue): JsValue {
  return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE', `The "${name}" argument must be ${type}. Received ${jsNodeReceived(value)}`))
}
function brand(self: JsValue, node: boolean): void {
  let constructor: JsValue = jsUndefined()
  if (self.kind !== 'null' && self.kind !== 'undefined') constructor = jsGet(self, 'constructor')
  let valid = false
  if (constructor.kind !== 'null' && constructor.kind !== 'undefined') valid = jsTruthy(jsGetProperty(constructor, node ? jsEventPrivateKey('node_target_brand') : key('brand')))
  if (!valid) jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_THIS', 'Value of "this" must be of type ' + (node ? 'NodeEventTarget' : 'EventTarget')))
}
function requireArgs(args: JsValue[], count: number): void {
  if (args.length < count) jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_MISSING_ARGS', count === 2 ? 'The "type" and "listener" arguments must be specified' : 'The "event" argument must be specified'))
}
function state(self: JsValue): JsNodeTarget {
  // Native SafeMap and linked-list reflection remain separate. An overwritten
  // map slot must never silently fall back to our old private listener table.
  if (self.kind === 'object' && weakMapHasIntrinsic(targets, self.value)) {
    for (let i=0;i<self.value.props.length;i++) {
      const p=self.value.props[i]
      if (jsSameValue(p.key,key('events')) && p.unimplemented === 'EventTarget native listener Map')
        return weakMapGetIntrinsic(targets,self.value,emptyTarget)
    }
  }
  field(self,'events')
  jsFault('t2p: EventTarget replaced native listener storage needs its Map protocol')
  return emptyTarget
}
function invoke(self: JsValue, name: string, args: JsValue[]): JsValue {
  const method=jsGet(self,name)
  if (!jsIsCallable(method)) return jsThrowTypeError('this.'+name+' is not a function')
  return jsCall(method,self,args)
}
function invokeSlot(self: JsValue, role: string, args: JsValue[]): JsValue {
  const method=field(self,role)
  if (!jsIsCallable(method)) return jsFault('t2p: EventTarget native Symbol method diagnostics need their receiver profile')
  return jsCall(method,self,args)
}
function validListener(listener: JsValue): boolean {
  if (jsIsCallable(listener)) return true
  if (listener.kind !== 'undefined' && listener.kind !== 'null' && jsIsCallable(jsGet(listener,'handleEvent'))) return true
  if (listener.kind === 'undefined' || listener.kind === 'null') return false
  if (listener.kind === 'object') return true
  invalid('listener','an instance of EventListener',listener)
  return false
}
function normalizeOptions(value: JsValue): JsValue {
  if (value.kind === 'null') return emptyOptions
  const out=jsObjectValue(newObject(jsObjectValue(objectPrototype),{kind:'ordinary'}))
  if (out.kind !== 'object') return jsFault('t2p: missing event option storage')
  if (value.kind === 'boolean') { defineData(out.value,'capture',value,true,true,true);return out }
  if (value.kind !== 'object') return invalid('options','of type object',value)
  defineData(out.value,'once',jsBoolean(jsTruthy(jsGet(value,'once'))),true,true,true)
  defineData(out.value,'capture',jsBoolean(jsTruthy(jsGet(value,'capture'))),true,true,true)
  defineData(out.value,'passive',jsBoolean(jsTruthy(jsGet(value,'passive'))),true,true,true)
  defineData(out.value,'signal',jsGet(value,'signal'),true,true,true)
  defineData(out.value,'weak',field(value,'weak'),true,true,true)
  const resist=field(value,'resist')
  defineData(out.value,'resistStopPropagation',resist.kind==='null'||resist.kind==='undefined'?jsBoolean(false):resist,true,true,true)
  defineData(out.value,'isNodeStyleListener',jsBoolean(jsTruthy(field(value,'node_style'))),true,true,true)
  return out
}
function add(self: JsValue,args: JsValue[]): JsValue {
  brand(self,false);requireArgs(args,2)
  const rawType=jsArg(args,0);const listener=jsArg(args,1);const rawOptions=jsArg(args,2)
  let once=false;let capture=false;let passive=false;let nodeStyle=false;let resist=false
  let weak: JsValue=jsBoolean(false)
  if (rawOptions.kind !== 'undefined') {
    const options=normalizeOptions(rawOptions)
    once=jsTruthy(jsGet(options,'once'));capture=jsTruthy(jsGet(options,'capture'));passive=jsTruthy(jsGet(options,'passive'))
    nodeStyle=jsTruthy(jsGet(options,'isNodeStyleListener'));weak=jsGet(options,'weak');resist=jsTruthy(jsGet(options,'resistStopPropagation'))
    const signal=jsGet(options,'signal')
    if (signal.kind !== 'undefined' && (signal.kind !== 'object' || jsIsCallable(signal) || !jsIn(signal,jsString('aborted')))) return invalid('options.signal','an instance of AbortSignal',signal)
    if (jsTruthy(signal)) {
      if (jsTruthy(jsGet(signal,'aborted'))) return jsUndefined()
      // The actual source object owns this call. Native AbortSignal's weak
      // retention is not replaced by a strong closure in our listener table.
      const abortOptions=jsObjectValue(newObject(jsNull(),{kind:'ordinary'}))
      if (abortOptions.kind !== 'object') return jsFault('t2p: missing abort option storage')
      defineData(abortOptions.value,'once',jsBoolean(true),true,true,true)
      defineDataKey(abortOptions.value,key('weak'),self,true,true,true)
      defineDataKey(abortOptions.value,key('resist'),jsBoolean(true),true,true,true)
      const callback=jsEventAbortCallback(self,rawType,listener,options)
      const method=jsGet(signal,'addEventListener')
      if (!jsIsCallable(method)) return jsThrowTypeError('signal.addEventListener is not a function')
      jsCall(method,signal,[jsString('abort'),callback,abortOptions])
    }
  }
  if (!validListener(listener)) return jsFault('t2p: EventTarget null listeners need the Node warning owner')
  const type=jsToString(rawType)
  if (jsTruthy(weak)) return jsFault('t2p: EventTarget weak listeners need native weak retention and retirement')
  jsNodeAddWithWeak(state(self),type,listener,once,capture,passive,nodeStyle,resist,weak)
  return jsUndefined()
}
// The callback keeps native reflection while its source-owned signal controls
// registration. Genuine AbortSignal retention remains a separate owner.
function jsEventAbortCallback(self:JsValue,type:JsValue,listener:JsValue,options:JsValue):JsValue {
  return jsEventNativeMethod('EventTarget.abortCallback',(receiver:JsValue,args:JsValue[]):JsValue=>invoke(self,'removeEventListener',[type,listener,options]))
}
function remove(self:JsValue,args:JsValue[]):JsValue {
  brand(self,false);requireArgs(args,2)
  const listener=jsArg(args,1)
  if (!validListener(listener)) return jsUndefined()
  const type=jsToString(jsArg(args,0));const options=jsArg(args,2)
  const value=options.kind==='undefined'||options.kind==='null'?jsUndefined():jsGet(options,'capture')
  const capture=value.kind==='boolean'&&value.value
  jsNodeRemove(state(self),type,listener,capture)
  return jsUndefined()
}
function dispatch(self:JsValue,args:JsValue[]):JsValue {
  brand(self,false);requireArgs(args,1)
  const event=jsArg(args,0)
  if (!jsInstanceOf(event,jsEventClass())) return invalid('event','an instance of Event',event)
  if (jsTruthy(jsGetProperty(event,jsEventPrivateKey('dispatching')))) {
    const type=jsGet(event,'type')
    if (type.kind==='object') return jsFault('t2p: recursive Event diagnostics need native object formatting')
    return jsThrow(jsNodeError(jsErrorClass(),'ERR_EVENT_RECURSION','The event "'+jsToString(jsCall(jsStringGlobal(),jsUndefined(),[type]))+'" is already being dispatched'))
  }
  // Member Reference evaluation precedes argument getters, and the selected
  // method remains the callee even if event.type replaces its property.
  const method=field(self,'hybrid')
  const type=jsGet(event,'type')
  if (!jsIsCallable(method)) return jsThrowTypeError('this[kHybridDispatch] is not a function')
  jsCall(method,self,[event,type,event])
  const prevented=jsGet(event,'defaultPrevented')
  return jsBoolean(!(prevented.kind==='boolean'&&prevented.value))
}
function initialize(self:JsValue):JsValue {
  if (self.kind !== 'object') return jsFault('t2p: EventTarget construction needs its allocated receiver')
  const target=jsNodeTarget(self)
  weakMapSetIntrinsic(targets,self.value,target)
  const props=eventNativeProperties('EventTarget.instance')
  for (let i=0;i<props.length;i++) {
    const p=props[i];const k=jsEventNativeKey(p.symbol)
    if (!p.known) {
      let proto=jsObjectPrototype(self.value)
      while(proto.kind==='object') {
        for(let j=0;j<proto.value.props.length;j++)if(jsSameValue(proto.value.props[j].key,k))return jsFault('t2p: EventTarget native Map initialization needs its inherited slot protocol')
        proto=jsObjectPrototype(proto.value)
      }
    }
    jsNodeEventWriteSlot(self,k,p.value)
    if (!p.known) for(let j=0;j<self.value.props.length;j++)if(jsSameValue(self.value.props[j].key,k))self.value.props[j].unimplemented=jsSameValue(k,key('events'))?'EventTarget native listener Map':'EventTarget native handler Map'
  }
  target.added=(size:number,type:string,listener:JsValue,once:boolean,capture:boolean,passive:boolean,weak:JsValue):void=>{invokeSlot(self,'new',[jsNumber(size),jsString(type),listener,jsBoolean(once),jsBoolean(capture),jsBoolean(passive),weak]);state(self)}
  target.removed=(size:number,type:string,listener:JsValue,capture:boolean):void=>{invokeSlot(self,'remove',[jsNumber(size),jsString(type),listener,jsBoolean(capture)])}
  target.makeEvent=(value:JsValue,type:string)=>jsEventDispatchState(invokeSlot(self,'create',[value,jsString(type)]))
  return self
}
function slotMethod(role:string,body:JsCall):void {
  const props=eventNativeProperties('EventTarget.prototype');const index=eventNativeSlot('target_'+role)
  for(let i=0;i<props.length;i++)if(props[i].symbol===index)defineDataKey(targetPrototype,key(role),jsEventNativeMethod(props[i].method,body),props[i].enumerable,props[i].writable,props[i].configurable)
}
function nodeMethod(name:string,body:JsCall):void { defineData(nodePrototype,name,jsEventNativeMethod('NodeEventTarget.prototype.'+name,body),true,true,true) }
function nodeAdd(self:JsValue,args:JsValue[],once:boolean):JsValue {
  brand(self,true)
  const options=jsObjectValue(newObject(jsObjectValue(objectPrototype),{kind:'ordinary'}))
  if(options.kind!=='object')return jsFault('t2p: missing Node listener options')
  if(once)defineData(options.value,'once',jsBoolean(true),true,true,true)
  defineDataKey(options.value,key('node_style'),jsBoolean(true),true,true,true)
  invoke(self,'addEventListener',[jsArg(args,0),jsArg(args,1),options]);return self
}
function nodeString(value:JsValue):string { return jsToString(jsCall(jsStringGlobal(),jsUndefined(),[value])) }
function install():void {
  if(installed)return
  installed=true
  targetConstructor=jsEventNativeConstructor('EventTarget',targetPrototype,jsUndefined(),(self:JsValue,args:JsValue[]):JsValue=>initialize(self))
  nodeConstructor=jsEventNativeConstructor('NodeEventTarget',nodePrototype,targetConstructor,(self:JsValue,args:JsValue[]):JsValue=>{initialize(self);return initialize(self)})
  defineData(targetPrototype,'addEventListener',jsEventNativeMethod('EventTarget.prototype.addEventListener',add),true,true,true)
  defineData(targetPrototype,'removeEventListener',jsEventNativeMethod('EventTarget.prototype.removeEventListener',remove),true,true,true)
  defineData(targetPrototype,'dispatchEvent',jsEventNativeMethod('EventTarget.prototype.dispatchEvent',dispatch),true,true,true)
  slotMethod('new',(self:JsValue,args:JsValue[]):JsValue=>{
    if(jsToNumber(field(self,'max'))>0 && jsToNumber(jsArg(args,0))>jsToNumber(field(self,'max')) && !jsTruthy(field(self,'warned'))){put(self,'warned',jsBoolean(true));state(self).warning(jsToString(jsArg(args,1)),jsToNumber(jsArg(args,0)))}
    return jsUndefined()
  })
  slotMethod('remove',(self:JsValue,args:JsValue[]):JsValue=>jsUndefined())
  slotMethod('create',(self:JsValue,args:JsValue[]):JsValue=>{
    const options=jsObjectValue(newObject(jsObjectValue(objectPrototype),{kind:'ordinary'}))
    if(options.kind!=='object')return jsFault('t2p: missing event detail storage')
    defineData(options.value,'detail',jsArg(args,0),true,true,true)
    return jsConstruct(jsCustomEventClass(),[jsArg(args,1),options])
  })
  slotMethod('hybrid',(self:JsValue,args:JsValue[]):JsValue=>{
    const event=jsArg(args,2);const provided=event.kind!=='undefined'
    const target=state(self)
    const empty=jsNodeHybridDispatch(target,jsArg(args,1),jsArg(args,0),provided?jsEventDispatchState(event):jsNodeEmptyEvent(),provided)
    return empty ? jsBoolean(true) : jsUndefined()
  })
  nodeMethod('on',(self:JsValue,args:JsValue[]):JsValue=>nodeAdd(self,args,false))
  nodeMethod('addListener',(self:JsValue,args:JsValue[]):JsValue=>nodeAdd(self,args,false))
  nodeMethod('once',(self:JsValue,args:JsValue[]):JsValue=>nodeAdd(self,args,true))
  nodeMethod('off',(self:JsValue,args:JsValue[]):JsValue=>{brand(self,true);invoke(self,'removeEventListener',[jsArg(args,0),jsArg(args,1),jsArg(args,2)]);return self})
  nodeMethod('removeListener',(self:JsValue,args:JsValue[]):JsValue=>{brand(self,true);invoke(self,'removeEventListener',[jsArg(args,0),jsArg(args,1),jsArg(args,2)]);return self})
  nodeMethod('eventNames',(self:JsValue,args:JsValue[]):JsValue=>{brand(self,true);const names=jsNodeEventNames(state(self));const out:JsValue[]=[];for(let i=0;i<names.length;i++)out.push(jsString(names[i]));return jsArrayNew(out)})
  nodeMethod('listenerCount',(self:JsValue,args:JsValue[]):JsValue=>{brand(self,true);const type=nodeString(jsArg(args,0));return jsNumber(jsNodeListenerCount(state(self),type))})
  nodeMethod('removeAllListeners',(self:JsValue,args:JsValue[]):JsValue=>{brand(self,true);const raw=jsArg(args,0);const all=raw.kind==='undefined';const type=all?'':nodeString(raw);jsNodeRemoveAll(state(self),type,all);return self})
  nodeMethod('emit',(self:JsValue,args:JsValue[]):JsValue=>{brand(self,true);const type=jsArg(args,0);if(type.kind!=='string')return invalid('type','of type string',type);const result=jsToNumber(invoke(self,'listenerCount',[type]))>0;invokeSlot(self,'hybrid',[jsArg(args,1),type]);return jsBoolean(result)})
  nodeMethod('getMaxListeners',(self:JsValue,args:JsValue[]):JsValue=>{brand(self,true);return field(self,'max')})
  nodeMethod('setMaxListeners',(self:JsValue,args:JsValue[]):JsValue=>{brand(self,true);let n=jsArg(args,0);if(n.kind==='undefined')n=jsNumber(10);if(n.kind!=='number')return invalid('setMaxListeners','of type number',n);if(n.value<0||n.value!==n.value)return jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE','The value of "setMaxListeners" is out of range. It must be >= 0 && <= Infinity. Received '+jsToString(n)));put(self,'max',n);put(self,'warned',jsBoolean(false));return jsUndefined()})
  jsEventInstallInventory(targetPrototype,'EventTarget.prototype');jsEventInstallInventory(nodePrototype,'NodeEventTarget.prototype')
  jsInstallEntryCheck((finishing:boolean):void=>{if(jsNodeTicksPending())jsFault('t2p: EventTarget pending nextTick work needs the Node session owner')})
}
export function jsEventTargetClass():JsValue { install();return targetConstructor }
export function jsNodeEventTargetClass():JsValue { install();return nodeConstructor }
/** Resource owners reuse public methods while installing their own port hooks. */
export function jsEventTargetState(value:JsValue):JsNodeTarget { return state(value) }
export function jsEventTargetInitialize(value:JsValue):JsValue { install();return initialize(value) }
export function jsEventTargetRegistryState(value:JsValue):JsNodeTarget {
  if(value.kind==='object'&&weakMapHasIntrinsic(targets,value.value))return weakMapGetIntrinsic(targets,value.value,emptyTarget)
  jsFault('t2p: EventTarget private state needs a registered source identity');return emptyTarget
}
