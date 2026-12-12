'use t2 static'
import { jsObjectPrototype } from './core.ts'
// Node EventTarget's listener/dispatch state, independent of public native
// constructors and descriptors. Event identities are opaque until their owner
// installs a separately qualified Event/MessageEvent view.
import { type JsValue, type JsObject, jsUndefined, jsNull, jsHostObject, jsFault,
  jsArg, jsCall, jsGet, jsSet, jsDefine, jsFunctionWithArity, jsIsCallable,
  jsSameValue, jsTruthy, jsThrowTypeError, jsGetProperty, jsSetPropertyMode, jsString, jsBoolean } from './core.ts'
import { jsPromiseCapability, jsPromiseAwait } from './promise.ts'
import { jsNodeNextTick } from './node_ticks.ts'

export type JsNodeEventSlots = { readonly kind: 'private' } | {
  readonly kind: 'properties'; readonly type: JsValue; readonly target: JsValue;
  readonly dispatching: JsValue; readonly passive: JsValue; readonly immediate: JsValue
}
let nativePassiveKey: JsValue = jsUndefined()
export interface JsNodeEvent {
  slots: JsNodeEventSlots
  value: JsValue
  type: string
  data: JsValue
  target: JsValue
  dispatching: boolean
  passive: boolean
  immediate: boolean
  propagation: boolean
  cancelable: boolean
  cancelled: boolean
  bubbles: boolean
  composed: boolean
}
type Link = { readonly kind: 'end' } | { readonly kind: 'node'; readonly value: Listener }
interface Listener {
  previous: Link
  next: Link
  listener: JsValue
  removed: boolean
  once: boolean
  capture: boolean
  passive: boolean
  nodeStyle: boolean
  resist: boolean
}
interface ListenerRoot { type: string; size: number; sentinel: Listener; resist: boolean }
interface EventHandler { type: string; wrapper: JsValue }
export interface JsNodeTarget {
  receiver: JsValue
  roots: ListenerRoot[]
  handlers: EventHandler[]
  maxListeners: number
  warned: boolean
  makeEvent: (value: JsValue, type: string) => JsNodeEvent
  added: (size: number, type: string, listener: JsValue, once: boolean, capture: boolean, passive: boolean, weak: JsValue) => void
  removed: (size: number, type: string, listener: JsValue, capture: boolean) => void
  error: (value: JsValue) => void
  warning: (type: string, size: number) => void
}

declare function weakMapNewIntrinsic<K extends object, V>(): WeakMap<K, V>
declare function weakMapSetIntrinsic<K extends object, V>(table: WeakMap<K, V>, key: K, value: V): void
declare function weakMapHasIntrinsic<K extends object, V>(table: WeakMap<K, V>, key: K): boolean
declare function weakMapGetIntrinsic<K extends object, V>(table: WeakMap<K, V>, key: K, fallback: V): V
const events = weakMapNewIntrinsic<JsObject, JsNodeEvent>()

