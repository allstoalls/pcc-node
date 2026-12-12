'use t2 static'
// Node22.22.3's default synchronous load profile. Every continuation below
// corresponds to an original loader/job/utils await or async return, rather
// than a guessed count of microtasks. The source Module is already compiled;
// its body is never evaluated by request/configuration or cache creation.
import {requireDefaultNodeHooks} from './node_module_hooks.ts'
import {
 type JsValue, jsArg, jsCall, jsFault, jsFunctionWithArity,
 jsHasProperty, objectPrototype,
} from './core.ts'
import {
 type PromiseCapability, jsPromiseAwait, jsPromiseCapability, jsPromiseThenIntrinsic,
} from './promise.ts'
import {type JsModule,jsModuleEvaluation} from './module.ts'
import {jsModuleGetNamespace,jsModuleLink} from './module_exports.ts'
import {type JsImportRequest,jsImportFail} from './import.ts'

interface NodeJob {
 module: JsModule
 modulePromise: JsValue
 linked: PromiseCapability
 dependencies: NodeJob[]
 hasInstantiation: boolean
 instantiated: JsValue
}
interface JobResult { jobs: NodeJob[] }
interface Pending { count: number }
type NodeStep = () => void
const jobs:NodeJob[]=[]
const none:JsValue={kind:'undefined'}

function fulfill(capability:PromiseCapability):void{jsCall(capability.resolve,none,[none])}
function reject(capability:PromiseCapability,error:JsValue):void{jsCall(capability.reject,none,[error])}
function resolved():JsValue{const result=jsPromiseCapability();fulfill(result);return result.promise}
function onRejected(capability:PromiseCapability):JsValue{
 return jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{reject(capability,jsArg(args,0));return none})
}
function stepCallback(step:NodeStep,capability:PromiseCapability):JsValue{
 return jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{
  try{step()}catch(error){reject(capability,error as JsValue)}
  return none
 })
}
function awaitStep(promise:JsValue,step:NodeStep,capability:PromiseCapability):void{
 jsPromiseAwait(promise,stepCallback(step,capability),onRejected(capability))
}
function returnPromise(capability:PromiseCapability,value:JsValue):void{
 jsCall(capability.resolve,none,[value])
}

/** Primordials' null-prototype ArrayLike/void collection has one derived
 * then reaction per input, and resolves synchronously for an empty input. */
function allReady(promises:JsValue[]):JsValue{
 const result=jsPromiseCapability()
 const pending:Pending={count:promises.length}
 if(pending.count===0)fulfill(result)
 const yes=jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{
  pending.count--
  if(pending.count===0)fulfill(result)
  return none
 })
 const no=onRejected(result)
 for(let i=0;i<promises.length;i++)jsPromiseThenIntrinsic(promises[i],yes,no)
 return result.promise
}

/** getModuleJobForImport awaits the actual resolution result before its
 * load-cache lookup. Typed result slots keep private jobs out of user data. */
function getJob(module:JsModule,result:JobResult):JsValue{
 const value=jsPromiseCapability()
 awaitStep(none,()=>{result.jobs.push(jobFor(module));fulfill(value)},value)
 return value.promise
}

function jobFor(module:JsModule):NodeJob{
 for(let i=0;i<jobs.length;i++)if(jobs[i].module===module)return jobs[i]
 const warm=module.status===2 || module.status===3
 const linked=jsPromiseCapability()
 const job:NodeJob={module,modulePromise:resolved(),linked,dependencies:[],hasInstantiation:warm,instantiated:none}
 jobs.push(job)
 if(warm){fulfill(linked);job.instantiated=resolved()}
 else linkJob(job)
 return job
}

/** ModuleJob._link waits for its module, then all dependency module
 * promises. It never waits for dependency linked promises (cycle safety). */
function linkJob(job:NodeJob):void{
 awaitStep(job.modulePromise,()=>{
  const modules=job.module.dependencies()
  const pending:JsValue[]=[]
  for(let i=0;i<modules.length;i++){
   const selected:JobResult={jobs:[]}
   const dependency=getJob(modules[i],selected)
   const yes=jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{
    const value=selected.jobs[0]
    job.dependencies.push(value)
    return value.modulePromise
   })
   pending.push(jsPromiseThenIntrinsic(dependency,yes,none))
  }
  awaitStep(allReady(pending),()=>{fulfill(job.linked)},job.linked)
 },job.linked)
}

/** _instantiate's visited set is shared by the recursive async graph
 * walk, including early resolved returns for an already visited job. */
function addGraph(job:NodeJob,visited:NodeJob[]):JsValue{
 const result=jsPromiseCapability()
 for(let i=0;i<visited.length;i++)if(visited[i]===job){fulfill(result);return result.promise}
 visited.push(job)
 awaitStep(job.linked.promise,()=>{
  const pending:JsValue[]=[]
  for(let i=0;i<job.dependencies.length;i++)pending.push(addGraph(job.dependencies[i],visited))
  returnPromise(result,allReady(pending))
 },result)
 return result.promise
}

function instantiate(job:NodeJob):JsValue{
 if(job.hasInstantiation)return job.instantiated
 const result=jsPromiseCapability()
 job.hasInstantiation=true
 job.instantiated=result.promise
 const visited:NodeJob[]=[]
 awaitStep(addGraph(job,visited),()=>{
  jsModuleLink(job.module)
  const done=resolved()
  for(let i=0;i<visited.length;i++){
   visited[i].hasInstantiation=true
   visited[i].instantiated=done
  }
  fulfill(result)
 },result)
 return result.promise
}

/** ModuleJob.run has distinct instantiate and module-evaluate awaits. */
function runJob(job:NodeJob):JsValue{
 const result=jsPromiseCapability()
 awaitStep(instantiate(job),()=>{
  const evaluation=jsModuleEvaluation(job.module)
  awaitStep(evaluation,()=>{fulfill(result)},result)
 },result)
 return result.promise
}

/** The no-subscriber loader import callback awaits getJob and run, then
 * returns the actual namespace (including thenable assimilation). */
function importCallback(module:JsModule):JsValue{
 const result=jsPromiseCapability()
 const selected:JobResult={jobs:[]}
 awaitStep(getJob(module,selected),()=>{
  const job=selected.jobs[0]
  awaitStep(runJob(job),()=>{returnPromise(result,jsModuleGetNamespace(job.module))},result)
 },result)
 return result.promise
}

/** Loader.import and utils.importModuleDynamicallyCallback both return
 * another promise from an async function: real resolver adoption, not await. */
export function jsNodeDefaultImport(module:JsModule,request:JsImportRequest,payload:PromiseCapability):void{
 requireDefaultNodeHooks()
 if(request.attributes.length!==0){jsFault('t2p: Node import attributes need provider format validation');return}
 if(jsHasProperty({kind:'object',value:objectPrototype},'then')){
  jsFault('t2p: Node module private promise transport needs the source prototype protocol')
  return
 }
 const loader=jsPromiseCapability()
 returnPromise(loader,importCallback(module))
 const callback=jsPromiseCapability()
 returnPromise(callback,loader.promise)
 // V8's returned ImportCall promise adopts the async callback result.
 returnPromise(payload,callback.promise)
}
