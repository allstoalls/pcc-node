'use t2 static'
// Source-owned transport. Explicit close delivers events; environment retirement
// drops ownership without executing application callbacks. Transfers stay separate.
import { type JsValue, type JsJob, jsUndefined, jsBoolean, jsFault } from './core.ts'
import { type JsMessageSnapshot, jsMessageWrite, jsMessageRead } from './message_clone.ts'
import { type JsNodeTaskSource, jsNodeTaskSource, jsNodeTaskStart, jsNodeTaskStop,
  jsNodeTaskRef, jsNodeTaskHasRef, jsNodeTaskSignal, jsNodeTaskClose } from './node_tasks.ts'

interface JsPortPacket { control: boolean; snapshot: JsMessageSnapshot }
type JsPortSide = { readonly kind: 'empty' } | { readonly kind: 'port'; readonly value: JsPortEndpoint }
interface JsPortGroup { sides: JsPortSide[] }
export interface JsPortEndpoint {
  source: JsNodeTaskSource
  group: JsPortGroup
  side: number
  entangled: boolean
  closing: boolean
  detached: boolean
  queue: JsPortPacket[]
  cursor: number
  message: (value: JsValue) => void
  messageError: (error: JsValue) => void
  closeEvent: JsJob
  release: JsJob
}
export interface JsPortPair { first: JsPortEndpoint; second: JsPortEndpoint }
/** An API adapter must turn a failed write into its genuine DOMException. */
export interface JsPortPostReply { ok: boolean; result: JsValue; error: string }
export interface JsPortReadReply { present: boolean; value: JsValue }

function ignoreValue(value: JsValue): void {}
function ignoreClose(): void {}
function emptySnapshot(): JsMessageSnapshot { return { root: { kind: 'undefined' }, nodes: [] } }

function endpoint(group: JsPortGroup, side: number): JsPortEndpoint {
  const source = jsNodeTaskSource()
  const port: JsPortEndpoint = { source, group, side, entangled:false, closing: false, detached: false,
    queue: [], cursor: 0, message: ignoreValue, messageError: ignoreValue, closeEvent: ignoreClose, release:ignoreClose }
  source.retire = (): void => retire(port)
  source.provider = { kind: 'inbox', count: (): number => port.queue.length - port.cursor,
    head: (): number => port.cursor >= port.queue.length ? 0 : port.queue[port.cursor].control ? 2 : 1,
    take: (): boolean => deliver(port) }
  return port
}

function release(port: JsPortEndpoint): void {
  const callback = port.release
  port.release = ignoreClose
  callback()
}
function retire(port: JsPortEndpoint): void {
  if (!port.detached) port.group.sides[port.side] = { kind: 'empty' }
  port.closing = true
  port.detached = true
  port.group = { sides: [] }
  port.queue = []
  port.cursor = 0
  port.message = ignoreValue
  port.messageError = ignoreValue
  port.closeEvent = ignoreClose
  release(port)
}

export function jsPortFirst(): JsPortEndpoint {
  const group: JsPortGroup = { sides: [{ kind: 'empty' }, { kind: 'empty' }] }
  const first = endpoint(group, 0)
  group.sides[0] = { kind: 'port', value: first }
  return first
}
export function jsPortEntangle(first:JsPortEndpoint,second:JsPortEndpoint):void {
  const group=first.group
  if(first===second||first.side!==0||second.side!==0||first.detached||second.detached||group.sides[1].kind!=='empty'||second.group.sides[1].kind!=='empty'){jsFault('t2p: invalid private port pairing');return}
  second.group=group
  second.side=1
  first.entangled=true
  second.entangled=true
  group.sides[1] = { kind: 'port', value: second }
}
export function jsPortPair(): JsPortPair {
  const first=jsPortFirst()
  const second=jsPortFirst()
  jsPortEntangle(first,second)
  return { first, second }
}
export function jsPortStart(port: JsPortEndpoint): void { jsNodeTaskStart(port.source) }
export function jsPortStop(port: JsPortEndpoint): void { jsNodeTaskStop(port.source) }
export function jsPortRef(port: JsPortEndpoint, referenced: boolean): void { jsNodeTaskRef(port.source, referenced) }
export function jsPortHasRef(port: JsPortEndpoint): boolean { return jsNodeTaskHasRef(port.source) }

