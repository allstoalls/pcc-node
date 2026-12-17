'use t2 static'
import {jsNodeMkdirBinding} from './node_mkdir.ts'
import {jsNodeRenameBinding} from './node_rename.ts'
import {jsNodeStatBinding,jsElectronNodeStatBinding,jsElectronNodeLstatBinding} from './node_stat.ts'
import {jsElectronNodeReaddirBinding} from './node_readdir.ts'
import {jsElectronNodeOpendirBinding} from './node_opendir.ts'
import {jsElectronNodeRealpathBinding} from './node_realpath_promises.ts'
import {jsNodeRmBinding,jsElectronNodeRmBinding} from './node_rm.ts'
import {jsNodeFileApiCall} from './node_fileapi.ts'
import {nodeReadFileText,nodeWriteFileText,electronReadFileText} from './node_fileapi_metadata.ts'
import {type JsValue,jsUndefined,jsString,objectPrototype,jsNumber,jsArg,jsCall,jsGet,jsFault,jsThrow,jsErrorClass,jsTypeErrorClass,jsRangeErrorClass,jsErrorNew,defineData,jsSourceCallable,jsFunctionWithArity,jsAsyncFunction,jsObjectPrototype,jsToString} from './core.ts'
import { jsNodeError,jsNodeNativeError,jsNodeReceived } from './node_errors.ts'
import { jsPromiseCapability,jsPromiseThenIntrinsic,jsPromiseObserve } from './promise.ts'
import { hostFilesystemAccess,type HostFilesystemReply } from './host_filesystem.ts'
import { hostProcessPlatform } from './host_process.ts'
import { jsInstallNodeSession } from './node_session.ts'
import { jsNodeFilesystemConfigure,jsNodeFilesystemSubmit } from './node_filesystem_tasks.ts'
import { nodeFilesystemAccessText,electronFilesystemAccessText,nodeFilesystemErrors } from './node_filesystem_metadata.ts'
import {nodeFilesystemPath,nodeFilesystemError,nodeFilesystemStart,nodeFilesystemHasAsar} from './node_filesystem_common.ts'
import {newObject,jsNull,jsObjectValue} from './core.ts'
import {node24FilesystemConstants,node24FilesystemConstantsExtensible} from './node24_fs_constants_metadata.ts'
import {type NodeFilesystemConstant,nodeFilesystemConstants,nodeFilesystemConstantsExtensible} from './node_fs_constants_metadata.ts'
import {jsNodeMkdtemp} from './node_staging.ts'
import {nodeMkdtempPromisesText} from './node_fs_sync_metadata.ts'
import {jsElectronNodeOpenBinding,jsElectronNodeLinkPromises,jsElectronNodeChmodPromises,jsElectronNodeUnlinkPromises,jsElectronNodeTruncatePromises} from './node_file_handle.ts'
import {jsElectronNodeReadlinkPromises,jsElectronNodeSymlinkPromises} from './node_fs_sync.ts'

let constantsValue:JsValue=jsUndefined()
/** One native-style constant object, shared by every admitted module spelling.
 * Existing entries are readonly; the object itself retains native extensibility. */
