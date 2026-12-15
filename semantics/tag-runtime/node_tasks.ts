'use t2 static'
// Node22 async-source rounds. The session selects native waits and liveness;
// this unit dispatches caller-thread callbacks and retains source leases.
import { type JsJob, type JsValue, jsUndefined, jsJobsAreRunning, jsFault, jsContinuationData, jsExchangeContinuationData, jsSetContinuationData } from './core.ts'
import { jsNodeCheckpoint } from './node_ticks.ts'

export interface JsNodeTaskSource {
  jobs: JsJob[]
  cursor: number
  scheduled: boolean
  receiving: boolean
  referenced: boolean
  open: boolean
  // Native handle ownership is independent of event-loop ref/unref state.
  // Keep the public wrapper through the close callback and its checkpoint.
  owner: JsValue
  // Internal owner cleanup only; it must not invoke application callbacks.
  retire: JsJob
  provider: JsNodeTaskProvider
  // AsyncContextFrame.current() when the handle was created: its callbacks
  // run in this frame, as AsyncWrap::MakeCallback does.
  readonly frame: JsValue
}

/** A caller-owned inbox exposes only count, head kind and one consume step.
 * Head 0 is empty, 1 is ordinary data, 2 is control allowed while stopped.
 * Take consumes before calling source code and reports whether to checkpoint. */
export type JsNodeTaskProvider =
  | { readonly kind: 'jobs' }
  | { readonly kind: 'inbox'; readonly count: () => number;
      readonly head: () => number; readonly take: () => boolean }

let sources: JsNodeTaskSource[] = []
type CloseTask = { readonly kind: 'empty' } | { readonly kind: 'job'; readonly source: JsNodeTaskSource; readonly job: JsJob }
let closing: CloseTask[] = []
let closingBatch: CloseTask[] = []
let closingIndex = -1
let activeClosing = 0
let activeCloseTask: CloseTask = { kind: 'empty' }
let running = false
function emptyTask(): void {}

export function jsNodeTaskSource(): JsNodeTaskSource {
  const source: JsNodeTaskSource = { jobs: [], cursor: 0, scheduled: false,
    receiving: false, referenced: false, open: true, owner:jsUndefined(), retire:emptyTask, provider: { kind: 'jobs' },
    frame: jsContinuationData() }
  sources.push(source)
  return source
}

export function jsNodeTaskInbox(count: () => number, head: () => number, take: () => boolean): JsNodeTaskSource {
  const source = jsNodeTaskSource()
  source.provider = { kind: 'inbox', count, head, take }
  return source
}
export function jsNodeTaskSignal(source: JsNodeTaskSource): void {
  if (source.open) source.scheduled = true
}
function pendingCount(source: JsNodeTaskSource): number {
  const provider = source.provider
  if (provider.kind === 'inbox') return provider.count()
  return source.jobs.length - source.cursor
}

export function jsNodeTaskStart(source: JsNodeTaskSource): void {
  if (!source.open) return
  source.receiving = true
  if (pendingCount(source) > 0) source.scheduled = true
}
export function jsNodeTaskStop(source: JsNodeTaskSource): void {
  source.receiving = false
}
export function jsNodeTaskRef(source: JsNodeTaskSource, referenced: boolean): void {
  if (source.open) source.referenced = referenced
}
export function jsNodeTaskHasRef(source: JsNodeTaskSource): boolean {
  return source.open && source.referenced
}
export function jsNodeTaskPost(source: JsNodeTaskSource, job: JsJob): boolean {
  if (!source.open) return false
  if (source.provider.kind === 'inbox') { jsFault('t2p: post through the task source inbox owner'); return false }
  source.jobs.push(job)
  source.scheduled = true
  return true
}

/** Remove a source from future poll snapshots immediately, then release its
 * queued captures and run its close action in the native-style close phase. */
export function jsNodeTaskClose(source: JsNodeTaskSource, closed: JsJob): void {
  if (!source.open) return
  source.open = false
  source.referenced = false
  source.scheduled = false
  const kept: JsNodeTaskSource[] = []
  for (let i = 0; i < sources.length; i++) if (sources[i] !== source) kept.push(sources[i])
  sources = kept
  const task:CloseTask={kind:'job',source,job:(): void => {
    source.jobs = []
    source.cursor = 0
    source.provider = { kind: 'jobs' }
    // HandleWrap::OnClose calls back through the handle's MakeCallback.
    const prior = jsExchangeContinuationData(source.frame)
    try { closed() } finally { jsSetContinuationData(prior) }
  }}
  closing.push(task)
}