function emptyEvent(): JsNodeEvent {
  return { slots: { kind: 'private' }, value: jsUndefined(), type: '', data: jsUndefined(), target: jsNull(), dispatching: false,
    passive: false, immediate: false, propagation: false, cancelable: false, cancelled: false, bubbles: false, composed: false }
}
export function jsNodeEmptyEvent(): JsNodeEvent { return emptyEvent() }
export function jsNodeEvent(type: string, data: JsValue, cancelable: boolean): JsNodeEvent {
  return jsNodeEventFor(jsHostObject(jsNull(), 'uninstalled Event view', [], false), type, data, cancelable)
}
export function jsNodeEventFor(value: JsValue, type: string, data: JsValue, cancelable: boolean): JsNodeEvent {
  const event = emptyEvent()
  event.type = type; event.data = data; event.cancelable = cancelable; event.value = value
  if (value.kind === 'object') weakMapSetIntrinsic(events, value.value, event)
  else jsFault('t2p: Event identity must be an object')
  return event
}
export function jsNodeHasEvent(value: JsValue): boolean { return value.kind === 'object' && weakMapHasIntrinsic(events, value.value) }
export function jsNodeEventBind(event: JsNodeEvent, slots: JsNodeEventSlots): void {
  event.slots = slots
  if (slots.kind === 'properties') nativePassiveKey = slots.passive
}
export function jsNodeEventWriteSlot(value: JsValue, key: JsValue, content: JsValue): void {
  // Public symbols may be redefined. Keep unproved readonly diagnostics explicit
  // instead of silently writing only the private backing record.
  let object = value
  while (object.kind === 'object') {
    for (let i = 0; i < object.value.props.length; i++) {
      const p = object.value.props[i]
      if (jsSameValue(p.key, key)) {
        if ((!p.accessor && !p.writable) || (p.accessor && p.setter.kind === 'undefined')) { jsFault('t2p: Event readonly slot writes need native receiver diagnostics'); return }
        jsSetPropertyMode(value, key, content, true); return
      }
    }
    object = jsObjectPrototype(object.value)
  }
  jsSetPropertyMode(value, key, content, true)
}
export function jsNodeEventType(event: JsNodeEvent): JsValue {
  const slots = event.slots
  return slots.kind === 'properties' ? jsGetProperty(event.value, slots.type) : jsString(event.type)
}
export function jsNodeEventAssignType(event: JsNodeEvent, type: string): void {
  event.type = type
  const slots = event.slots
  if (slots.kind === 'properties') jsNodeEventWriteSlot(event.value, slots.type, jsString(type))
}
export function jsNodeEventTarget(event: JsNodeEvent): JsValue {
  const slots = event.slots
  return slots.kind === 'properties' ? jsGetProperty(event.value, slots.target) : event.target
}
export function jsNodeEventSetTarget(event: JsNodeEvent, value: JsValue): void {
  event.target = value
  const slots = event.slots
  if (slots.kind === 'properties') jsNodeEventWriteSlot(event.value, slots.target, value)
}
export function jsNodeEventActive(event: JsNodeEvent): boolean {
  const slots = event.slots
  return slots.kind === 'properties' ? jsTruthy(jsGetProperty(event.value, slots.dispatching)) : event.dispatching
}
export function jsNodeEventSetActive(event: JsNodeEvent, active: boolean): void {
  event.dispatching = active
  const slots = event.slots
  if (slots.kind === 'properties') jsNodeEventWriteSlot(event.value, slots.dispatching, jsBoolean(active))
}
export function jsNodeEventPassive(event: JsNodeEvent): boolean {
  const slots = event.slots
  return slots.kind === 'properties' ? jsTruthy(jsGetProperty(event.value, slots.passive)) : event.passive
}
export function jsNodeEventSetPassive(event: JsNodeEvent, passive: boolean): void {
  event.passive = passive
  const slots = event.slots
  if (slots.kind === 'properties') jsNodeEventWriteSlot(event.value, slots.passive, jsBoolean(passive))
}
function immediate(event: JsNodeEvent): boolean {
  const slots = event.slots
  if (slots.kind === 'private') return event.immediate
  const value = jsGetProperty(event.value, slots.immediate)
  return value.kind === 'boolean' && value.value
}
export function jsNodeEventMarkImmediate(event: JsNodeEvent): void {
  event.immediate = true
  const slots = event.slots
  if (slots.kind === 'properties') jsNodeEventWriteSlot(event.value, slots.immediate, jsBoolean(true))
}
export function jsNodeEventState(value: JsValue): JsNodeEvent {
  if (value.kind === 'object' && weakMapHasIntrinsic(events, value.value)) return weakMapGetIntrinsic(events, value.value, emptyEvent())
  jsFault('t2p: Event state needs a registered identity')
  return emptyEvent()
}
export function jsNodeEventPrevent(event: JsNodeEvent): void { if (event.cancelable && !jsNodeEventPassive(event)) event.cancelled = true }
export function jsNodeEventStop(event: JsNodeEvent): void { event.propagation = true }
export function jsNodeEventStopImmediate(event: JsNodeEvent): void { event.propagation = true; jsNodeEventMarkImmediate(event) }
export function jsNodeEventInit(event: JsNodeEvent, type: string, bubbles: boolean, cancelable: boolean): void {
  if (jsNodeEventActive(event)) return
  jsNodeEventAssignType(event, type); event.bubbles = bubbles; event.cancelable = cancelable
}
export function jsNodeEventCurrent(event: JsNodeEvent): JsValue { return jsNodeEventActive(event) ? jsNodeEventTarget(event) : jsNull() }
export function jsNodeEventPhase(event: JsNodeEvent): number { return jsNodeEventActive(event) ? 2 : 0 }
export function jsNodeEventDefault(event: JsNodeEvent): boolean { return event.cancelable && event.cancelled }

