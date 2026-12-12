'use t2 static'
// The synchronous MKDirp error policy is distinct from MKDirpAsync: failures
// report the original input, and failed ancestor stat keeps its actual error.
import {type JsValue,jsUndefined,jsString,jsArg,jsGet,jsTruthy,jsThrow,jsTypeErrorClass,jsFault} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {nodeFilesystemNamedMode} from './node_fs_options.ts'
import {nodeFilesystemPath,nodeFilesystemErrorFrom} from './node_filesystem_common.ts'
import {hostFilesystemMkdirSync,hostFilesystemPathTypeSync} from './host_filesystem.ts'
import {hostProcessPlatform} from './host_process.ts'
import {nodeMkdirParent} from './node_mkdir.ts'
import {nodeRenameErrors} from './node_rename_metadata.ts'
function failure(code:string,path:string):JsValue {return jsThrow(nodeFilesystemErrorFrom(nodeRenameErrors,code,path,'mkdir',true))}
export function nodeMkdirSyncCall(args:JsValue[]):JsValue {
 const options=jsArg(args,1)
 let mode=511,recursive=false
 if(options.kind==='number'||options.kind==='string')mode=nodeFilesystemNamedMode(options,jsUndefined(),'mode')
 else if(jsTruthy(options)){
  if(jsGet(options,'recursive').kind!=='undefined'){
   const value=jsGet(options,'recursive')
   if(value.kind!=='boolean')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "options.recursive" property must be of type boolean. Received ${jsNodeReceived(value)}`))
   recursive=value.value
  }
  if(jsGet(options,'mode').kind!=='undefined')mode=nodeFilesystemNamedMode(jsGet(options,'mode'),jsUndefined(),'options.mode')
 }
 const original=nodeFilesystemPath(jsArg(args,0))
 if(hostProcessPlatform()!=='macos')return jsFault('t2p: mkdirSync requires its qualified executing-platform profile')
 if(!recursive){const reply=hostFilesystemMkdirSync(original,mode);if(reply.code!=='')return failure(reply.code,original);return jsUndefined()}
 const paths:string[]=[original]
 let first=jsUndefined()
 while(paths.length!==0){
  const path=paths[paths.length-1];paths.pop()
  const reply=hostFilesystemMkdirSync(path,mode)
  if(reply.code===''){if(first.kind==='undefined')first=jsString(path);continue}
  let code=reply.code
  if(code==='EACCES'||code==='ENOSPC'||code==='ENOTDIR'||code==='EPERM')return failure(code,original)
  if(code==='ENOENT'){
   const parent=nodeMkdirParent(path)
   if(parent!==path){paths.push(path);paths.push(parent);continue}
   if(paths.length!==0)continue
   code='EEXIST'
  }
  const stats=hostFilesystemPathTypeSync(path)
  if(stats.code!=='')return failure(stats.code,original)
  if(stats.count!==1)return failure(code==='EEXIST'&&paths.length!==0?'ENOTDIR':'EEXIST',original)
 }
 return first
}
