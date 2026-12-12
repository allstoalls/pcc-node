'use t2 static'
import { type JsValue, jsArg } from './core.ts'
import { type JsPortEndpoint, jsPortRef, jsPortStart, jsPortStop } from './message_port.ts'
import { type JsNodeTarget, jsNodeTarget, jsNodeAdd, jsNodeListenerCount, jsNodeEvent,
  jsNodeEmit, jsNodeDispatch } from './node_events.ts'
import { jsFunctionWithArity, jsUndefined } from './core.ts'

/** Bind the qualified transport to Node's listener hooks. Public native method
 * wrappers, Event views and resource ownership remain separate adapters. */
export function jsPortEventTarget(port: JsPortEndpoint, receiver: JsValue): JsNodeTarget {
  const target = jsNodeTarget(receiver)
  const added = target.added
  const removed = target.removed
  const start = (size: number): void => { if (size === 0) { jsPortRef(port, true); jsPortStart(port) } }
  const stop = (size: number): void => { if (size === 0) { jsPortStop(port); jsPortRef(port, false) } }
  jsNodeAdd(target, 'newListener', jsFunctionWithArity('', 1, (self: JsValue, args: JsValue[]): JsValue => {
    const type = jsArg(args, 0)
    if (type.kind === 'string' && type.value === 'message') start(jsNodeListenerCount(target, 'message'))
    return jsUndefined()
  }), false, false, false, true, false)
  jsNodeAdd(target, 'removeListener', jsFunctionWithArity('', 1, (self: JsValue, args: JsValue[]): JsValue => {
    const type = jsArg(args, 0)
    if (type.kind === 'string' && type.value === 'message') stop(jsNodeListenerCount(target, 'message'))
    return jsUndefined()
  }), false, false, false, true, false)
  target.added = (size: number, type: string, listener: JsValue, once: boolean, capture: boolean, passive: boolean, weak:JsValue): void => {
    if (type === 'message') start(size - 1)
    added(size, type, listener, once, capture, passive, weak)
  }
  target.removed = (size: number, type: string, listener: JsValue, capture: boolean): void => {
    if (type === 'message') stop(size)
    removed(size, type, listener, capture)
  }
  port.message = (value: JsValue): void => { jsNodeEmit(target, 'message', value) }
  port.messageError = (value: JsValue): void => { jsNodeEmit(target, 'messageerror', value) }
  port.closeEvent = (): void => { jsNodeDispatch(target, jsNodeEvent('close', jsUndefined(), false)) }
  return target
}
