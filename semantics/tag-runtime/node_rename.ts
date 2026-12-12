'use t2 static'
import {type JsValue,jsUndefined,jsArg,jsCall,jsThrow,jsFault,jsFunctionWithArity,jsSourceCallable,jsAsyncFunction,jsObjectPrototype} from './core.ts'
import {jsPromiseCapability,jsPromiseThenIntrinsic,jsPromiseObserve} from './promise.ts'
import {hostProcessPlatform} from './host_process.ts'
import {hostFilesystemRename,hostFilesystemRenameSync,type HostFilesystemReply} from './host_filesystem.ts'
import {nodeFilesystemNamedPath,nodeFilesystemDestinationError,nodeFilesystemStart} from './node_filesystem_common.ts'
import {jsNodeFilesystemSubmit} from './node_filesystem_tasks.ts'
import {nodeRenameText,nodeRenameErrors} from './node_rename_metadata.ts'
function renameError(code:string,source:string,destination:string):JsValue {
 return nodeFilesystemDestinationError(nodeRenameErrors,code,source,destination,'rename')
}
function renameCall(self:JsValue,args:JsValue[]):JsValue {
 const result=jsPromiseCapability()
 try {
  const source=nodeFilesystemNamedPath(jsArg(args,0),'oldPath')
  const destination=nodeFilesystemNamedPath(jsArg(args,1),'newPath')
  nodeFilesystemStart()
  const native=jsPromiseCapability()
  const forwarded=jsPromiseThenIntrinsic(native.promise,jsUndefined(),jsFunctionWithArity('handleErrorFromBinding',1,(self:JsValue,args:JsValue[]):JsValue=>jsThrow(jsArg(args,0))))
  jsPromiseObserve(forwarded,result.resolve,result.reject)
  jsNodeFilesystemSubmit(hostFilesystemRename(source,destination),(reply:HostFilesystemReply):void=>{
   if(reply.code==='')jsCall(native.resolve,jsUndefined(),[jsUndefined()])
   else jsCall(native.reject,jsUndefined(),[renameError(reply.code,source,destination)])
  })
 }catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
 return result.promise
}
let renameValue:JsValue=jsUndefined()
export function jsNodeRenameBinding():JsValue {
 if(renameValue.kind==='undefined'){
  const value=jsSourceCallable('rename',2,nodeRenameText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>renameCall(self,args))
  const template=jsAsyncFunction('rename',2,renameCall)
  if(value.kind==='object'&&template.kind==='object')value.value.proto=jsObjectPrototype(template.value)
  renameValue=value
 }
 return renameValue
}

let syncValue:JsValue=jsUndefined()
export function jsNodeRenameSync(sourceText:string):JsValue {
 if(syncValue.kind==='undefined')syncValue=jsSourceCallable('renameSync',2,sourceText,true,true,
  (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
   const source=nodeFilesystemNamedPath(jsArg(args,0),'oldPath')
   const destination=nodeFilesystemNamedPath(jsArg(args,1),'newPath')
   if(hostProcessPlatform()!=='macos')return jsFault('t2p: renameSync requires the qualified Node errno provider')
   const reply=hostFilesystemRenameSync(source,destination)
   if(reply.code!=='')return jsThrow(renameError(reply.code,source,destination))
   return jsUndefined()
  })
 return syncValue
}