function uninstalledError(value: JsValue): void { jsFault('t2p: Node EventTarget needs its uncaught-error owner') }
function uninstalledWarning(type: string, size: number): void { jsFault('t2p: Node EventTarget needs its warning owner') }
function ignoreAdded(size: number, type: string, listener: JsValue, once: boolean, capture: boolean, passive: boolean, weak: JsValue): void {}
function ignoreRemoved(size: number, type: string, listener: JsValue, capture: boolean): void {}
function defaultEvent(value: JsValue, type: string): JsNodeEvent { return jsNodeEvent(type, value, false) }

export function jsNodeTarget(receiver: JsValue): JsNodeTarget {
  const target: JsNodeTarget = { receiver, roots: [], handlers: [], maxListeners: 10, warned: false,
    makeEvent: defaultEvent, added: ignoreAdded, removed: ignoreRemoved, error: uninstalledError, warning: uninstalledWarning }
  target.added = (size: number, type: string, listener: JsValue, once: boolean, capture: boolean, passive: boolean, weak: JsValue): void => {
    if (target.maxListeners > 0 && size > target.maxListeners && !target.warned) {
      target.warned = true
      jsNodeNextTick((): void => { target.warning(type, size) })
    }
  }
  return target
}
function rootIndex(target: JsNodeTarget, type: string): number {
  for (let i = 0; i < target.roots.length; i++) if (target.roots[i].type === type) return i
  return -1
}
export function jsNodeListenerCount(target: JsNodeTarget, type: string): number {
  const at = rootIndex(target, type)
  return at < 0 ? 0 : target.roots[at].size
}
export function jsNodeEventNames(target: JsNodeTarget): string[] {
  const out: string[] = []
  for (let i = 0; i < target.roots.length; i++) out.push(target.roots[i].type)
  return out
}
function listenerNode(listener: JsValue, once: boolean, capture: boolean, passive: boolean, nodeStyle: boolean, resist: boolean): Listener {
  return { previous: { kind: 'end' }, next: { kind: 'end' }, listener, removed: false, once, capture, passive, nodeStyle, resist }
}

/** Type conversion, listener validation and option getters precede this typed
 * interface. Weak/AbortSignal registration needs its own owner protocol. */
export function jsNodeAdd(target: JsNodeTarget, type: string, listener: JsValue,
  once: boolean, capture: boolean, passive: boolean, nodeStyle: boolean, resist: boolean): void {
  jsNodeAddWithWeak(target,type,listener,once,capture,passive,nodeStyle,resist,jsBoolean(false))
}
export function jsNodeAddWithWeak(target: JsNodeTarget, type: string, listener: JsValue,
  once: boolean, capture: boolean, passive: boolean, nodeStyle: boolean, resist: boolean, weak:JsValue):void {
  if(jsTruthy(weak)){jsFault('t2p: EventTarget weak listeners need native weak retention and retirement');return}
  if (!jsIsCallable(listener) && listener.kind !== 'object') { jsFault('t2p: EventTarget registration needs a validated listener'); return }
  const at = rootIndex(target, type)
  let root: ListenerRoot = { type, size: 0, sentinel: listenerNode(jsUndefined(), false, false, false, false, false), resist }
  if (at >= 0) root = target.roots[at]
  let previous = root.sentinel
  let next = previous.next
  while (next.kind === 'node') {
    const item = next.value
    if (jsSameValue(item.listener, listener) && item.capture === capture) return
    previous = item
    next = item.next
  }
  const item = listenerNode(listener, once, capture, passive, nodeStyle, resist)
  item.previous = { kind: 'node', value: previous }
  previous.next = { kind: 'node', value: item }
  root.size++
  if (resist) root.resist = true
  // The native first-listener hook precedes publishing the new type root.
  target.added(root.size, type, listener, once, capture, passive, weak)
  if (at < 0) {
    const current=rootIndex(target,type)
    if(current<0)target.roots.push(root)
    else target.roots[current]=root
  }
}
function unlink(item: Listener): void {
  const previous = item.previous
  const next = item.next
  if (previous.kind === 'node') previous.value.next = next
  if (next.kind === 'node') next.value.previous = previous
  item.removed = true
  // Retain next/previous until any current dispatch has passed this node.
}
function removeRoot(target: JsNodeTarget, root: ListenerRoot): void {
  const kept: ListenerRoot[] = []
  for (let i = 0; i < target.roots.length; i++) if (target.roots[i] !== root) kept.push(target.roots[i])
  target.roots = kept
}
export function jsNodeRemove(target: JsNodeTarget, type: string, listener: JsValue, capture: boolean): void {
  const at = rootIndex(target, type)
  if (at < 0) return
  const root = target.roots[at]
  let link = root.sentinel.next
  while (link.kind === 'node') {
    const item = link.value
    if (jsSameValue(item.listener, listener) && item.capture === capture) {
      unlink(item); root.size--
      if (root.size === 0) removeRoot(target, root)
      target.removed(root.size, type, listener, capture)
      return
    }
    link = item.next
  }
}
export function jsNodeRemoveAll(target: JsNodeTarget, type: string, all: boolean): void {
  if (all) { target.roots = []; return }
  const at = rootIndex(target, type)
  if (at >= 0) removeRoot(target, target.roots[at])
  // Native removeAll does not unlink the active list or invoke removal hooks.
}

