'use t2 static'
// Node22 standalone source session. Native producers publish wake generations;
// source callbacks and reference decisions remain on the caller thread.
import { type JsJob, jsInstallHostSession, jsJobsAreRunning, jsFault } from './core.ts'
import { jsNodeCheckpoint, jsNodeTicksRetire } from './node_ticks.ts'
import { jsNodeTasksReferenced, jsNodeTasksPending, jsNodeTaskTurn, jsNodeTasksRetire } from './node_tasks.ts'
import { jsNodeFilesystemPending, jsNodeFilesystemTurn, jsNodeFilesystemRetire } from './node_filesystem_tasks.ts'
import { hostWakeEpoch, hostWakeWait, hostWakeWaitUntil } from './host_wake.ts'
import { jsNodeTimersUpdate, jsNodeTimersRun, jsNodeTimersPending, jsNodeTimersReferenced, jsNodeTimersDeadline, jsNodeTimersRetire } from './node_timers.ts'
import { jsNodeImmediatesReferenced, jsNodeImmediatesRun, jsNodeImmediatesRetire } from './node_immediates.ts'
import { jsNodeChildrenUpdate } from './node_child_tasks.ts'
import { jsNodeWatchesUpdate } from './node_watch_tasks.ts'

let installed = false
let running = false
let retired = false

// Readiness sources a program installs on first use, such as native TCP streams.
const polls: JsJob[] = []
export function jsNodeSessionPoll(poll: JsJob): void { polls.push(poll) }
function run(microtasksFirst: boolean): boolean {
  if (running || jsJobsAreRunning()) return false
  if (retired) { jsFault('t2p: the Node source session has already retired'); return false }
  running = true
  let entered = false
  try {
    jsNodeCheckpoint(microtasksFirst)
    // uv_run(UV_RUN_DEFAULT) serves expired timers once before its loop.
    jsNodeTimersUpdate()
    if (jsNodeTimersRun()) { entered = true; jsNodeCheckpoint(false) }
    for (;;) {
      // Observe before checking readiness, so a concurrent native publication
      // between the check and the blocking wait cannot be lost.
      const observed = hostWakeEpoch()
      if (!jsNodeTasksReferenced() && !jsNodeFilesystemPending() && !jsNodeTimersReferenced() && !jsNodeImmediatesReferenced()) return entered
      entered = true
      let progressed=false
      jsNodeChildrenUpdate()
      jsNodeWatchesUpdate()
      for (let i = 0; i < polls.length; i++) polls[i]()
      if (jsNodeTasksPending()) { jsNodeTaskTurn(); progressed=true }
      if (jsNodeFilesystemTurn()) progressed=true
      // The check phase follows polling.
      if (jsNodeImmediatesRun()) progressed=true
      // After polling, libuv refreshes its time and serves expired timers.
      jsNodeTimersUpdate()
      if (jsNodeTimersRun()) { jsNodeCheckpoint(false); progressed=true }
      if (!progressed) {
        // An unreferenced timer still fires while other work keeps the loop alive.
        if (jsNodeTimersPending()) hostWakeWaitUntil(observed, jsNodeTimersDeadline())
        else hostWakeWait(observed)
      }
    }
  } finally { running = false }
}
function release(): void {
  if (retired) return
  retired = true
  jsNodeFilesystemRetire()
  jsNodeTimersRetire()
  jsNodeImmediatesRetire()
  jsNodeTasksRetire()
  jsNodeTicksRetire()
}
export function jsNodeSessionOwnsTasks(): boolean { return installed }
export function jsInstallNodeSession(): void {
  if (retired) { jsFault('t2p: the Node source session has already retired'); return }
  if (installed) return
  installed = true
  jsInstallHostSession(run, release)
}
