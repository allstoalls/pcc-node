'use t2 static'
// Original fs/promises.rm. Option validation, the admission lstat and
// rimraf's lstat/unlink/rmdir steps are separate native requests in original
// order; workers receive only owned path bytes. Child traversal and timer
// retries are named boundaries until their native protocols are admitted.
import {type JsValue,jsUndefined,jsBoolean,jsNumber,jsArg,jsCall,jsGet,jsThrow,jsFault,jsIsArray,jsIsCallable,jsObjectNew,jsCopyDataProperties,defineData,jsFunctionWithArity,jsSourceCallable,jsAsyncFunction,jsObjectPrototype,jsTypeErrorClass,jsRangeErrorClass} from './core.ts'
import {type PromiseCapability,jsPromiseCapability,jsPromiseAwait} from './promise.ts'
import {jsNodeError,jsNodeReceived,jsNodeRangeReceived,jsNodeSystemError} from './node_errors.ts'
import {hostFilesystemLinkType,hostFilesystemUnlink,hostFilesystemRemoveDirectory,type HostFilesystemReply} from './host_filesystem.ts'
import {nodeFilesystemPath,nodeFilesystemErrorFrom,nodeFilesystemStart,nodeFilesystemHasAsar} from './node_filesystem_common.ts'
import {jsNodeFilesystemSubmit} from './node_filesystem_tasks.ts'
import {nodeRenameErrors} from './node_rename_metadata.ts'
import {nodeRmText,nodeRmDirectoryErrno} from './node_rm_metadata.ts'
export interface RmOptions {readonly recursive:boolean;readonly force:boolean;readonly retryDelay:number;readonly maxRetries:number}
// rimraf state: the selected options and the Promise its final callback settles.
interface RmState {readonly path:string;readonly options:RmOptions;readonly done:PromiseCapability}
function resolve(cap:PromiseCapability,value:JsValue):void {jsCall(cap.resolve,jsUndefined(),[value])}
function reject(cap:PromiseCapability,value:JsValue):void {jsCall(cap.reject,jsUndefined(),[value])}
function callback(body:(value:JsValue)=>JsValue):JsValue {return jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>body(jsArg(args,0)))}
function defaults():RmOptions {return {recursive:false,force:false,retryDelay:100,maxRetries:0}}
function propertyType(name:string,expected:string,value:JsValue):void {
 jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "${name}" property must be of type ${expected}. Received ${jsNodeReceived(value)}`))
}
function booleanOption(value:JsValue,name:string):boolean {
 if(value.kind!=='boolean'){propertyType(name,'boolean',value);return false}
 return value.value
}
// internal/validators validateInt32/validateUint32 with a zero minimum: no
// numeric coercion, and the integer check precedes the inclusive range.
function integerOption(value:JsValue,name:string,maximum:number):number {
 if(value.kind!=='number'){propertyType(name,'number',value);return 0}
 const n=value.value
 if(n!==n||n===1/0||n===-1/0||n%1!==0){
  jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE',`The value of "${name}" is out of range. It must be an integer. Received ${jsNodeRangeReceived(n)}`));return 0
 }
 if(n<0||n>maximum){
  jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE',`The value of "${name}" is out of range. It must be >= 0 && <= ${maximum}. Received ${jsNodeRangeReceived(n)}`));return 0
 }
 return n
}
// validateRmdirOptions(options, defaultRmOptions) followed by options.force.
// A supplied object is observed once through {...defaults, ...options}.
export function nodeRmOptions(value:JsValue):RmOptions {
 if(value.kind==='undefined')return defaults()
 if(value.kind!=='object'||jsIsArray(value)||jsIsCallable(value)){
  jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "options" argument must be of type object. Received ${jsNodeReceived(value)}`))
  return defaults()
 }
 const merged=jsObjectNew()
 if(merged.kind!=='object'){jsFault('t2p: rm option storage unavailable');return defaults()}
 defineData(merged.value,'recursive',jsBoolean(false),true,true,true);defineData(merged.value,'force',jsBoolean(false),true,true,true)
 defineData(merged.value,'retryDelay',jsNumber(100),true,true,true);defineData(merged.value,'maxRetries',jsNumber(0),true,true,true)
 jsCopyDataProperties(merged,value)
 const recursive=booleanOption(jsGet(merged,'recursive'),'options.recursive')
 const retryDelay=integerOption(jsGet(merged,'retryDelay'),'options.retryDelay',2147483647)
 const maxRetries=integerOption(jsGet(merged,'maxRetries'),'options.maxRetries',4294967295)
 const force=booleanOption(jsGet(merged,'force'),'options.force')
 return {recursive,force,retryDelay,maxRetries}
}
function hostError(code:string,syscall:string,path:string):JsValue {return nodeFilesystemErrorFrom(nodeRenameErrors,code,path,syscall,true)}
function retryable(code:string):boolean {return code==='EBUSY'||code==='EMFILE'||code==='ENFILE'||code==='ENOTEMPTY'||code==='EPERM'}
function notEmpty(code:string):boolean {return code==='ENOTEMPTY'||code==='EEXIST'||code==='EPERM'}
// rimraf's callback: an empty code is callback(null); ENOENT is already gone.
function finish(state:RmState,code:string,syscall:string):void {
 if(code!==''){
  if(retryable(code)&&state.options.maxRetries>0){jsFault('t2p: rm retry scheduling requires the original Node timer protocol');return}
  if(code!=='ENOENT'){reject(state.done,hostError(code,syscall,state.path));return}
 }
 resolve(state.done,jsUndefined())
}
// _rmdir: ENOTDIR reports the original error, which is absent after lstat.
function removeDirectory(state:RmState,originalCode:string,originalSyscall:string):void {
 jsNodeFilesystemSubmit(hostFilesystemRemoveDirectory(state.path),(reply:HostFilesystemReply):void=>{
  if(reply.code!==''){
   if(notEmpty(reply.code)){jsFault('t2p: rm directory traversal requires the original readdir protocol');return}
   if(reply.code==='ENOTDIR'){finish(state,originalCode,originalSyscall);return}
  }
  finish(state,reply.code,'rmdir')
 })
}
function unlink(state:RmState):void {
 jsNodeFilesystemSubmit(hostFilesystemUnlink(state.path),(reply:HostFilesystemReply):void=>{
  if(reply.code==='EISDIR'||reply.code==='EPERM'){removeDirectory(state,reply.code,'unlink');return}
  finish(state,reply.code,'unlink')
 })
}
// rimrafPromises: one Promise settled by rimraf's final callback.
function rimraf(path:string,options:RmOptions):JsValue {
 const state:RmState={path,options,done:jsPromiseCapability()}
 jsNodeFilesystemSubmit(hostFilesystemLinkType(path),(reply:HostFilesystemReply):void=>{
  if(reply.code!==''){
   if(reply.code==='ENOENT'){finish(state,'','');return}
   unlink(state);return
  }
  if(reply.count===1){removeDirectory(state,'','');return}
  unlink(state)
 })
 return state.done.promise
}
// promisify(validateRmOptions): validation exceptions reject the awaited
// Promise; the lstat admits a missing path only under force.
function validate(path:string,value:JsValue,validated:PromiseCapability,electron:boolean):RmOptions {
 const options=nodeRmOptions(value)
 // Under Electron run as Node, validateRmOptions and rimraf call ASAR's fs.lstat.
 if(electron&&nodeFilesystemHasAsar(path)){jsFault('t2p: original Electron ASAR rm is not admitted');return options}
 nodeFilesystemStart()
 jsNodeFilesystemSubmit(hostFilesystemLinkType(path),(reply:HostFilesystemReply):void=>{
  if(reply.code!==''){
   if(options.force&&reply.code==='ENOENT')resolve(validated,jsUndefined())
   else reject(validated,hostError(reply.code,'lstat',path))
   return
  }
  if(reply.count===1&&!options.recursive){
   reject(validated,jsNodeSystemError('ERR_FS_EISDIR','Path is a directory','EISDIR','is a directory',path,'rm',nodeRmDirectoryErrno));return
  }
  resolve(validated,jsUndefined())
 })
 return options
}
function rmCall(self:JsValue,args:JsValue[]):JsValue {return rmFrom(args,false)}
function electronRmCall(self:JsValue,args:JsValue[]):JsValue {return rmFrom(args,true)}
function rmFrom(args:JsValue[],electron:boolean):JsValue {
 const result=jsPromiseCapability()
 try {
  const path=nodeFilesystemPath(jsArg(args,0))
  const validated=jsPromiseCapability()
  let options=defaults()
  try {options=validate(path,jsArg(args,1),validated,electron)}
  catch(error){reject(validated,error as JsValue)}
  const accepted=options
  jsPromiseAwait(validated.promise,
   callback((ignored:JsValue):JsValue=>{resolve(result,rimraf(path,accepted));return jsUndefined()}),
   callback((error:JsValue):JsValue=>{reject(result,error);return jsUndefined()}))
 }catch(error){reject(result,error as JsValue)}
 return result.promise
}
let rmValue:JsValue=jsUndefined()
export function jsNodeRmBinding():JsValue {
 if(rmValue.kind==='undefined'){
  const value=jsSourceCallable('rm',2,nodeRmText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>rmCall(self,args))
  const template=jsAsyncFunction('rm',2,rmCall)
  if(value.kind==='object'&&template.kind==='object')value.value.proto=jsObjectPrototype(template.value)
  rmValue=value
 }
 return rmValue
}
let electronRmValue:JsValue=jsUndefined()
/** Electron 44.7.0 run as Node: Node 24.21's rm, whose lstat calls go through ASAR's fs.lstat. */
export function jsElectronNodeRmBinding():JsValue {
 if(electronRmValue.kind==='undefined'){
  const value=jsSourceCallable('rm',2,nodeRmText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>electronRmCall(self,args))
  const template=jsAsyncFunction('rm',2,electronRmCall)
  if(value.kind==='object'&&template.kind==='object')value.value.proto=jsObjectPrototype(template.value)
  electronRmValue=value
 }
 return electronRmValue
}
