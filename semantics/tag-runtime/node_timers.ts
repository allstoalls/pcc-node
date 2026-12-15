'use t2 static'
// Node22 timer lists on the caller thread. One list per truncated duration,
// served in expiry then creation order. getLibuvNow() refreshes the loop time
// (Environment::GetNowUint64 calls uv_update_time), so a timer counts from its
// own insertion; processTimers(now) serves one batch against the time it was
// given. Public Timeout objects
// (node_global_timers.ts) schedule, unlink and count their own items here;
// Immediate queues are a separate source protocol.
import { type JsJob, jsFault, jsContinuationJob } from './core.ts'
import { jsNodeCheckpoint } from './node_ticks.ts'
import { type HostWakeStamp, hostWakeTime } from './host_wake.ts'

// counted: the item holds a loop reference released when it runs (the
// timers/promises path); Timeout objects keep their own reference counts.
export interface JsNodeTimerItem { readonly start: number; callback: JsJob; referenced: boolean; readonly counted: boolean; readonly msecs: number; enrolled: boolean }
type TimerItem = JsNodeTimerItem
interface TimerList { expiry: number; id: number; readonly msecs: number; items: TimerItem[]; cursor: number }

// Sorted by (expiry, id): the pop order of the original priority queue, whose
// comparator is a strict total order because list ids are unique.
let queue: TimerList[] = []
let nextListId = 0
let referencedCount = 0
let loopNow = 0
let retired = false
function emptyTimer(): void {}

/** uv_update_time: whole elapsed milliseconds of the artifact's monotonic
 * clock. 2**32 ns is 4294 ms and 967296 ns, so both terms stay exact. */
export function jsNodeTimersUpdate(): void {
  const stamp = hostWakeTime()
  const rest = stamp.high * 967296 + stamp.low
  loopNow = stamp.high * 4294 + (rest - rest % 1000000) / 1000000
}

function place(list: TimerList): void {
  const sorted: TimerList[] = []
  let inserted = false
  for (let i = 0; i < queue.length; i++) {
    const other = queue[i]
    if (other === list) continue
    if (!inserted && (list.expiry < other.expiry || (list.expiry === other.expiry && list.id < other.id))) {
      sorted.push(list)
      inserted = true
    }
    sorted.push(other)
  }
  if (!inserted) sorted.push(list)
  queue = sorted
}

function drop(list: TimerList): void {
  const kept: TimerList[] = []
  for (let i = 0; i < queue.length; i++) if (queue[i] !== list) kept.push(queue[i])
  queue = kept
}

/** new Timeout(callback, after, ...) followed by insert(): the coalesced delay
 * is 1 outside [1, 2**31-1], and the list key is its truncation. The start is
 * getLibuvNow(), a refreshed loop time. */
export function jsNodeTimerInsert(after: number, referenced: boolean, callback: JsJob): void {
  if (retired) { jsFault('t2p: the Node timer source has retired'); return }
  jsNodeTimersUpdate()
  let duration = after
  if (!(duration >= 1 && duration <= 2147483647)) {
    if (duration > 2147483647) { jsFault('t2p: TimeoutOverflowWarning requires the original process warning protocol'); return }
    duration = 1
  }
  const msecs = duration - duration % 1
  if (referenced) referencedCount++
  // The Timeout constructor records AsyncContextFrame.current() for its callback.
  enlist({ start: loopNow, callback: jsContinuationJob(callback), referenced, counted: true, msecs, enrolled: true })
}

/** insert(item, msecs, start): append to the list of its duration, creating
 * the list (expiry start + msecs) when there is none. */
function enlist(item: TimerItem): void {
  for (let i = 0; i < queue.length; i++) {
    if (queue[i].msecs === item.msecs) { queue[i].items.push(item); return }
  }
  const list: TimerList = { expiry: item.start + item.msecs, id: nextListId, msecs: item.msecs, items: [item], cursor: 0 }
  nextListId++
  place(list)
}

/** getLibuvNow(): uv_update_time, then the loop time in whole milliseconds. */
export function jsNodeTimerNow(): number {
  jsNodeTimersUpdate()
  return loopNow
}

/** insert(timer, msecs, start) for a Timeout object: msecs is its truncated
 * coalesced duration; no loop reference is taken here. */