function handlerIndex(target: JsNodeTarget, type: string): number {
  for (let i = 0; i < target.handlers.length; i++) if (target.handlers[i].type === type) return i
  return -1
}
export function jsNodeGetHandler(target: JsNodeTarget, type: string): JsValue {
  const at = handlerIndex(target, type)
  if (at < 0) return jsNull()
  const value = jsGet(target.handlers[at].wrapper, 'handler')
  return value.kind === 'undefined' || value.kind === 'null' ? jsNull() : value
}
export function jsNodeHandlerWrapper(target:JsNodeTarget,type:string):JsValue {
  const at=handlerIndex(target,type)
  return at<0?jsUndefined():target.handlers[at].wrapper
}
export function jsNodeStoreHandler(target:JsNodeTarget,type:string,wrapper:JsValue):void {
  const at=handlerIndex(target,type)
  if(at<0)target.handlers.push({type,wrapper})
  else target.handlers[at].wrapper=wrapper
}
export function jsNodeAdjustHandlerCount(target:JsNodeTarget,type:string,adding:boolean):number {
  const at=rootIndex(target,type)
  if(at<0){jsThrowTypeError("Cannot read properties of undefined (reading 'size')");return 0}
  const root=target.roots[at];root.size+=adding?1:-1;return root.size
}
function handlerCount(target: JsNodeTarget, type: string, value: JsValue, adding: boolean): void {
  const at = rootIndex(target, type)
  if (at < 0) { jsThrowTypeError("Cannot read properties of undefined (reading 'size')"); return }
  const root = target.roots[at]
  root.size += adding ? 1 : -1
  if (adding) target.added(root.size, type, value, false, false, false, jsBoolean(false))
  else target.removed(root.size, type, value, false)
}
export function jsNodeSetHandler(target: JsNodeTarget, type: string, value: JsValue): void {
  const at = handlerIndex(target, type)
  if (at >= 0) {
    const wrapper = target.handlers[at].wrapper
    if (jsIsCallable(jsGet(wrapper,'handler'))) handlerCount(target, type, jsGet(wrapper,'handler'), false)
    jsSet(wrapper, 'handler', value)
    if (jsIsCallable(jsGet(wrapper,'handler'))) handlerCount(target, type, value, true)
    jsNodeStoreHandler(target,type,wrapper)
    return
  }
  let wrapper: JsValue = jsUndefined()
  wrapper = jsFunctionWithArity('eventHandler', 0, (self: JsValue, args: JsValue[]): JsValue => {
    if(!jsIsCallable(jsGet(wrapper,'handler')))return jsUndefined()
    const selected=jsGet(wrapper,'handler')
    if(!jsIsCallable(selected))return jsFault('t2p: event handler ReflectApply diagnostics need native callable formatting')
    return jsCall(selected,self,args)
  })
  jsDefine(wrapper, 'handler', value)
  jsNodeAdd(target, type, wrapper, false, false, false, false, false)
  jsNodeStoreHandler(target,type,wrapper)
}

