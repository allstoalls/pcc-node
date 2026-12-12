'use t2 static'
// Electron 44.7.0 run as Node 24.21.0: the default import() path without
// customization hooks. ModuleLoader.getOrCreateModuleJob resolves, loads,
// translates and links synchronously (ModuleJobBase.syncLink creates every
// dependency job before the constructor returns), so the asynchronous stages
// are exactly importModuleDynamicallyCallback, ModuleLoader.import, its traced
// inner function, ModuleJob.run, #asyncInstantiate and
// addJobsToDependencyGraph over SafePromiseAllReturnVoid. Each continuation
// below is one of those original awaits or async returns. CommonJS roots use
// the createCJSModuleWrap synthetic module record, whose evaluation runs the
// CommonJS body through the existing loader.
import {requireDefaultNodeHooks} from './node_module_hooks.ts'
import {
 type JsValue, jsArg, jsCall, jsFault, jsFunctionWithArity, jsGet,
 jsHasProperty, objectPrototype,
} from './core.ts'
import {
 type PromiseCapability, jsPromiseAwait, jsPromiseCapability, jsPromiseThenIntrinsic,
} from './promise.ts'
import {type JsModule,jsModuleEvaluate,jsModuleEvaluation} from './module.ts'
import {jsCommonJsSyntheticRecord} from './commonjs_esm.ts'
import {jsModuleGetNamespace,jsModuleLink} from './module_exports.ts'
import {nodeDeployedFile,nodeLinkedImportRecord} from './node_module_location.ts'
import {nodePosixFileHref} from './node_file_url.ts'
import {nodeImportFileHref} from './node_file_location.ts'
import {type JsImportRequest} from './import.ts'

interface Node24Job {
 module: JsModule
 linked: Node24Job[]
 hasInstantiation: boolean
 instantiated: JsValue
}
interface Pending { count: number }
type Node24Step = () => void
const jobs:Node24Job[]=[]
const none:JsValue={kind:'undefined'}

function fulfill(capability:PromiseCapability):void{jsCall(capability.resolve,none,[none])}
function reject(capability:PromiseCapability,error:JsValue):void{jsCall(capability.reject,none,[error])}
function resolved():JsValue{const result=jsPromiseCapability();fulfill(result);return result.promise}
function returnPromise(capability:PromiseCapability,value:JsValue):void{jsCall(capability.resolve,none,[value])}
function onRejected(capability:PromiseCapability):JsValue{
 return jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{reject(capability,jsArg(args,0));return none})
}
function awaitStep(value:JsValue,step:Node24Step,capability:PromiseCapability):void{
 jsPromiseAwait(value,jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{
  try{step()}catch(error){reject(capability,error as JsValue)}
  return none
 }),onRejected(capability))
}

/** The load cache holds one job per module record. A job stores itself before
 * linking its requests, so a cyclic request receives the job being linked.
 * A record the program already linked and evaluated came from the entry
 * graph, whose instantiation left every job in it with a resolved promise. */
function jobFor(module:JsModule):Node24Job{
 for(let i=0;i<jobs.length;i++)if(jobs[i].module===module)return jobs[i]
 const warm=module.status===2 || module.status===3
 const job:Node24Job={module,linked:[],hasInstantiation:warm,instantiated:warm?resolved():none}
 jobs.push(job)
 const modules=module.dependencies()
 for(let i=0;i<modules.length;i++)job.linked.push(jobFor(modules[i]))
 return job
}

/** SafePromiseAllReturnVoid: the executor resolves at once for no input and
 * otherwise maps each job, then adds one then reaction to its promise. */
function allVoid(linked:Node24Job[],visited:Node24Job[]):JsValue{
 const result=jsPromiseCapability()
 const pending:Pending={count:linked.length}
 if(pending.count===0)fulfill(result)
 const yes=jsFunctionWithArity('',0,(self:JsValue,args:JsValue[]):JsValue=>{
  pending.count--
  if(pending.count===0)fulfill(result)
  return none
 })
 const no=onRejected(result)
 for(let i=0;i<linked.length;i++)jsPromiseThenIntrinsic(addGraph(linked[i],visited),yes,no)
 return result.promise
}

/** addJobsToDependencyGraph is an async arrow: a visited job returns at once;
 * otherwise its synchronous dependency list is walked and the async function
 * returns SafePromiseAllReturnVoid's promise (real resolver adoption). */
function addGraph(job:Node24Job,visited:Node24Job[]):JsValue{
 const result=jsPromiseCapability()
 for(let i=0;i<visited.length;i++)if(visited[i]===job){fulfill(result);return result.promise}
 visited.push(job)
 returnPromise(result,allVoid(job.linked,visited))
 return result.promise
}