export function jsNodeTimerSchedule(msecs: number, start: number, callback: JsJob): JsNodeTimerItem {
  if (retired) { jsFault('t2p: the Node timer source has retired'); return { start, callback, referenced: false, counted: false, msecs, enrolled: false } }
  const item: TimerItem = { start, callback, referenced: false, counted: false, msecs, enrolled: true }
  enlist(item)
  return item
}

/** L.remove(item); unenroll also deletes a referenced item's list once it is
 * empty, while an unreferenced item's empty list waits for its expiry. */
export function jsNodeTimerUnlink(item: JsNodeTimerItem, deleteEmptyList: boolean): void {
  if (!item.enrolled) return
  item.enrolled = false
  for (let i = 0; i < queue.length; i++) {
    const list = queue[i]
    if (list.msecs !== item.msecs) continue
    const kept: TimerItem[] = []
    for (let j = list.cursor; j < list.items.length; j++) if (list.items[j] !== item) kept.push(list.items[j])
    list.items = kept
    list.cursor = 0
    if (deleteEmptyList && kept.length === 0) drop(list)
    return
  }
}

/** incRefCount/decRefCount for Timeout objects. */
export function jsNodeTimerCount(delta: number): void { referencedCount += delta }

// listOnTimeout(list, now): serve due timers in insertion order. A timer that
// is not due re-arms the whole list behind every list created before this moment.
function serve(list: TimerList, now: number): boolean {
  let ran = false
  while (list.cursor < list.items.length) {
    const timer = list.items[list.cursor]
    if (now - timer.start < list.msecs) {
      const due = timer.start + list.msecs
      list.expiry = due > now + 1 ? due : now + 1
      list.id = nextListId
      nextListId++
      const rest: TimerItem[] = []
      for (let i = list.cursor; i < list.items.length; i++) rest.push(list.items[i])
      list.items = rest
      list.cursor = 0
      place(list)
      return ran
    }
    if (ran) jsNodeCheckpoint(false)
    else ran = true
    // The checkpoint can remove this timer and compact the list. In that case
    // the new head still needs its own turn, although Node finishes the timer
    // it had already selected before the checkpoint.
    if (list.cursor < list.items.length && list.items[list.cursor] === timer) list.cursor++
    timer.enrolled = false
    const callback = timer.callback
    timer.callback = emptyTimer
    try { callback() }
    finally { if (timer.counted && timer.referenced) referencedCount-- }
  }
  drop(list)
  return ran
}

/** processTimers(now): every list whose expiry has passed, with a tick and
 * microtask checkpoint between lists and between timers of one list. The
 * caller runs the final checkpoint, as the native callback scope does. */
export function jsNodeTimersRun(): boolean {
  if (retired) return false
  // Timer callbacks can refresh the loop time; this batch keeps its own now.
  const now = loopNow
  let ran = false
  let served = false
  while (queue.length !== 0 && queue[0].expiry <= now) {
    if (served) jsNodeCheckpoint(false)
    else served = true
    if (serve(queue[0], now)) ran = true
  }
  return ran
}

export function jsNodeTimersPending(): boolean { return !retired && queue.length !== 0 }
export function jsNodeTimersReferenced(): boolean { return !retired && referencedCount > 0 }

/** The earliest expiry as an absolute monotonic nanosecond stamp. */
export function jsNodeTimersDeadline(): HostWakeStamp {
  if (queue.length === 0) { jsFault('t2p: no Node timer deadline is pending'); return { low: 0, high: 0 } }
  const expiry = queue[0].expiry
  // expiry * 10**6 stays below 2**53 for about 104 days of elapsed time.
  if (!(expiry >= 0 && expiry <= 9000000000)) { jsFault('t2p: Node timer deadline exceeds the native monotonic clock range'); return { low: 0, high: 0 } }
  const nanoseconds = expiry * 1000000
  const low = nanoseconds % 4294967296
  return { low, high: (nanoseconds - low) / 4294967296 }
}

export function jsNodeTimersRetire(): void {
  if (retired) return
  retired = true
  for (let i = 0; i < queue.length; i++) {
    const items = queue[i].items
    for (let j = 0; j < items.length; j++) items[j].callback = emptyTimer
  }
  queue = []
  referencedCount = 0
}