function report(target: JsNodeTarget, error: JsValue): void { jsNodeNextTick((): void => { target.error(error) }) }
function observe(target: JsNodeTarget, value: JsValue): void {
  if (value.kind === 'undefined' || value.kind === 'null') return
  const then = jsGet(value, 'then')
  if (!jsIsCallable(then)) return
  const rejected = jsFunctionWithArity('', 1, (self: JsValue, args: JsValue[]): JsValue => { report(target, jsArg(args, 0)); return jsUndefined() })
  jsCall(then, value, [jsUndefined(), rejected])
}
function callObject(listener: JsValue, argument: JsValue): JsValue {
  const capability = jsPromiseCapability()
  try {
    // Native's async wrapper reads handleEvent for the condition and the call.
    if (jsTruthy(jsGet(listener, 'handleEvent'))) {
      const method = jsGet(listener, 'handleEvent')
      if (!jsIsCallable(method)) return jsFault('t2p: object event listeners need the original ReflectApply diagnostic')
      const value = jsCall(method, listener, [argument])
      const fulfilled = jsFunctionWithArity('', 1, (self: JsValue, args: JsValue[]): JsValue => jsCall(capability.resolve, jsUndefined(), [jsUndefined()]))
      const rejected = jsFunctionWithArity('', 1, (self: JsValue, args: JsValue[]): JsValue => jsCall(capability.reject, jsUndefined(), [jsArg(args, 0)]))
      jsPromiseAwait(value, fulfilled, rejected)
    } else jsCall(capability.resolve, jsUndefined(), [jsUndefined()])
  } catch (error) { jsCall(capability.reject, jsUndefined(), [error as JsValue]) }
  return capability.promise
}
function clearPassive(argument: JsValue): void {
  if (argument.kind === 'object' && weakMapHasIntrinsic(events, argument.value)) {
    const state = weakMapGetIntrinsic(events, argument.value, emptyEvent())
    if (state.slots.kind === 'private') { if (state.passive) state.passive = false; return }
  }
  if (nativePassiveKey.kind === 'symbol' && argument.kind !== 'undefined' && argument.kind !== 'null') {
    if (jsTruthy(jsGetProperty(argument, nativePassiveKey))) {
      if (argument.kind !== 'object') { jsFault('t2p: primitive Event passive writes need native diagnostics'); return }
      jsNodeEventWriteSlot(argument, nativePassiveKey, jsBoolean(false))
    }
  }
}
function hybrid(target: JsNodeTarget, type: JsValue, raw: JsValue, supplied: JsNodeEvent, provided: boolean): boolean {
  let event = supplied
  let created = provided
  if (created) { jsNodeEventSetTarget(event, target.receiver); jsNodeEventSetActive(event, true) }
  const at = type.kind === 'string' ? rootIndex(target, type.value) : -1
  if (at < 0) { if (created) jsNodeEventSetActive(event, false); return true }
  const root = target.roots[at]
  let link = root.sentinel.next
  if (link.kind === 'end') { if (created) jsNodeEventSetActive(event, false); return true }
  while (link.kind === 'node') {
    const item: Listener = link.value
    if (!root.resist && !item.passive && created && immediate(event)) break
    const next: Link = item.next
    if (item.removed || (created && immediate(event) && !item.resist)) { link = next; continue }
    if (item.once) { unlink(item); root.size--; target.removed(root.size, root.type, item.listener, item.capture) }
    let argument: JsValue = jsUndefined()
    try {
      if (!item.nodeStyle) {
        if (!created) { event = target.makeEvent(raw, type.kind === 'string' ? type.value : ''); jsNodeEventSetTarget(event, target.receiver); jsNodeEventSetActive(event, true); created = true }
        argument = event.value
        if (item.passive) jsNodeEventSetPassive(event, true)
      } else argument = raw
      const result = jsIsCallable(item.listener) ? jsCall(item.listener, target.receiver, [argument]) : callObject(item.listener, argument)
      // This intentionally retains the selected Node provider's per-callback
      // dispatch flag, including its later-listener currentTarget behavior.
      if (!item.nodeStyle) jsNodeEventSetActive(event, false)
      observe(target, result)
    } catch (error) { report(target, error as JsValue) }
    finally { clearPassive(argument) }
    link = next
  }
  if (created) jsNodeEventSetActive(event, false)
  return false
}
export function jsNodeEmit(target: JsNodeTarget, type: string, value: JsValue): boolean {
  const hadListeners = jsNodeListenerCount(target, type) > 0
  hybrid(target, jsString(type), value, emptyEvent(), false)
  return hadListeners
}
export function jsNodeDispatch(target: JsNodeTarget, event: JsNodeEvent): boolean {
  if (jsNodeEventActive(event)) { jsFault('t2p: recursive Event dispatch needs its native error adapter'); return false }
  const type = jsNodeEventType(event)
  if (type.kind !== 'string') { jsFault('t2p: Event dispatch needs an original string type'); return false }
  hybrid(target, type, event.value, event, true)
  return !jsNodeEventDefault(event)
}
/** The public wrapper supplies an already-evaluated property value as its key.
 * Registration converts to String; dispatch does not convert overridden types. */
export function jsNodeHybridDispatch(target: JsNodeTarget, type: JsValue, raw: JsValue, event: JsNodeEvent, provided: boolean): boolean {
  return hybrid(target, type, raw, event, provided)
}