/** #instantiate caches #asyncInstantiate's promise. Once the graph walk
 * settles, module.instantiate() links the whole graph and every job in it
 * gets the shared resolved promise. A failed instantiation stays cached on
 * the requested job only. */
function instantiate(job:Node24Job):JsValue{
 if(job.hasInstantiation)return job.instantiated
 const result=jsPromiseCapability()
 const visited:Node24Job[]=[]
 awaitStep(addGraph(job,visited),()=>{
  jsModuleLink(job.module)
  const done=resolved()
  for(let i=0;i<visited.length;i++){
   visited[i].hasInstantiation=true
   visited[i].instantiated=done
  }
  fulfill(result)
 },result)
 job.hasInstantiation=true
 job.instantiated=result.promise
 return result.promise
}

function commonJsGlobalLike(message:string):string{
 const names=['require','module','exports','__filename','__dirname']
 for(let i=0;i<names.length;i++)if(message===names[i]+' is not defined')return names[i]
 return ''
}

/** explainCommonJSGlobalLikeNotDefinedError rewrites a ReferenceError for
 * require, module, exports, __filename or __dirname, with advice that depends
 * on the importing package scope. That rewrite keeps a named boundary. */
function explain(error:JsValue):void{
 if(error.kind!=='object')return
 const name=jsGet(error,'name')
 if(name.kind!=='string' || name.value!=='ReferenceError')return
 const message=jsGet(error,'message')
 if(message.kind!=='string' || commonJsGlobalLike(message.value)==='')return
 jsFault('t2p: Node 24 CommonJS global-like ReferenceError advice needs the importing package scope')
}

/** ModuleJob.run awaits instantiation, then module.evaluate(). A source text
 * record returns its evaluation promise, rejected on failure. A synthetic
 * CommonJS record evaluated for the first time runs its evaluation steps
 * inside evaluate(): V8's SyntheticModule::Evaluate throws their exception
 * synchronously, so run() reaches its catch without awaiting, and otherwise
 * awaits the steps' resolved promise. */
function runJob(job:Node24Job):JsValue{
 const result=jsPromiseCapability()
 const failed=jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{
  const error=jsArg(args,0)
  try{explain(error)}catch(fault){reject(result,fault as JsValue);return none}
  reject(result,error)
  return none
 })
 awaitStep(instantiate(job),()=>{
  if(job.module.status===0 && jsCommonJsSyntheticRecord(job.module)){
   try{jsModuleEvaluate(job.module)}
   catch(error){jsCall(failed,none,[error as JsValue]);return}
   awaitStep(none,()=>{fulfill(result)},result)
   return
  }
  const evaluation=jsModuleEvaluation(job.module)
  jsPromiseAwait(evaluation,jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{fulfill(result);return none}),failed)
 },result)
 return result.promise
}

/** V8's ImportCall promise adopts importModuleDynamicallyCallback's result,
 * which returns ModuleLoader.import's promise, which returns the traced
 * inner function's promise (no tracing subscribers). The inner function
 * awaits the synchronously created job (an ordinary non-thenable object),
 * then run(), then returns the namespace with thenable assimilation. */
export function jsElectronNodeImport(module:JsModule,request:JsImportRequest,payload:PromiseCapability):void{
 requireDefaultNodeHooks()
 if(request.attributes.length!==0){jsFault('t2p: Node import attributes need provider format validation');return}
 if(jsHasProperty({kind:'object',value:objectPrototype},'then')){
  jsFault('t2p: Node module private job transport needs the source prototype protocol')
  return
 }
 const inner=jsPromiseCapability()
 const job=jobFor(module)
 awaitStep(none,()=>{
  awaitStep(runJob(job),()=>{returnPromise(inner,jsModuleGetNamespace(job.module))},inner)
 },inner)
 const loader=jsPromiseCapability()
 returnPromise(loader,inner.promise)
 const callback=jsPromiseCapability()
 returnPromise(callback,loader.promise)
 returnPromise(payload,callback.promise)
}

// Computed file imports use the defining source unit as referrer. Once the
// deployed URL selects a retained record, literal and computed imports share
// the same job, namespace and evaluation failure.
export function jsElectronNodeComputedImport(relative:string,request:JsImportRequest,payload:PromiseCapability):void {
 requireDefaultNodeHooks()
 const parent=nodeDeployedFile(relative)
 if(parent===''){jsFault('t2p: computed import needs the Node deployment root');return}
 const href=nodeImportFileHref(request.specifier,nodePosixFileHref(parent))
 if(href===''){jsFault('t2p: computed import needs its original package, builtin or non-file resolver: '+request.specifier);return}
 const records=nodeLinkedImportRecord(href)
 if(records.length===0){jsFault('t2p: computed file import needs a linked module record for '+href);return}
 jsElectronNodeImport(records[0],request,payload)
}
