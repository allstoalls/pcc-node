'use t2 static'
// Source callbacks are retained here, never inside a native worker request.
import { type HostFilesystemRequest, type HostFilesystemReply, hostFilesystemConfigure, hostFilesystemNext, hostFilesystemComplete } from './host_filesystem.ts'
import { hostProcessEnvironment, hostProcessFinishIo } from './host_process.ts'
import { jsFault, jsCurrentExecutionScope, jsUndefined, jsContinuationJob } from './core.ts'
import { jsNodeCheckpoint } from './node_ticks.ts'
interface Pending { readonly request:HostFilesystemRequest; readonly done:()=>void }
let pending:Pending[]=[]
let configured=false
let retired=false
export function jsNodeFilesystemConfigure():void {
  if(retired)jsFault('t2p: filesystem session has retired')
  if(configured)return
  const env=hostProcessEnvironment('UV_THREADPOOL_SIZE')
  if(env.present&&env.value!==''&&env.value!=='4')jsFault('t2p: nondefault Node worker-pool configuration requires its native profile')
  hostFilesystemConfigure(4);configured=true
}
export function jsNodeFilesystemSubmitJob(request:HostFilesystemRequest,done:()=>void):void {
  if(retired)jsFault('t2p: filesystem session has retired')
  const scope=jsCurrentExecutionScope()
  // The request wrap records AsyncContextFrame.current(); its MakeCallback
  // runs the completion in that frame.
  const job=jsContinuationJob(done)
  pending.push({request,done:():void=>{scope.invoke(()=>{job();return jsUndefined()})}})
}
export function jsNodeFilesystemSubmit(request:HostFilesystemRequest,done:(reply:HostFilesystemReply)=>void):void {
  jsNodeFilesystemSubmitJob(request,():void=>{
    const reply=hostFilesystemComplete(request)
    if(!reply.ready)jsFault('t2p: selected filesystem completion is not ready')
    done(reply)
  })
}
export function jsNodeFilesystemPending():boolean {return pending.length!==0}
export function jsNodeFilesystemTurn():boolean {
  if(pending.length===0)return false
  const keys:HostFilesystemRequest[]=[]
  for(let i=0;i<pending.length;i++)keys.push(pending[i].request)
  const selected=hostFilesystemNext(keys)
  if(selected.low===0&&selected.high===0)return false
  const kept:Pending[]=[]
  let index=-1
  for(let i=0;i<pending.length;i++){
    if(pending[i].request.low===selected.low&&pending[i].request.high===selected.high)index=i
    else kept.push(pending[i])
  }
  if(index<0)jsFault('t2p: filesystem completion has no source owner')
  const job=pending[index]
  pending=kept
  // Remove before invoking user effects; exceptions cannot replay a result.
  job.done()
  jsNodeCheckpoint(false)
  return true
}
export function jsNodeFilesystemRetire():void {
  if(retired)return
  retired=true
  pending=[]
  if(configured)hostProcessFinishIo()
}
