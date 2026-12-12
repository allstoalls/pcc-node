'use t2 static'
// Node Event values share the dispatch state and real String/Symbol property
// operations. Native clock/inspect and nonempty foreign port lists stay explicit.
import { jsReplaceProperties, type JsValue, type JsObject, type JsCall, type Property, jsUndefined,
  jsNull, jsString, jsNumber, jsBoolean, jsArg, jsGet, jsGetProperty, jsSet,
  jsCall, jsCallMethod, jsConstruct, jsIsCallable, jsIsArray, jsInstanceOf,
  jsTruthy, jsToString, jsSameValue, jsSymbolGlobal, jsWellKnownSymbol,
  jsArrayNew, jsArrayFreeze,
  jsObjectValue, newObject, objectPrototype, defineData, defineDataKey,
  defineAccessorKey, jsSourceCallable, jsSourceHostFunction, jsThrow,
  jsThrowTypeError, jsTypeErrorClass, jsFault } from './core.ts'
import { jsNodeError, jsNodeReceived } from './node_errors.ts'
import { type JsNodeEvent, type JsNodeEventSlots, jsNodeEventFor, jsNodeEventBind, jsNodeHasEvent, jsNodeEventState,
  jsNodeEventAssignType, jsNodeEventSetTarget, jsNodeEventSetActive,
  jsNodeEventSetPassive, jsNodeEventActive, jsNodeEventTarget,
  jsNodeEventCurrent, jsNodeEventPhase, jsNodeEventPrevent, jsNodeEventStop,
  jsNodeEventMarkImmediate, jsNodeEventDefault, jsNodeEventWriteSlot } from './node_events.ts'
import { eventNativeSymbols, eventNativeSlot, eventNativeProperties,
  eventNativeFunctionName, eventNativeFunctionLength, eventNativeFunctionText, eventNativeFunctionConstructible } from './event_metadata.ts'

interface EventView {
  kind: string
  event: JsNodeEvent
  data: JsValue
  origin: string
  lastEventId: string
  source: JsValue
  ports: JsValue
  trusted: boolean
}
declare function weakMapNewIntrinsic<K extends object, V>(): WeakMap<K, V>
declare function weakMapSetIntrinsic<K extends object, V>(table: WeakMap<K, V>, key: K, value: V): void
declare function weakMapHasIntrinsic<K extends object, V>(table: WeakMap<K, V>, key: K): boolean
declare function weakMapGetIntrinsic<K extends object, V>(table: WeakMap<K, V>, key: K, fallback: V): V
const views = weakMapNewIntrinsic<JsObject, EventView>()
const symbolValues: JsValue[] = []
const symbolDescriptions = eventNativeSymbols()
for (let i = 0; i < symbolDescriptions.length; i++) {
  const description = symbolDescriptions[i]
  let value: JsValue = jsUndefined()
  if (description.kind === 'well-known') value = jsWellKnownSymbol(description.text)
  else if (description.kind === 'registry') value = jsCallMethod(jsSymbolGlobal(), 'for', [jsString(description.text)])
  else value = jsCall(jsSymbolGlobal(), jsUndefined(), description.hasDescription ? [jsString(description.text)] : [])
  symbolValues.push(value)
}
export function jsEventPrivateKey(role: string): JsValue { return symbolValues[eventNativeSlot(role)] }
export function jsEventNativeKey(index: number): JsValue { return symbolValues[index] }
const slots: JsNodeEventSlots = { kind: 'properties', type: jsEventPrivateKey('type'),
  target: jsEventPrivateKey('target'), dispatching: jsEventPrivateKey('dispatching'),
  passive: jsEventPrivateKey('passive'), immediate: jsEventPrivateKey('immediate') }

const eventPrototype = newObject(jsObjectValue(objectPrototype), { kind: 'ordinary' })
const customPrototype = newObject(jsObjectValue(eventPrototype), { kind: 'ordinary' })
const messagePrototype = newObject(jsObjectValue(eventPrototype), { kind: 'ordinary' })
let eventConstructor: JsValue = jsUndefined()
let customConstructor: JsValue = jsUndefined()
let messageConstructor: JsValue = jsUndefined()
let installed = false

