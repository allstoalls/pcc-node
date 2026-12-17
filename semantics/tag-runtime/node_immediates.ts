'use t2 static'
// internal/timers processImmediate of Node 24.21: the check phase after polling runs
// the immediates queued before it, with ticks and microtasks after each one. An
// immediate queued meanwhile waits for the next turn. Internal users only; the
// Immediate object and the global setImmediate keep named boundaries.
import {type JsJob,type JsValue,jsContinuationData,jsExchangeContinuationData,jsSetContinuationData} from './core.ts'
import {jsNodeCheckpoint} from './node_ticks.ts'

interface Immediate {readonly callback:JsJob;readonly referenced:boolean;readonly frame:JsValue}
let queue:Immediate[]=[],outstanding:Immediate[]=[],next=0

export function jsNodeImmediate(callback:JsJob,referenced:boolean):void {
 queue.push({callback,referenced,frame:jsContinuationData()})
}
export function jsNodeImmediatesReferenced():boolean {
 for(let i=next;i<outstanding.length;i++)if(outstanding[i].referenced)return true
 for(let i=0;i<queue.length;i++)if(queue[i].referenced)return true
 return false
}
/** One check phase; a callback that throws leaves the rest outstanding. */
export function jsNodeImmediatesRun():boolean {
 if(next>=outstanding.length){outstanding=queue;queue=[];next=0}
 if(outstanding.length===0)return false
 while(next<outstanding.length){
  const immediate=outstanding[next]
  next++
  const previous=jsExchangeContinuationData(immediate.frame)
  try{immediate.callback()}finally{jsSetContinuationData(previous)}
  jsNodeCheckpoint(false)
 }
 outstanding=[];next=0
 return true
}
export function jsNodeImmediatesRetire():void {queue=[];outstanding=[];next=0}