export function jsNodeFilesystemConstants():JsValue {
 if(constantsValue.kind==='undefined')constantsValue=makeConstants(nodeFilesystemConstants,nodeFilesystemConstantsExtensible)
 return constantsValue
}
let electronConstantsValue:JsValue=jsUndefined()
function makeConstants(rows:NodeFilesystemConstant[],extensible:boolean):JsValue {
 if(hostProcessPlatform()!=='macos')return jsFault('t2p: filesystem constants require their qualified executing-platform profile')
 const object=newObject(jsNull(),{kind:'ordinary'})
 for(let i=0;i<rows.length;i++){
  const row=rows[i]
  defineData(object,row.key,jsNumber(row.value),row.enumerable,row.writable,row.configurable)
 }
 object.extensible=extensible
 return jsObjectValue(object)
}
// binding.access validates mode in C++ after getValidatedPath(path).
export function nodeFilesystemAccessMode(value:JsValue):number {
  if(value.kind==='undefined'||value.kind==='null')return 0
  if(value.kind!=='number'){
    jsThrow(jsNodeNativeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','mode must be int32 or null/undefined'));return 0
  }
  const n=value.value
  if(n!==n||n===1/0||n===-1/0){jsThrow(jsNodeNativeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE','mode is out of range'));return 0}
  const m=n-n%1
  if(m<0||m>7){jsThrow(jsNodeNativeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE','mode is out of range: >= 0 && <= 7'));return 0}
  return m
}
function accessCall(self:JsValue,args:JsValue[]):JsValue {
  const result=jsPromiseCapability()
  try {
    const path=nodeFilesystemPath(jsArg(args,0)),mode=nodeFilesystemAccessMode(jsArg(args,1))
    nodeFilesystemStart()
    const native=jsPromiseCapability()
    const forwarded=jsPromiseThenIntrinsic(native.promise,jsUndefined(),jsFunctionWithArity('handleErrorFromBinding',1,(self:JsValue,args:JsValue[]):JsValue=>jsThrow(jsArg(args,0))))
    jsPromiseObserve(forwarded,result.resolve,result.reject)
    jsNodeFilesystemSubmit(hostFilesystemAccess(path,mode),(reply:HostFilesystemReply):void=>{
      if(reply.code==='')jsCall(native.resolve,jsUndefined(),[jsUndefined()])
      else jsCall(native.reject,jsUndefined(),[nodeFilesystemError(reply.code,path,'access',true)])
    })
  }catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
  return result.promise
}
let readValue:JsValue=jsUndefined()
let writeValue:JsValue=jsUndefined()
let electronReadValue:JsValue=jsUndefined()
let electronWriteValue:JsValue=jsUndefined()
function fileApiValue(writing:boolean,electron:boolean):JsValue {
 const name=writing?'writeFile':'readFile'
 const call=(self:JsValue,args:JsValue[]):JsValue=>{
  const path=jsArg(args,0)
  if(electron&&path.kind==='string'&&nodeFilesystemHasAsar(path.value))return jsFault('t2p: original Electron ASAR writeFile is not admitted')
  const opts=jsArg(args,1)
  if(!writing&&!electron&&(opts.kind==='undefined'||opts.kind==='null'))return jsFault('t2p: binary readFile needs the qualified Electron Buffer provider')
  return jsNodeFileApiCall(writing,args)
 }
 const value=jsSourceCallable(name,writing?3:2,writing?nodeWriteFileText:nodeReadFileText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>call(self,args))
 const template=jsAsyncFunction(name,writing?3:2,call)
 if(value.kind==='object'&&template.kind==='object')value.value.proto=jsObjectPrototype(template.value)
 return value
}
let accessValue:JsValue=jsUndefined()
let electronAccessValue:JsValue=jsUndefined()
export function jsNodeFilesystemBinding(name:string):JsValue {
  if(name==='mkdir')return jsNodeMkdirBinding()
  if(name==='rename')return jsNodeRenameBinding()
  if(name==='stat')return jsNodeStatBinding()
  if(name==='rm')return jsNodeRmBinding()
  if(name==='constants')return jsNodeFilesystemConstants()
  if(name==='readFile'){if(readValue.kind==='undefined')readValue=fileApiValue(false,false);return readValue}
  if(name==='writeFile'){if(writeValue.kind==='undefined')writeValue=fileApiValue(true,false);return writeValue}
  if(name!=='access')return jsFault(`t2p: node:fs/promises.${name} is not translated yet`)
  if(accessValue.kind==='undefined'){
    const value=jsSourceCallable('access',1,nodeFilesystemAccessText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>accessCall(self,args))
    const prototypeTemplate=jsAsyncFunction('access',1,accessCall)
    if(value.kind==='object'&&prototypeTemplate.kind==='object')value.value.proto=jsObjectPrototype(prototypeTemplate.value)
    accessValue=value
  }
  return accessValue
}
// Electron 44.7.0 run as Node 24.21.0 (the Harness backend): the same Node 24
// builtins and ASAR wrappers as the Electron main process, in a plain Node
// environment. stat is ASAR's util.promisify(fs.stat).
export function jsElectronNodeFilesystemBinding(name:string):JsValue {
  if(name==='constants'){
    if(electronConstantsValue.kind==='undefined')electronConstantsValue=makeConstants(node24FilesystemConstants,node24FilesystemConstantsExtensible)
    return electronConstantsValue
  }
  if(name==='stat')return jsElectronNodeStatBinding()
  if(name==='readlink')return jsElectronNodeReadlinkPromises()
  if(name==='symlink')return jsElectronNodeSymlinkPromises()
  if(name==='mkdtemp')return jsNodeMkdtemp(nodeMkdtempPromisesText)
  if(name==='readdir')return jsElectronNodeReaddirBinding()
  if(name==='lstat')return jsElectronNodeLstatBinding()
  if(name==='opendir')return jsElectronNodeOpendirBinding()
  if(name==='realpath')return jsElectronNodeRealpathBinding()
  if(name==='open')return jsElectronNodeOpenBinding()
  if(name==='link')return jsElectronNodeLinkPromises()
  if(name==='chmod')return jsElectronNodeChmodPromises()
  if(name==='unlink')return jsElectronNodeUnlinkPromises()
  if(name==='truncate')return jsElectronNodeTruncatePromises()
  // Electron leaves fs.promises.rename and rm as Node 24.21's async functions.
  if(name==='rename')return jsNodeRenameBinding()
  if(name==='rm')return jsElectronNodeRmBinding()
  if(name==='mkdir'||name==='readFile'||name==='writeFile'||name==='access')return jsElectronFilesystemBinding(name)
  return jsFault(`t2p: Electron run-as-Node fs/promises.${name} is not translated yet`)
}
// Exact property order of native-electron-node-fs-promises-default-v1.
// Opaque properties keep their presence and flags until their value is bound.
const promisesDefaultKeys:string[]=[
 'access','copyFile','cp','glob','open','opendir','rename','truncate','rm','rmdir','mkdir',
 'readdir','readlink','symlink','lstat','stat','statfs','link','unlink','chmod','lchmod','lchown',
 'chown','utimes','lutimes','realpath','mkdtemp','mkdtempDisposable','writeFile','appendFile',
 'readFile','watch','constants'
]
let promisesDefault:JsValue=jsUndefined()
export function jsElectronNodeFilesystemDefault():JsValue {
 if(promisesDefault.kind==='undefined'){
  const object=newObject(jsObjectValue(objectPrototype),{kind:'ordinary'})
  const empty=jsUndefined()
  for(let i=0;i<promisesDefaultKeys.length;i++){
   const key=promisesDefaultKeys[i]
   if(key==='mkdir'||key==='readFile'||key==='writeFile'||key==='rename'){
    defineData(object,key,jsElectronNodeFilesystemBinding(key),true,true,true)
   }else{
    object.props.push({key:jsString(key),value:empty,getter:empty,setter:empty,
     accessor:false,enumerable:true,writable:true,configurable:true,unimplemented:'node:fs/promises.'+key})
   }
  }
  promisesDefault=jsObjectValue(object)
 }
 return promisesDefault
}
export function jsElectronFilesystemBinding(name:string):JsValue {
  if(name==='mkdir')return jsNodeMkdirBinding()
  if(name==='writeFile'){if(electronWriteValue.kind==='undefined')electronWriteValue=fileApiValue(true,true);return electronWriteValue}
  if(name==='readFile'){
   if(electronReadValue.kind==='undefined')electronReadValue=jsSourceCallable('',2,electronReadFileText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
    const path=jsArg(args,0)
    if(path.kind==='string'&&nodeFilesystemHasAsar(path.value))return jsFault('t2p: original Electron ASAR readFile is not admitted')
    if(path.kind==='object')return jsFault('t2p: original Electron ASAR Buffer/URL path is not admitted')
    return jsNodeFileApiCall(false,args)
   })
   return electronReadValue
  }
  if(name!=='access')return jsFault(`t2p: Electron fs/promises.${name} is not translated yet`)
  if(electronAccessValue.kind==='undefined')electronAccessValue=jsSourceCallable('',2,electronFilesystemAccessText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
    const path=jsArg(args,0)
    if(path.kind==='string'&&nodeFilesystemHasAsar(path.value))return jsFault('t2p: original Electron ASAR path selection is not admitted')
    if(path.kind==='object')return jsFault('t2p: Electron ASAR Buffer/URL path selection is not admitted')
    return accessCall(self,args)
  })
  return electronAccessValue
}
