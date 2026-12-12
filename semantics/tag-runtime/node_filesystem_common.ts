'use t2 static'
import {type JsValue,jsFault,jsThrow,jsTypeErrorClass,jsErrorClass,jsErrorNew,defineData,jsString,jsNumber,jsUndefined,jsFunctionWithArity,jsCall,jsGet,jsArg,jsSourceAsyncFunction} from './core.ts'
import {type PromiseCapability,jsPromiseCapability,jsPromiseThenIntrinsic,jsPromiseObserve} from './promise.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {type NodeFilesystemErrorRow,nodeFilesystemErrors} from './node_filesystem_metadata.ts'
import {hostProcessPlatform} from './host_process.ts'
import {jsNodeFilesystemConfigure} from './node_filesystem_tasks.ts'
import {jsInstallNodeSession} from './node_session.ts'
declare function utf16UnitsIntrinsic(text:string):number[]
export function nodeFilesystemPath(value:JsValue):string {return nodeFilesystemNamedPath(value,'path')}
export function nodeFilesystemNamedPath(value:JsValue,name:string):string {
 if(value.kind!=='string'){
  if(value.kind==='object'){jsFault('t2p: Node filesystem Buffer/URL/object path protocol is not admitted');return ''}
  jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "${name}" argument must be of type string or an instance of Buffer or URL. Received ${jsNodeReceived(value)}`));return ''
 }
 const u=utf16UnitsIntrinsic(value.value)
 for(let i=0;i<u.length;i++)if(u[i]===0)jsFault('t2p: Node filesystem null-byte path diagnostic requires source inspect')
 return value.value
}
export function nodeFilesystemError(code:string,path:string,syscall:string,hasPath:boolean):JsValue {
 return nodeFilesystemErrorFrom(nodeFilesystemErrors,code,path,syscall,hasPath)
}
export function nodeFilesystemErrorFrom(catalog:NodeFilesystemErrorRow[],code:string,path:string,syscall:string,hasPath:boolean):JsValue {
 for(let i=0;i<catalog.length;i++){
  const row=catalog[i];if(row.code!==code)continue
  const message=`${row.code}: ${row.message}, ${syscall}`+(hasPath?` '${path}'`:'')
  const error=jsErrorNew(jsErrorClass(),message)
  if(error.kind!=='object')return jsFault('t2p: filesystem Error storage unavailable')
  defineData(error.value,'errno',jsNumber(row.errno),true,true,true);defineData(error.value,'code',jsString(row.code),true,true,true)
  defineData(error.value,'syscall',jsString(syscall),true,true,true)
  if(hasPath)defineData(error.value,'path',jsString(path),true,true,true)
  return error
 }
 return jsFault('t2p: filesystem error classification is outside the selected Node provider')
}
export function nodeFilesystemDestinationError(catalog:NodeFilesystemErrorRow[],code:string,source:string,destination:string,syscall:string):JsValue {
 const error=nodeFilesystemErrorFrom(catalog,code,source,syscall,true)
 const message=jsGet(error,'message')
 if(error.kind!=='object'||message.kind!=='string')return jsFault('t2p: filesystem error storage unavailable')
 defineData(error.value,'message',jsString(`${message.value} -> '${destination}'`),false,true,true)
 defineData(error.value,'dest',jsString(destination),true,true,true)
 return error
}
// Node's async wrapper awaits PromisePrototypeThen(binding(...), undefined, handleErrorFromBinding).
// Argument errors reject the outer promise directly. Native errors travel through both reactions.
export function nodeFilesystemAsyncFunction(name:string,arity:number,source:string,submit:(args:JsValue[],native:PromiseCapability)=>void):JsValue {
 return jsSourceAsyncFunction(name,arity,source,(self:JsValue,args:JsValue[]):JsValue=>{
  const result=jsPromiseCapability()
  try {
   const native=jsPromiseCapability()
   submit(args,native)
   const forwarded=jsPromiseThenIntrinsic(native.promise,jsUndefined(),jsFunctionWithArity('handleErrorFromBinding',1,(self:JsValue,args:JsValue[]):JsValue=>jsThrow(jsArg(args,0))))
   jsPromiseObserve(forwarded,result.resolve,result.reject)
  }catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
  return result.promise
 })
}
export function nodeFilesystemStart():void {
 if(hostProcessPlatform()!=='macos')jsFault('t2p: Node filesystem error provider is not qualified on this platform')
 jsNodeFilesystemConfigure();jsInstallNodeSession()
}
// Electron first searches for /.asar/i and then checks complete components.
// An unpacked asset directory such as app.asar.unpacked takes the ordinary
// filesystem path. A candidate archive component still needs its owner.
export function nodeFilesystemHasAsar(path:string):boolean {
 const units=utf16UnitsIntrinsic(path)
 for(let i=0;i+4<units.length;i++){
  if(units[i]===46 && (units[i+1]===65||units[i+1]===97) && (units[i+2]===83||units[i+2]===115) &&
     (units[i+3]===65||units[i+3]===97) && (units[i+4]===82||units[i+4]===114) &&
     (i+5===units.length||units[i+5]===47))return true
 }
 return false
}
