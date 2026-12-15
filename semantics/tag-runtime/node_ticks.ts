'use t2 static'
// Caller-thread Node checkpoints. Public process.nextTick, async_hooks and
// standalone entry-mode selection remain the source host adapter's job.
import { type JsJob, jsDrainJobs, jsCheckpointJobs, jsJobsAreRunning, jsJobsPending, jsContinuationJob } from './core.ts'
let ticks: JsJob[] = []
let cursor = 0
let running = false
function emptyTick(): void {}

/** nextTick records AsyncContextFrame.current(); processTicks exchanges it
 * around the callback and restores the prior frame. */
export function jsNodeNextTick(job: JsJob): void { ticks.push(jsContinuationJob(job)) }
export function jsNodeTicksPending(): boolean { return cursor < ticks.length }
export function jsNodeTicksRetire(): void { ticks = []; cursor = 0 }

/** Module-owned turns first finish their current microtask batch; host callback
 * checkpoints drain nextTick before Promise jobs. Neither reenters a drain. */
export function jsNodeCheckpoint(microtasksFirst: boolean): void {
  if (running || jsJobsAreRunning()) return
  running = true
  try {
    if (microtasksFirst) jsDrainJobs()
    for (;;) {
      while (cursor < ticks.length) {
        const job = ticks[cursor]
        ticks[cursor] = emptyTick
        cursor++
        job()
      }
      ticks = []
      cursor = 0
      jsDrainJobs()
      if (cursor < ticks.length) continue
      // Rejection checks run only after both queues have reached a checkpoint.
      jsCheckpointJobs()
      if (cursor === ticks.length && !jsJobsPending()) break
    }
  } finally {
    if (cursor === ticks.length) { ticks = []; cursor = 0 }
    running = false
  }
}