function enqueue(port: JsPortEndpoint, packet: JsPortPacket): void {
  // Closing still owns its native inbox until the close phase detaches it.
  // Automatic dispatch stops, but force-receive may observe later posts.
  if (port.detached) return
  port.queue.push(packet)
  jsNodeTaskSignal(port.source)
}

/** The closing entry state is selected before serialization, which may itself
 * close the sender. A live sender's getter-close can still dispatch its packet. */
export function jsPortPost(port: JsPortEndpoint, value: JsValue): JsPortPostReply {
  const active = port.entangled && !port.closing && !port.detached
  const written = jsMessageWrite(value)
  if (!written.ok) return { ok: false, result: jsUndefined(), error: written.error }
  if (!active) return { ok: true, result: jsUndefined(), error: '' }
  if (port.detached) return { ok: true, result: jsBoolean(true), error: '' }
  const peer = port.group.sides[1 - port.side]
  if (peer.kind === 'empty') return { ok: true, result: jsBoolean(false), error: '' }
  enqueue(peer.value, { control: false, snapshot: written.snapshot })
  return { ok: true, result: jsBoolean(true), error: '' }
}

function take(port: JsPortEndpoint): JsPortPacket {
  const packet = port.queue[port.cursor]
  port.queue[port.cursor] = { control: false, snapshot: emptySnapshot() }
  port.cursor++
  if (port.cursor === port.queue.length) { port.queue = []; port.cursor = 0 }
  else if (port.cursor >= 1024 && port.cursor * 2 >= port.queue.length) {
    const pending: JsPortPacket[] = []
    for (let i = port.cursor; i < port.queue.length; i++) pending.push(port.queue[i])
    port.queue = pending
    port.cursor = 0
  }
  return packet
}

/** Synchronous receive consumes the same inbox without dispatch or checkpoint.
 * Closing handles retain their data until the close phase actually detaches it. */
export function jsPortReceive(port: JsPortEndpoint): JsPortReadReply {
  if (port.detached || port.cursor >= port.queue.length) return { present: false, value: jsUndefined() }
  const packet = take(port)
  if (packet.control) { jsPortClose(port); return { present: false, value: jsUndefined() } }
  return { present: true, value: jsMessageRead(packet.snapshot) }
}

function deliver(port: JsPortEndpoint): boolean {
  const packet = take(port)
  if (packet.control) { jsPortClose(port); return false }
  let value: JsValue = jsUndefined()
  try { value = jsMessageRead(packet.snapshot) }
  catch (error) { port.messageError(error as JsValue); return true }
  // Listener exceptions belong to EventTarget's reporting policy, not to the
  // deserialization error event. The task owner retains pending work on escape.
  port.message(value)
  return true
}

export function jsPortClose(port: JsPortEndpoint): void {
  if (port.closing || port.detached) return
  port.closing = true
  jsNodeTaskClose(port.source, (): void => {
    const group = port.group
    const peer = group.sides[1 - port.side]
    group.sides[port.side] = { kind: 'empty' }
    port.detached = true
    port.group = { sides: [] }
    port.queue = []
    port.cursor = 0
    if (peer.kind === 'port') enqueue(peer.value, { control: true, snapshot: emptySnapshot() })
    release(port)
    try { port.closeEvent() }
    finally {
      // The native close callback owns the wrapper through invocation, then
      // releases that ownership even when user delivery throws. Public event
      // listeners remain in their separate EventTarget state.
      port.message = ignoreValue
      port.messageError = ignoreValue
      port.closeEvent = ignoreClose
    }
  })
}