/** A retained native-style lease remains live even when unreferenced. */
export function jsNodeTaskLeaseCount():number {
  return sources.length+closing.length+(closingIndex<0?0:closingIndex+1)+activeClosing
}

function retireSource(source: JsNodeTaskSource): void {
  source.open = false
  source.referenced = false
  source.receiving = false
  source.scheduled = false
  source.jobs = []
  source.cursor = 0
  source.provider = { kind: 'jobs' }
  source.owner = jsUndefined()
  const retire = source.retire
  source.retire = emptyTask
  retire()
}
/** Environment teardown discards open/unreferenced handles and pending closes
 * without running their public callbacks or restarting the source loop. */
export function jsNodeTasksRetire(): void {
  for (let i = 0; i < sources.length; i++) retireSource(sources[i])
  for (let i = 0; i < closing.length; i++) {
    const task = closing[i]
    if (task.kind === 'job') retireSource(task.source)
  }
  for (let i = 0; i <= closingIndex; i++) {
    const task = closingBatch[i]
    if (task.kind === 'job') retireSource(task.source)
  }
  const active = activeCloseTask
  if (active.kind === 'job') retireSource(active.source)
  sources = []
  closing = []
  closingBatch = []
  closingIndex = -1
}

export function jsNodeTasksPending(): boolean {
  if (closing.length !== 0 || closingIndex >= 0) return true
  for (let i = 0; i < sources.length; i++) if (sources[i].scheduled) return true
  return false
}
export function jsNodeTasksReferenced(): boolean {
  if (closing.length !== 0 || closingIndex >= 0) return true
  for (let i = 0; i < sources.length; i++) if (sources[i].referenced) return true
  return false
}

function runSource(source: JsNodeTaskSource): void {
  source.scheduled = false
  let budget = pendingCount(source)
  if (budget < 1000) budget = 1000
  let completed = false
  try {
    while (source.open) {
      if (budget === 0) { source.scheduled = true; break }
      budget--
      const provider = source.provider
      if (provider.kind === 'inbox') {
        const head = provider.head()
        if (head === 0 || (!source.receiving && head !== 2)) break
        const prior = jsExchangeContinuationData(source.frame)
        let checkpoint = false
        try { checkpoint = provider.take() } finally { jsSetContinuationData(prior) }
        if (checkpoint) jsNodeCheckpoint(false)
      } else {
        if (!source.receiving || source.cursor >= source.jobs.length) break
        const job = source.jobs[source.cursor]
        source.jobs[source.cursor] = emptyTask
        source.cursor++
        const prior = jsExchangeContinuationData(source.frame)
        try { job() } finally { jsSetContinuationData(prior) }
        jsNodeCheckpoint(false)
      }
    }
    completed = true
  } finally {
    if (!completed && source.open) source.scheduled = true
    if (source.cursor === source.jobs.length) { source.jobs = []; source.cursor = 0 }
    else if (source.open && source.cursor >= 1024 && source.cursor * 2 >= source.jobs.length) {
      const pending: JsJob[] = []
      for (let i = source.cursor; i < source.jobs.length; i++) pending.push(source.jobs[i])
      source.jobs = pending
      source.cursor = 0
    }
  }
}

/** One creation-ordered async-source snapshot, then one LIFO close snapshot.
 * A source created during this round belongs to the next round. Work posted to
 * an existing later source can still run in this one, matching the provider. */
export function jsNodeTaskTurn(): boolean {
  if (running || jsJobsAreRunning()) return false
  running = true
  let active = false
  try {
    jsNodeCheckpoint(true)
    const snapshot: JsNodeTaskSource[] = []
    for (let i = 0; i < sources.length; i++) snapshot.push(sources[i])
    for (let i = 0; i < snapshot.length; i++) {
      const source = snapshot[i]
      if (source.open && source.scheduled) { active = true; runSource(source) }
    }
    if (closingIndex < 0) {
      closingBatch = closing
      closing = []
      closingIndex = closingBatch.length - 1
    }
    while (closingIndex >= 0) {
      const task = closingBatch[closingIndex]
      closingBatch[closingIndex] = {kind:'empty'}
      closingIndex--
      active = true
      if(task.kind==='job') {
        activeClosing++
        activeCloseTask = task
        try { task.job();jsNodeCheckpoint(false) }
        finally { task.source.owner=jsUndefined();activeClosing--;activeCloseTask={kind:'empty'} }
      }
    }
    return active
  } finally {
    if (closingIndex < 0) closingBatch = []
    running = false
  }
}
