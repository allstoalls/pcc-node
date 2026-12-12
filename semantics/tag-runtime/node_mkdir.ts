'use t2 static'
// Node MKDirpAsync path stack. Native workers own only individual path requests;
// source continuations retain the pending children and first-created spelling.
import {type JsValue,jsUndefined,jsString,jsBoolean,jsNumber,jsArg,jsCall,jsGet,jsThrow,jsFunctionWithArity,jsSourceCallable,jsAsyncFunction,jsObjectPrototype,jsTypeErrorClass} from './core.ts'
import {type PromiseCapability,jsPromiseCapability,jsPromiseThenIntrinsic,jsPromiseAwait} from './promise.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {hostFilesystemMkdir,hostFilesystemPathType,type HostFilesystemReply} from './host_filesystem.ts'
import {nodeFilesystemPath,nodeFilesystemErrorFrom,nodeFilesystemStart} from './node_filesystem_common.ts'
import {nodeFilesystemMode} from './node_fs_options.ts'
import {jsNodeFilesystemSubmit} from './node_filesystem_tasks.ts'
import {nodeRenameErrors} from './node_rename_metadata.ts'
import {nodeMkdirText} from './node_mkdir_metadata.ts'
declare function utf16UnitsIntrinsic(text:string):number[]
declare function utf16StringIntrinsic(units:number[],low:number,high:number):string
interface State {readonly paths:string[];readonly mode:number;readonly recursive:boolean;readonly done:PromiseCapability;first:JsValue}
function callback(body:(value:JsValue)=>JsValue):JsValue {return jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>body(jsArg(args,0)))}
function finish(state:State,code:string,path:string):void {
 if(code==='')jsCall(state.done.resolve,jsUndefined(),[state.recursive?state.first:jsUndefined()])
 else jsCall(state.done.reject,jsUndefined(),[nodeFilesystemErrorFrom(nodeRenameErrors,code,path,'mkdir',true)])
}
// C++ substr(0, find_last_of('/')), not path.dirname or normalization.
export function nodeMkdirParent(path:string):string {
 const units=utf16UnitsIntrinsic(path)
 for(let i=units.length-1;i>=0;i--)if(units[i]===47)return utf16StringIntrinsic(units,0,i)
 return path
}
function inspect(state:State,path:string,original:string):void {
 jsNodeFilesystemSubmit(hostFilesystemPathType(path),(reply:HostFilesystemReply):void=>{
  if(original==='EEXIST'&&state.paths.length!==0){
   if(reply.code===''&&reply.count===1){next(state);return}
   finish(state,'ENOTDIR',path);return
  }
  if(reply.code!==''){finish(state,reply.code,path);return}
  finish(state,reply.count===1?'':'EEXIST',path)
 })
}
function next(state:State):void {
 if(state.paths.length===0){finish(state,'','');return}
 const path=state.paths[state.paths.length-1]
 state.paths.pop()
 jsNodeFilesystemSubmit(hostFilesystemMkdir(path,state.mode),(reply:HostFilesystemReply):void=>{
  if(!state.recursive){finish(state,reply.code,path);return}
  if(reply.code===''){
   if(state.first.kind==='undefined')state.first=jsString(path)
   next(state);return
  }
  if(reply.code==='EACCES'||reply.code==='ENOSPC'||reply.code==='ENOTDIR'||reply.code==='EPERM'){finish(state,reply.code,path);return}
  if(reply.code==='ENOENT'){
   const ancestor=nodeMkdirParent(path)
   if(ancestor!==path){state.paths.push(path);state.paths.push(ancestor);next(state);return}
   if(state.paths.length===0){inspect(state,path,'EEXIST');return}
   next(state);return
  }
  inspect(state,path,reply.code)
 })
}
function mkdirCall(self:JsValue,args:JsValue[]):JsValue {
 const result=jsPromiseCapability()
 try {
  const options=jsArg(args,1)
  let recursive=jsUndefined(),mode=jsUndefined()
  if(options.kind==='number'||options.kind==='string')mode=options
  else if(options.kind!=='undefined'&&options.kind!=='null'){
   // Destructuring observes inherited getters in source order, before path validation.
   recursive=jsGet(options,'recursive');mode=jsGet(options,'mode')
  }
  if(recursive.kind==='undefined')recursive=jsBoolean(false)
  if(mode.kind==='undefined')mode=jsNumber(511)
  const path=nodeFilesystemPath(jsArg(args,0))
  if(recursive.kind!=='boolean'){
   jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "options.recursive" property must be of type boolean. Received ${jsNodeReceived(recursive)}`));return result.promise
  }
  const permissions=nodeFilesystemMode(mode,511)
  nodeFilesystemStart()
  const native=jsPromiseCapability()
  const forwarded=jsPromiseThenIntrinsic(native.promise,jsUndefined(),callback((error:JsValue):JsValue=>jsThrow(error)))
  jsPromiseAwait(forwarded,callback((value:JsValue):JsValue=>jsCall(result.resolve,jsUndefined(),[value])),callback((error:JsValue):JsValue=>jsCall(result.reject,jsUndefined(),[error])))
  next({paths:[path],mode:permissions,recursive:recursive.value,done:native,first:jsUndefined()})
 }catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
 return result.promise
}
let mkdirValue:JsValue=jsUndefined()
export function jsNodeMkdirBinding():JsValue {
 if(mkdirValue.kind==='undefined'){
  const value=jsSourceCallable('mkdir',2,nodeMkdirText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>mkdirCall(self,args))
  const template=jsAsyncFunction('mkdir',2,mkdirCall)
  if(value.kind==='object'&&template.kind==='object')value.value.proto=jsObjectPrototype(template.value)
  mkdirValue=value
 }
 return mkdirValue
}