function noView(): EventView {
  return { kind: '', event: jsNodeEventFor(jsObjectValue(newObject(jsNull(), {kind:'ordinary'})), '', jsUndefined(), false),
    data: jsUndefined(), origin: '', lastEventId: '', source: jsNull(), ports: jsArrayNew([]), trusted: false }
}
const emptyView = noView()
function view(value: JsValue, field: string): EventView {
  if (value.kind === 'object' && weakMapHasIntrinsic(views, value.value)) return weakMapGetIntrinsic(views, value.value, emptyView)
  jsThrowTypeError(`Cannot read private member #${field} from an object whose class did not declare it`)
  return noView()
}
function viewWrite(value: JsValue, field: string): EventView {
  if (value.kind === 'object' && weakMapHasIntrinsic(views, value.value)) return weakMapGetIntrinsic(views, value.value, emptyView)
  jsThrowTypeError(`Cannot write private member #${field} to an object whose class did not declare it`)
  return emptyView
}
function invalidThis(name: string): JsValue { return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_THIS', `Value of "this" must be of type ${name}`)) }
function isEvent(value: JsValue): boolean {
  if (value.kind === 'null' || value.kind === 'undefined') return false
  return jsGetProperty(value, jsEventPrivateKey('type')).kind === 'string'
}
function eventBrand(value: JsValue): void { if (!isEvent(value)) invalidThis('Event') }
function messageView(value: JsValue): EventView {
  if (!jsInstanceOf(value, jsMessageEventClass())) { jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_THIS', 'Illegal invocation')); return noView() }
  const state = view(value, 'eventInit')
  if (state.kind !== 'MessageEvent') jsThrowTypeError('Cannot read private member #eventInit from an object whose class did not declare it')
  return state
}
function missingType(): JsValue { return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_MISSING_ARGS', 'The "type" argument must be specified')) }

/** Preserve actual attributes/order and native reflection strings, without
 * assigning an implementation to an unknown native inspect slot. */
function installInventory(object: JsObject, label: string): void {
  const definitions = eventNativeProperties(label)
  const original = object.props
  const ordered: Property[] = []
  for (let i = 0; i < definitions.length; i++) {
    const d = definitions[i]
    const key = d.symbol < 0 ? jsString(d.key) : symbolValues[d.symbol]
    let at = -1
    for (let j = 0; j < original.length; j++) if (jsSameValue(original[j].key, key)) at = j
    let property: Property = { key, value: d.value, getter: jsUndefined(), setter: jsUndefined(),
      accessor: d.accessor, writable: d.writable, enumerable: d.enumerable, configurable: d.configurable,
      unimplemented: d.known ? '' : label + '.' + (d.symbol < 0 ? d.key : '[' + symbolDescriptions[d.symbol].text + ']') }
    if (at >= 0) {
      property = original[at]
      if (property.accessor !== d.accessor) { jsFault('t2p: Event native descriptor kind changed'); return }
      property.writable = d.writable; property.enumerable = d.enumerable; property.configurable = d.configurable
    }
    ordered.push(property)
  }
  jsReplaceProperties(object, ordered)
}
export function jsEventInstallInventory(object: JsObject, label: string): void { installInventory(object, label) }
function method(label: string, body: JsCall): JsValue {
  return jsSourceCallable(eventNativeFunctionName(label), eventNativeFunctionLength(label), eventNativeFunctionText(label), false, true,
    (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => body(self, args))
}
export function jsEventNativeMethod(label: string, body: JsCall): JsValue { return method(label, body) }
export function jsEventNativeCallable(label: string, body: JsCall): JsValue {
  return jsSourceCallable(eventNativeFunctionName(label),eventNativeFunctionLength(label),eventNativeFunctionText(label),eventNativeFunctionConstructible(label),true,
    (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>body(self,args))
}
function accessor(object: JsObject, label: string, name: string, get: JsCall, set: JsValue): void {
  defineAccessorKey(object, jsString(name), method(label + '.' + name + ':get', get), set, true)
}
function initialize(self: JsValue, type: string, bubbles: boolean, cancelable: boolean, composed: boolean, kind: string): EventView {
  if (self.kind !== 'object') { jsFault('t2p: Event construction needs its allocated receiver'); return noView() }
  const event = jsNodeEventFor(self, type, jsUndefined(), cancelable)
  event.bubbles = bubbles; event.composed = composed
  const state: EventView = { kind, event, data: jsNull(), origin: '', lastEventId: '', source: jsNull(), ports: jsArrayNew([]), trusted: false }
  weakMapSetIntrinsic(views, self.value, state)
  jsNodeEventBind(event, slots)
  jsNodeEventAssignType(event, type)
  jsNodeEventSetTarget(event, jsNull())
  jsNodeEventSetActive(event, false)
  jsNodeEventSetPassive(event, false)
  return state
}
function eventConstruct(self: JsValue, args: JsValue[], custom: boolean): JsValue {
  if (args.length === 0) return missingType()
  const options = jsArg(args, 1)
  if (options.kind !== 'undefined' && options.kind !== 'null' && (options.kind !== 'object' || jsIsArray(options) || jsIsCallable(options)))
    return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE', 'The "options" argument must be of type object. Received ' + jsNodeReceived(options)))
  const present = options.kind !== 'undefined' && options.kind !== 'null'
  const bubbles = present && jsTruthy(jsGet(options, 'bubbles'))
  const cancelable = present && jsTruthy(jsGet(options, 'cancelable'))
  const composed = present && jsTruthy(jsGet(options, 'composed'))
  const type = jsToString(jsArg(args, 0))
  initialize(self, type, bubbles, cancelable, composed, custom ? 'CustomEvent' : 'Event')
  if (custom) {
    let detail = present ? jsGet(options, 'detail') : jsUndefined()
    if (detail.kind === 'undefined' || detail.kind === 'null') detail = jsNull()
    jsNodeEventWriteSlot(self, jsEventPrivateKey('detail'), detail)
  }
  return self
}
export function jsEventInitializeBase(self:JsValue,args:JsValue[]):JsValue { return eventConstruct(self,args,false) }
function domString(value: JsValue, field: string): string {
  if (value.kind === 'symbol') { jsThrowTypeError('MessageEvent constructor: ' + field + ' is a symbol, which cannot be converted to a DOMString.'); return '' }
  return jsToString(value)
}
function messageConstruct(self: JsValue, args: JsValue[]): JsValue {
  if (args.length === 0) return jsThrowTypeError('MessageEvent constructor: 1 argument required, but 0 found.')
  const type = domString(jsArg(args, 0), 'type')
  const input = jsArg(args, 1)
  if (input.kind !== 'null' && input.kind !== 'undefined' && input.kind !== 'object')
    return jsThrowTypeError('MessageEvent constructor: Expected ' + jsToString(input) + ' to be one of: Null, Undefined, Object.')
  const present = input.kind === 'object'
  const bubbles = present && jsTruthy(jsGet(input, 'bubbles'))
  const cancelable = present && jsTruthy(jsGet(input, 'cancelable'))
  const composed = present && jsTruthy(jsGet(input, 'composed'))
  let data = present ? jsGet(input, 'data') : jsUndefined()
  if (data.kind === 'undefined') data = jsNull()
  const originValue = present ? jsGet(input, 'origin') : jsUndefined()
  const origin = originValue.kind === 'undefined' ? '' : jsToString(originValue)
  const idValue = present ? jsGet(input, 'lastEventId') : jsUndefined()
  const lastEventId = idValue.kind === 'undefined' ? '' : domString(idValue, 'eventInitDict.lastEventId')
  const source = present ? jsGet(input, 'source') : jsUndefined()
  if (source.kind !== 'undefined' && source.kind !== 'null') return jsFault('t2p: MessageEvent source conversion needs original MessagePort bindings')
  const ports = present ? jsGet(input, 'ports') : jsUndefined()
  if (ports.kind !== 'undefined') {
    if (ports.kind !== 'object') {
      let text = ''
      if (ports.kind === 'string') text = '"' + ports.value + '"'
      else if (ports.kind === 'symbol') text = 'Symbol(' + (ports.value.hasDescription ? ports.value.description : 'undefined') + ')'
      else text = jsToString(ports)
      return jsThrowTypeError('MessageEvent constructor: eventInitDict.ports (' + text + ') is not iterable.')
    }
    // This selected WebIDL converter invokes @@iterator once, reads next for
    // validation and again for the call, then gets both done and value.
    const iteratorMethod = jsGetProperty(ports, jsWellKnownSymbol('iterator'))
    let iterator: JsValue = jsUndefined()
    if (iteratorMethod.kind !== 'undefined' && iteratorMethod.kind !== 'null') {
      if (!jsIsCallable(iteratorMethod)) return jsThrowTypeError('V?.[Symbol.iterator] is not a function')
      iterator = jsCall(iteratorMethod, ports, [])
    }
    if (iterator.kind === 'undefined' || !jsIsCallable(jsGet(iterator, 'next'))) return jsThrowTypeError('MessageEvent constructor: eventInitDict.ports is not iterable.')
    const next = jsGet(iterator, 'next')
    if (!jsIsCallable(next)) return jsThrowTypeError('method.next is not a function')
    const step = jsCall(next, iterator, [])
    if (step.kind !== 'object') return jsFault('t2p: MessageEvent iterator results need the original destructuring diagnostic')
    const done = jsGet(step, 'done')
    jsGet(step, 'value')
    if (!jsTruthy(done)) return jsFault('t2p: MessageEvent port conversion needs original MessagePort bindings')
  }
  const state = initialize(self, type, bubbles, cancelable, composed, 'MessageEvent')
  if (self.kind === 'object') self.value.uncloneable = true
  state.data = data; state.event.data = data; state.origin = origin; state.lastEventId = lastEventId
  return self
}
function constructor(label: string, proto: JsObject, parent: JsValue, construct: JsCall): JsValue {
  const callName = label === 'MessageEvent' ? '_MessageEvent' : label
  const value = jsSourceHostFunction(label, eventNativeFunctionLength(label),
    (self: JsValue, args: JsValue[]): JsValue => jsThrowTypeError('Class constructor ' + callName + " cannot be invoked without 'new'"), construct, eventNativeFunctionText(label))
  if (value.kind === 'object') {
    if (parent.kind === 'object') value.value.proto = parent
    defineData(value.value, 'prototype', jsObjectValue(proto), false, false, false)
    defineData(proto, 'constructor', value, false, true, true)
    installInventory(value.value, label)
  }
  return value
}
export function jsEventNativeConstructor(label: string, proto: JsObject, parent: JsValue, construct: JsCall): JsValue { return constructor(label, proto, parent, construct) }
/** Native dispatch checks instanceof independently of Event's private fields.
 * A prototype-created or explicitly branded object gains only symbol state. */
export function jsEventDispatchState(value: JsValue): JsNodeEvent {
  if (jsNodeHasEvent(value)) return jsNodeEventState(value)
  const event = jsNodeEventFor(value, '', jsUndefined(), false)
  jsNodeEventBind(event, slots)
  return event
}
function install(): void {
  if (installed) return
  installed = true
  eventConstructor = constructor('Event', eventPrototype, jsUndefined(), (self: JsValue, args: JsValue[]): JsValue => eventConstruct(self, args, false))
  customConstructor = constructor('CustomEvent', customPrototype, eventConstructor, (self: JsValue, args: JsValue[]): JsValue => eventConstruct(self, args, true))
  messageConstructor = constructor('MessageEvent', messagePrototype, eventConstructor, messageConstruct)
  const label = 'Event.prototype'
  accessor(eventPrototype, label, 'type', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); return jsGetProperty(self, jsEventPrivateKey('type')) }, jsUndefined())
  accessor(eventPrototype, label, 'target', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); return jsGetProperty(self, jsEventPrivateKey('target')) }, jsUndefined())
  accessor(eventPrototype, label, 'srcElement', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); return jsGetProperty(self, jsEventPrivateKey('target')) }, jsUndefined())
  accessor(eventPrototype, label, 'currentTarget', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); return jsTruthy(jsGetProperty(self, jsEventPrivateKey('dispatching'))) ? jsGetProperty(self, jsEventPrivateKey('target')) : jsNull() }, jsUndefined())
  accessor(eventPrototype, label, 'eventPhase', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); return jsNumber(jsTruthy(jsGetProperty(self, jsEventPrivateKey('dispatching'))) ? 2 : 0) }, jsUndefined())
  accessor(eventPrototype, label, 'cancelable', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); return jsBoolean(view(self,'cancelable').event.cancelable) }, jsUndefined())
  accessor(eventPrototype, label, 'bubbles', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); return jsBoolean(view(self,'bubbles').event.bubbles) }, jsUndefined())
  accessor(eventPrototype, label, 'composed', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); return jsBoolean(view(self,'composed').event.composed) }, jsUndefined())
  accessor(eventPrototype, label, 'defaultPrevented', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); return jsBoolean(jsNodeEventDefault(view(self,'cancelable').event)) }, jsUndefined())
  accessor(eventPrototype, label, 'isTrusted', (self: JsValue, args: JsValue[]): JsValue => jsBoolean(self.kind === 'object' && weakMapHasIntrinsic(views,self.value) && view(self,'').trusted), jsUndefined())
  accessor(eventPrototype, label, 'timeStamp', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); view(self,'timestamp'); return jsFault('t2p: Event timestamps need the source monotonic clock') }, jsUndefined())
  accessor(eventPrototype, label, 'returnValue', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); return jsBoolean(!jsNodeEventDefault(view(self,'cancelable').event)) }, method(label+'.returnValue:set', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); if (!jsTruthy(jsArg(args,0))) jsNodeEventPrevent(view(self,'cancelable').event); return jsUndefined() }))
  accessor(eventPrototype, label, 'cancelBubble', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); return jsBoolean(view(self,'propagationStopped').event.propagation) }, method(label+'.cancelBubble:set', (self: JsValue, args: JsValue[]): JsValue => { eventBrand(self); if (jsTruthy(jsArg(args,0))) jsNodeEventStop(viewWrite(self,'propagationStopped').event); return jsUndefined() }))
  defineData(eventPrototype,'preventDefault',method(label+'.preventDefault',(self: JsValue,args:JsValue[]):JsValue=>{eventBrand(self);jsNodeEventPrevent(view(self,'cancelable').event);return jsUndefined()}),true,true,true)
  defineData(eventPrototype,'stopPropagation',method(label+'.stopPropagation',(self: JsValue,args:JsValue[]):JsValue=>{eventBrand(self);jsNodeEventStop(viewWrite(self,'propagationStopped').event);return jsUndefined()}),true,true,true)
  defineData(eventPrototype,'stopImmediatePropagation',method(label+'.stopImmediatePropagation',(self:JsValue,args:JsValue[]):JsValue=>{eventBrand(self);const stop=jsGet(self,'stopPropagation');if(!jsIsCallable(stop))return jsThrowTypeError('this.stopPropagation is not a function');jsCall(stop,self,[]);jsNodeEventWriteSlot(self,jsEventPrivateKey('immediate'),jsBoolean(true));return jsUndefined()}),true,true,true)
  defineData(eventPrototype,'composedPath',method(label+'.composedPath',(self:JsValue,args:JsValue[]):JsValue=>{eventBrand(self);return jsArrayNew(jsTruthy(jsGetProperty(self,jsEventPrivateKey('dispatching')))?[jsGetProperty(self,jsEventPrivateKey('target'))]:[])}),true,true,true)
  defineData(eventPrototype,'initEvent',method(label+'.initEvent',(self:JsValue,args:JsValue[]):JsValue=>{if(args.length===0)return missingType();if(jsTruthy(jsGetProperty(self,jsEventPrivateKey('dispatching'))))return jsUndefined();const type=jsToString(jsArg(args,0));jsNodeEventWriteSlot(self,jsEventPrivateKey('type'),jsString(type));const event=viewWrite(self,'bubbles').event;event.type=type;event.bubbles=jsTruthy(jsArg(args,1));event.cancelable=jsTruthy(jsArg(args,2));return jsUndefined()}),true,true,true)
  accessor(customPrototype,'CustomEvent.prototype','detail',(self:JsValue,args:JsValue[]):JsValue=>{if(!isEvent(self)||jsGetProperty(self,jsEventPrivateKey('detail')).kind==='undefined')return invalidThis('CustomEvent');return jsGetProperty(self,jsEventPrivateKey('detail'))},jsUndefined())
  accessor(messagePrototype,'MessageEvent.prototype','data',(self:JsValue,args:JsValue[]):JsValue=>messageView(self).data,jsUndefined())
  accessor(messagePrototype,'MessageEvent.prototype','origin',(self:JsValue,args:JsValue[]):JsValue=>jsString(messageView(self).origin),jsUndefined())
  accessor(messagePrototype,'MessageEvent.prototype','lastEventId',(self:JsValue,args:JsValue[]):JsValue=>jsString(messageView(self).lastEventId),jsUndefined())
  accessor(messagePrototype,'MessageEvent.prototype','source',(self:JsValue,args:JsValue[]):JsValue=>messageView(self).source,jsUndefined())
  accessor(messagePrototype,'MessageEvent.prototype','ports',(self:JsValue,args:JsValue[]):JsValue=>{const ports=messageView(self).ports;jsArrayFreeze(ports);return ports},jsUndefined())
  defineData(messagePrototype,'initMessageEvent',method('MessageEvent.prototype.initMessageEvent',(self:JsValue,args:JsValue[]):JsValue=>{
    // Native initMessageEvent constructs a new event without reading this one's private state.
    if(!jsInstanceOf(self,jsMessageEventClass()))return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_THIS','Illegal invocation'))
    if(args.length===0)return jsThrowTypeError('MessageEvent.initMessageEvent: 1 argument required, but 0 found.')
    const options=jsObjectValue(newObject(jsObjectValue(objectPrototype),{kind:'ordinary'}))
    const names=['bubbles','cancelable','data','origin','lastEventId','source','ports']
    for(let i=0;i<names.length;i++)if(options.kind==='object')defineData(options.value,names[i],jsArg(args,i+1),true,true,true)
    return jsConstruct(messageConstructor,[jsArg(args,0),options])
  }),true,true,true)
  installInventory(eventPrototype,'Event.prototype');installInventory(customPrototype,'CustomEvent.prototype');installInventory(messagePrototype,'MessageEvent.prototype')
}
export function jsEventClass(): JsValue { install(); return eventConstructor }
export function jsCustomEventClass(): JsValue { install(); return customConstructor }
export function jsMessageEventClass(): JsValue { install(); return messageConstructor }
/** Native port delivery supplies a MessageEvent view over the original raw
 * value; its fast initializer coalesces undefined data to null. */
export function jsPortMessageEvent(value: JsValue, type: string): JsNodeEvent {
  return jsPortMessageEventWithPorts(value,type,jsUndefined())
}
export function jsPortMessageEventWithPorts(value: JsValue, type: string, ports: JsValue): JsNodeEvent {
  install()
  const object=jsObjectValue(newObject(jsObjectValue(messagePrototype),{kind:'ordinary'}))
  const state=initialize(object,type,false,false,false,'MessageEvent')
  if (object.kind === 'object') object.value.uncloneable = true
  state.data=value.kind==='undefined'||value.kind==='null'?jsNull():value;state.event.data=state.data
  if(ports.kind!=='undefined'&&ports.kind!=='null')state.ports=ports
  return state.event
}

/** A Node host creates the event before calling the signal's dispatchEvent. */
export function jsNodeTrustedEvent(type:string):JsValue {
 const value=jsConstruct(jsEventClass(),[jsString(type)])
 view(value,'').trusted=true
 return value
}
