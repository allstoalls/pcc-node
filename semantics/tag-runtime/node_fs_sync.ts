'use t2 static'
// Original Node22 synchronous fs entry points used by reservation code:
// openSync with an exclusive create, closeSync and rmSync. Each call runs its
// native operations directly on the caller thread; no session, worker or
// Promise is involved. A source descriptor is a small integer owned by this
// table, not an operating-system descriptor number. The selected Electron main
// carries Node24 builtins behind its ASAR wrappers and is bound separately
// below: only its rmSync is a different algorithm.
import {jsNodeReaddirSyncBinding} from './node_readdir.ts'
import {jsElectronNodeWatchBinding} from './node_watch_boundary.ts'
import {jsHostObject,jsObjectValue,newObject,jsNull,objectPrototype,type JsValue,jsUndefined,jsBoolean,jsNumber,jsToString,jsArg,jsThrow,jsFault,jsSourceCallable,jsCall,jsTypeErrorClass,jsRangeErrorClass,jsErrorClass,jsErrorNew,jsGet,jsSet,jsObjectNew,jsForInStart,jsForInNext,jsForInValue,jsTruthy,jsIsCallable,defineData,jsString} from './core.ts'
import {jsNodeError,jsNodeNativeError,jsNodeReceived,jsNodeSystemError} from './node_errors.ts'
import {inspectPrimitive} from './console.ts'
import {type PromiseCapability} from './promise.ts'
import {jsNodeFilesystemSubmit,jsNodeFilesystemSubmitJob} from './node_filesystem_tasks.ts'
import {type HostFilesystemRequest,hostFilesystemCloseSync,hostFilesystemLinkTypeSync,hostFilesystemUnlinkSync,hostFilesystemRemoveDirectorySync,hostFilesystemRemoveTree,hostFilesystemOpenSync,hostFilesystemSync,hostFilesystemWriteRangeSync,hostFilesystemAccessSync,hostFilesystemReadSync,hostFilesystemReadLink,hostFilesystemIdentity,hostFilesystemSymlinkSync,hostFilesystemSymlink,hostFilesystemReadLinkStart,hostFilesystemReadComplete,type HostFilesystemReply} from './host_filesystem.ts'
import {nodeFilesystemPath,nodeFilesystemNamedPath,nodeFilesystemErrorFrom,nodeFilesystemHasAsar,nodeFilesystemDestinationError,nodeFilesystemAsyncFunction,nodeFilesystemStart,nodeFilesystemError} from './node_filesystem_common.ts'
import {hostProcessPlatform} from './host_process.ts'
import {nodeRenameErrors} from './node_rename_metadata.ts'
import {type RmOptions,nodeRmOptions} from './node_rm.ts'
import {nodeRmDirectoryErrno} from './node_rm_metadata.ts'
import {nodeProfileReadlinkText,nodeProfileSymlinkText,nodeReadlinkPromisesText,nodeSymlinkPromisesText,nodeProfileStatText,nodeOpenSyncText,nodeCloseSyncText,nodeRmSyncText,electronOpenSyncText,electronRmSyncText} from './node_fs_sync_metadata.ts'
import {nodeFsObservedMethods,electronFsObservedMethods} from './node_fs_observe_metadata.ts'
import {nodeAppendFileSyncText} from './node_fs_append_metadata.ts'
import {nodeFilesystemMode,inspected,outOfRange,integral,openWriteFlags,encodingName,validEncoding,nodeFilesystemFlags as appendFlags} from './node_fs_options.ts'
import {nodeCreateReadStreamCallable} from './node_module_exports_metadata.ts'
import {jsNodeLstatBinding,jsElectronNodeStatsExport,nodeStatsFromIdentity,nodeBigIntStatsFromIdentity} from './node_fs_stats.ts'
import {jsElectronNodeStatCallbackBinding} from './node_stat.ts'
import {electronNodeStatsExportText} from './node_stat_metadata.ts'
import {jsElectronNodeFilesystemBinding,nodeFilesystemAccessMode} from './node_filesystem.ts'
import {electronNodeAccessSyncText} from './node24_export_metadata.ts'
import {jsNodeRealpathBinding,jsBackendRealpathBinding} from './node_realpath.ts'
import {nodeMkdirSyncCall} from './node_mkdir_sync.ts'
import {utf8Encode,utf8Decoder,utf8Decode} from './utf8.ts'
import {nodeWriteOptions,nodeFileOptions} from './node_write_options.ts'
declare function utf16UnitsIntrinsic(text:string):number[]
declare function utf16StringIntrinsic(units:number[],low:number,high:number):string
interface Descriptor {readonly fd:number;readonly file:HostFilesystemRequest}
let descriptors:Descriptor[]=[]
function start():void {
 if(hostProcessPlatform()!=='macos')jsFault('t2p: Node filesystem error provider is not qualified on this platform')
}
function hostError(code:string,syscall:string,path:string,hasPath:boolean):JsValue {return nodeFilesystemErrorFrom(nodeRenameErrors,code,path,syscall,hasPath)}
function allocate(file:HostFilesystemRequest):number {
 let fd=3
 for(;;){
  let used=false
  for(let i=0;i<descriptors.length;i++)if(descriptors[i].fd===fd)used=true
  if(!used)break
  fd++
 }
 descriptors.push({fd,file})
 return fd
}
/** The number of a file opened by fs/promises, shared with the synchronous API. */
export function nodeRegisterDescriptor(file:HostFilesystemRequest):number {return allocate(file)}
export function nodeReleaseDescriptor(fd:number):void {
 const kept:Descriptor[]=[]
 for(let i=0;i<descriptors.length;i++)if(descriptors[i].fd!==fd)kept.push(descriptors[i])
 descriptors=kept
}
/** The open file behind a descriptor number; empty when there is none. */
export function nodeDescriptorFile(fd:number):HostFilesystemRequest[] {
 for(let i=0;i<descriptors.length;i++)if(descriptors[i].fd===fd)return [descriptors[i].file]
 return []
}
// binding.open(getValidatedPath(path), stringToFlags(flags), parseFileMode(mode, 'mode', 0o666))
export function nodeOpenSyncCall(self:JsValue,args:JsValue[]):JsValue {
 const path=nodeFilesystemPath(jsArg(args,0))
 const flags=openWriteFlags(jsArg(args,1))
 const mode=nodeFilesystemMode(jsArg(args,2),438)
 start()
 const reply=hostFilesystemOpenSync(path,mode,flags)
 if(reply.code!=='')return jsThrow(hostError(reply.code,'open',path,true))
 return jsNumber(allocate({low:reply.low,high:reply.high}))
}
function descriptorNumber(value:JsValue):number {
 if(value.kind!=='number'){
  jsThrow(jsNodeNativeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "fd" argument must be of type number. Received ${jsNodeReceived(value)}`));return 0
 }
 const fd=value.value
 if(!integral(fd)){
  jsThrow(jsNodeNativeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE',`The value of "fd" is out of range. It must be an integer. Received ${jsToString(value)}`));return 0
 }
 if(fd<0||fd>2147483647){
  jsThrow(jsNodeNativeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE',`The value of "fd" is out of range. It must be >= 0 && <= 2147483647. Received ${jsToString(value)}`));return 0
 }
 return fd
}
// binding.close(fd): the native layer validates the descriptor and reports
// plain coded errors. The entry is released before the native close, as a
// descriptor is after close(2) whatever it reports.
export function nodeCloseSyncCall(self:JsValue,args:JsValue[]):JsValue {
 const fd=descriptorNumber(jsArg(args,0))
 let index=-1
 for(let i=0;i<descriptors.length;i++)if(descriptors[i].fd===fd)index=i
 if(index<0){
  if(fd<3)return jsFault('t2p: closing a standard stream descriptor requires its native process stream protocol')
  start()
  return jsThrow(hostError('EBADF','close','',false))
 }
 const file=descriptors[index].file
 nodeReleaseDescriptor(fd)
 const reply=hostFilesystemCloseSync(file)
 if(reply.code!=='')return jsThrow(hostError(reply.code,'close','',false))
 return jsUndefined()
}
function retryable(code:string):boolean {return code==='EBUSY'||code==='EMFILE'||code==='ENFILE'||code==='ENOTEMPTY'||code==='EPERM'}
function notEmpty(code:string):boolean {return code==='ENOTEMPTY'||code==='EEXIST'||code==='EPERM'}
// _rmdirSync(path, options, originalErr): an empty original code is a null
// original error. Apart from ENOENT and the traversal codes, every failure
// throws the original error when there is one, otherwise its own.
function removeDirectory(path:string,options:RmOptions,originalCode:string,originalSyscall:string):void {
 const reply=hostFilesystemRemoveDirectorySync(path)
 if(reply.code===''||reply.code==='ENOENT')return
 if(notEmpty(reply.code)){jsFault('t2p: rmSync directory traversal requires the original readdir protocol');return}
 if(originalCode!=='')jsThrow(hostError(originalCode,originalSyscall,path,true))
 else jsThrow(hostError(reply.code,'rmdir',path,true))
}
// rimrafSync(path, options) with _unlinkSync inlined: one try unless retries are requested.
function rimraf(path:string,options:RmOptions):void {
 const stats=hostFilesystemLinkTypeSync(path)
 if(stats.code==='ENOENT')return
 if(stats.code===''&&stats.count===1){removeDirectory(path,options,'','');return}
 const reply=hostFilesystemUnlinkSync(path)
 if(reply.code===''||reply.code==='ENOENT')return
 if(retryable(reply.code)&&options.maxRetries>0&&options.retryDelay>0){jsFault('t2p: rmSync retry delay requires the original synchronous sleep protocol');return}
 // EPERM selects the directory handler; EISDIR retries as a directory.
 if(reply.code==='EPERM'||reply.code==='EISDIR'){removeDirectory(path,options,reply.code,'unlink');return}
 jsThrow(hostError(reply.code,'unlink',path,true))
}
// rimrafSync(getValidatedPath(path), validateRmOptionsSync(path, options, false))
export function nodeRmSyncCall(self:JsValue,args:JsValue[]):JsValue {
 const path=nodeFilesystemPath(jsArg(args,0))
 const options=nodeRmOptions(jsArg(args,1))
 start()
 if(!options.force||!options.recursive){
  // lstatSync(path, { throwIfNoEntry: !options.force })
  const stats=hostFilesystemLinkTypeSync(path)
  if(stats.code!==''){
   if(!(options.force&&stats.code==='ENOENT'))return jsThrow(hostError(stats.code,'lstat',path,true))
  }else if(stats.count===1&&!options.recursive){
   return jsThrow(jsNodeSystemError('ERR_FS_EISDIR','Path is a directory','EISDIR','is a directory',path,'rm',nodeRmDirectoryErrno))
  }
 }
 rimraf(path,options)
 return jsUndefined()
}
// Electron's ASAR wrapper around lstatSync, openSync and friends first asks
// whether the path selects an archive. Any path naming one keeps a boundary.
function outsideArchive(value:JsValue,name:string):void {
 if(value.kind==='string'&&nodeFilesystemHasAsar(value.value))jsFault(`t2p: original Electron ASAR ${name} is not admitted`)
}
// func(...args): the wrapper forwards every argument to Node's openSync.
function electronOpenSyncCall(self:JsValue,args:JsValue[]):JsValue {
 outsideArchive(jsArg(args,0),'openSync')
 return nodeOpenSyncCall(self,args)
}
// Node24: validateRmOptionsSync(path, options, false), then
// binding.rmSync(getValidatedPath(path), maxRetries, recursive, retryDelay).
// Options are validated before the path. The admission lstat is the wrapped
// lstatSync; removal is one native std::filesystem call that first asks
// symlink_status and returns for a missing entry or a non-directory parent.
function electronRmSyncCall(self:JsValue,args:JsValue[]):JsValue {
 const raw=jsArg(args,0)
 const options=nodeRmOptions(jsArg(args,1))
 start()
 if(!options.force||!options.recursive){
  // lazyLoadFs().lstatSync(path, { throwIfNoEntry: !options.force })
  outsideArchive(raw,'lstatSync')
  const admitted=nodeFilesystemPath(raw)
  const stats=hostFilesystemLinkTypeSync(admitted)
  if(stats.code!==''){
   if(!(options.force&&stats.code==='ENOENT'))return jsThrow(hostError(stats.code,'lstat',admitted,true))
  }else if(stats.count===1&&!options.recursive){
   return jsThrow(jsNodeSystemError('ERR_FS_EISDIR','Path is a directory','EISDIR','is a directory',admitted,'rm',nodeRmDirectoryErrno))
  }
 }
 const path=nodeFilesystemPath(raw)
 const status=hostFilesystemLinkTypeSync(path)
 if(status.code==='ENOENT'||status.code==='ENOTDIR')return jsUndefined()
 if(status.code!=='')return jsFault(`t2p: Electron rmSync native failure ${status.code} requires its std::filesystem error profile`)
 // remove() unlinks a non-directory; remove_all() removes a directory after
 // its entries. ENOENT from either is a completed removal.
 if(options.maxRetries>2147483647)return jsFault('t2p: rmSync retry count requires its signed native conversion')
 let remaining=options.maxRetries
 let attempt=1
 while(true){
  const reply=options.recursive?hostFilesystemRemoveTree(path):
    status.count===1?hostFilesystemRemoveDirectorySync(path):hostFilesystemUnlinkSync(path)
  const code=reply.code
  if(code===''||code==='ENOENT')return jsUndefined()
  if(reply.stage==='validate')return jsFault('t2p: recursive rmSync requires a named final path component')
  const retry=code==='EBUSY'||code==='EMFILE'||code==='ENFILE'||code==='ENOTEMPTY'||code==='EPERM'
  if(retry){
   if(attempt*options.retryDelay>=1000)return jsFault('t2p: rmSync native retry requires its blocking whole-second delay')
   if(remaining>0){remaining--;attempt++;continue}
  }
  return rmNativeFailure(code,path)
 }
 return jsUndefined()
}
function rmNativeFailure(code:string,path:string):JsValue {
 let reason=''
 if(code==='EACCES')reason='Permission denied'
 else if(code==='EPERM')reason='Operation not permitted'
 else if(code==='ENOTEMPTY')reason='Directory not empty'
 else if(code==='ENOTDIR')reason='Not a directory'
 else return jsFault('t2p: rmSync unknown native error requires its original platform message: '+code)
 for(let i=0;i<nodeRenameErrors.length;i++){
  const native=nodeRenameErrors[i]
  if(native.code===code){
   const error=jsErrorNew(jsErrorClass(),code+', '+reason+': '+path+" '"+path+"'")
   if(error.kind!=='object')return jsFault('t2p: rmSync native Error storage unavailable')
   defineData(error.value,'errno',jsNumber(-native.errno),true,true,true)
   defineData(error.value,'code',jsString(code),true,true,true)
   defineData(error.value,'path',jsString(path),true,true,true)
   defineData(error.value,'syscall',jsString('rm'),true,true,true)
   return jsThrow(error)
  }
 }
 return jsFault('t2p: rmSync native errno requires its original catalog')
}
let electronOpenValue:JsValue=jsUndefined()
let electronRmValue:JsValue=jsUndefined()
let backendRmValue:JsValue=jsUndefined()
function makeElectronRm():JsValue {
 return jsSourceCallable('rmSync',2,electronRmSyncText,true,true,
  (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>electronRmSyncCall(self,args))
}
// Electron 44.7.0 run as Node 24.21.0 (the Harness backend): ASAR's callback
// stat and Node 24's deprecated Stats export, as chokidar imports them.
let defaultFs:JsValue=jsUndefined()
function electronNodeFsDefault():JsValue {
 if(defaultFs.kind==='undefined'){
  const value=jsHostObject(jsObjectValue(objectPrototype),'node:fs',['readFileSync'],false)
  if(value.kind==='object')defineData(value.value,'readFileSync',observedBinding('readFileSync','electron-node'),true,true,true)
  defaultFs=value
 }
 return defaultFs
}
let profileReadlink:JsValue=jsUndefined(),profileStat:JsValue=jsUndefined(),profileSymlink:JsValue=jsUndefined()
function readlinkSync(args:JsValue[]):JsValue {
 const options=nodeFileOptions(jsArg(args,1),jsObjectNew(),'readlinkSync')
 const path=nodeFilesystemPath(jsArg(args,0)),encoding=jsGet(options,'encoding')
 if(encoding.kind!=='undefined'&&encoding.kind!=='null'&&(encoding.kind!=='string'||(encodingName(encoding.value)!=='utf8'&&encodingName(encoding.value)!=='utf-8')))
  return jsFault('t2p: readlinkSync needs the selected link target encoding')
 start()
 const reply=hostFilesystemReadLink(path)
 if(reply.code!=='')return jsThrow(hostError(reply.code,'readlink',path,true))
 return jsString(utf8Decode(utf8Decoder(),reply.data,true))
}
function validateSymlinkType(kind:JsValue):void {
 if(kind.kind==='undefined'||kind.kind==='null')return
 if(kind.kind==='string'&&(kind.value==='dir'||kind.value==='file'||kind.value==='junction'))return
 if(kind.kind==='object'){jsFault('t2p: symlink type diagnostics need the original object inspector');return}
 let received=inspectPrimitive(kind,10000,0)
 const units=utf16UnitsIntrinsic(received)
 if(units.length>128)received=utf16StringIntrinsic(units,0,128)+'...'
 jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_VALUE',"The argument 'type' must be one of: 'dir', 'file', 'junction', null, undefined. Received "+received))
}
function symlinkSync(args:JsValue[]):JsValue {
 validateSymlinkType(jsArg(args,2))
 const target=nodeFilesystemNamedPath(jsArg(args,0),'target'),link=nodeFilesystemPath(jsArg(args,1))
 start()
 const reply=hostFilesystemSymlinkSync(target,link)
 if(reply.code!=='')return jsThrow(nodeFilesystemDestinationError(nodeRenameErrors,reply.code,target,link,'symlink'))
 return jsUndefined()
}
function profileStatSync(args:JsValue[]):JsValue {
 const input=jsArg(args,0)
 outsideArchive(input,'statSync')
 const path=nodeFilesystemPath(input),options=jsArg(args,1)
 const bigint=options.kind==='undefined'?jsBoolean(false):jsGet(options,'bigint')
 const throws=options.kind==='undefined'?jsBoolean(true):jsGet(options,'throwIfNoEntry')
 start()
 const reply=hostFilesystemIdentity(path,true)
 if(reply.code!==''){
  if((reply.code==='ENOENT'||reply.code==='ENOTDIR')&&throws.kind==='boolean'&&!throws.value)return jsUndefined()
  return jsThrow(hostError(reply.code,'stat',path,true))
 }
 return bigint.kind==='boolean'&&bigint.value?nodeBigIntStatsFromIdentity(reply):nodeStatsFromIdentity(reply,true)
}
let profileReadlinkPromises:JsValue=jsUndefined()
export function jsElectronNodeReadlinkPromises():JsValue {
 if(profileReadlinkPromises.kind==='undefined'){
  profileReadlinkPromises=nodeFilesystemAsyncFunction('readlink',2,nodeReadlinkPromisesText,(args:JsValue[],native:PromiseCapability):void=>{
   const options=nodeFileOptions(jsArg(args,1),jsObjectValue(newObject(jsNull(),{kind:'ordinary'})),'readlink')
   const path=nodeFilesystemNamedPath(jsArg(args,0),'oldPath'),encoding=jsGet(options,'encoding')
   if(encoding.kind!=='undefined'&&encoding.kind!=='null'&&(encoding.kind!=='string'||(encoding.value!==''&&encodingName(encoding.value)!=='utf8'&&encodingName(encoding.value)!=='utf-8'))){
    jsFault('t2p: readlink needs the selected link target encoding');return
   }
   nodeFilesystemStart()
   const request=hostFilesystemReadLinkStart(path)
   jsNodeFilesystemSubmitJob(request,():void=>{
    const reply=hostFilesystemReadComplete(request)
    if(!reply.ready){jsFault('t2p: selected readlink completion is not ready');return}
    if(reply.code==='')jsCall(native.resolve,jsUndefined(),[jsString(utf8Decode(utf8Decoder(),reply.data,true))])
    else jsCall(native.reject,jsUndefined(),[hostError(reply.code,'readlink',path,true)])
   })
  })
 }
 return profileReadlinkPromises
}
let profileSymlinkPromises:JsValue=jsUndefined()
export function jsElectronNodeSymlinkPromises():JsValue {
 if(profileSymlinkPromises.kind==='undefined'){
  profileSymlinkPromises=nodeFilesystemAsyncFunction('symlink',3,nodeSymlinkPromisesText,(args:JsValue[],native:PromiseCapability):void=>{
   validateSymlinkType(jsArg(args,2))
   const target=nodeFilesystemNamedPath(jsArg(args,0),'target'),link=nodeFilesystemPath(jsArg(args,1))
   nodeFilesystemStart()
   jsNodeFilesystemSubmit(hostFilesystemSymlink(target,link),(reply:HostFilesystemReply):void=>{
    if(reply.code==='')jsCall(native.resolve,jsUndefined(),[jsUndefined()])
    else jsCall(native.reject,jsUndefined(),[nodeFilesystemDestinationError(nodeRenameErrors,reply.code,target,link,'symlink')])
   })
  })
 }
 return profileSymlinkPromises
}
// Electron's ASAR accessSync wrapper function(e,r): outside an archive it is
// Node 24's accessSync, binding.access(getValidatedPath(path), mode), whose
// native layer checks mode after the path and throws the uv exception.
let backendAccessValue:JsValue=jsUndefined()
function electronNodeAccessSync(args:JsValue[]):JsValue {
 outsideArchive(jsArg(args,0),'accessSync')
 const path=nodeFilesystemPath(jsArg(args,0))
 const mode=nodeFilesystemAccessMode(jsArg(args,1))
 start()
 const reply=hostFilesystemAccessSync(path,mode)
 if(reply.code!=='')return jsThrow(nodeFilesystemError(reply.code,path,'access',true))
 return jsUndefined()
}
let readStreamValue:JsValue=jsUndefined()
export function jsElectronNodeFsSyncBinding(name:string):JsValue {
 if(name==='default')return electronNodeFsDefault()
 if(name==='readdirSync')return jsNodeReaddirSyncBinding()
 if(name==='symlinkSync'){
  if(profileSymlink.kind==='undefined')profileSymlink=jsSourceCallable('symlinkSync',3,nodeProfileSymlinkText,true,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>symlinkSync(args))
  return profileSymlink
 }
 if(name==='readlinkSync'){
  if(profileReadlink.kind==='undefined')profileReadlink=jsSourceCallable('readlinkSync',2,nodeProfileReadlinkText,true,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>readlinkSync(args))
  return profileReadlink
 }
 if(name==='statSync'){
  if(profileStat.kind==='undefined')profileStat=jsSourceCallable('',2,nodeProfileStatText,false,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>profileStatSync(args))
  return profileStat
 }
 if(name==='unlinkSync')return observedBinding(name,'electron-node')
 if(name==='lstatSync')return jsNodeLstatBinding(true)
 if(name==='realpathSync')return jsBackendRealpathBinding()
 if(name==='readFileSync'||name==='mkdirSync'||name==='writeFileSync'||name==='writeSync'||name==='existsSync')return observedBinding(name,'electron-node')
 if(name==='rmSync'){
  if(backendRmValue.kind==='undefined')backendRmValue=makeElectronRm()
  return backendRmValue
 }
 if(name==='stat')return jsElectronNodeStatCallbackBinding()
 if(name==='createReadStream'){
  const m=nodeCreateReadStreamCallable
  if(readStreamValue.kind==='undefined')readStreamValue=jsSourceCallable(m.name,m.length,m.text,m.constructible,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: node:fs createReadStream needs the native file stream'))
  return readStreamValue
 }
 if(name==='watch'||name==='watchFile'||name==='unwatchFile')return jsElectronNodeWatchBinding(name)
 if(name==='Stats')return jsElectronNodeStatsExport(electronNodeStatsExportText)
 // fs.constants is fs/promises.constants: one shared Node 24.21 object.
 if(name==='constants')return jsElectronNodeFilesystemBinding('constants')
 // The same ASAR openSync wrapper and Node closeSync as the Electron main.
 if(name==='openSync'||name==='closeSync')return jsElectronFsSyncBinding(name)
 if(name==='accessSync'){
  if(backendAccessValue.kind==='undefined')backendAccessValue=jsSourceCallable('',2,electronNodeAccessSyncText,true,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>electronNodeAccessSync(args))
  return backendAccessValue
 }
 return jsFault('t2p: Electron run-as-Node node:fs.'+name+' is not translated yet')
}
export function jsElectronFsSyncBinding(name:string):JsValue {
 if(name==='lstatSync')return jsNodeLstatBinding(true)
 if(name==='realpathSync')return jsNodeRealpathBinding(true)
 if(name==='existsSync'||name==='fsyncSync'||name==='unlinkSync'||name==='mkdirSync'||name==='writeFileSync'||name==='writeSync'||name==='readFileSync')return observedBinding(name,'electron')
 if(name==='appendFileSync')return appendBinding(true)
 if(name==='openSync'){
  if(electronOpenValue.kind==='undefined')electronOpenValue=jsSourceCallable('func',0,electronOpenSyncText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>electronOpenSyncCall(self,args))
  return electronOpenValue
 }
 // closeSync is the same Node source in both providers.
 if(name==='closeSync')return jsNodeFsSyncBinding(name)
 if(name==='rmSync'){
  if(electronRmValue.kind==='undefined')electronRmValue=makeElectronRm()
  return electronRmValue
 }
 return jsFault('t2p: Electron node:fs.'+name+' is not translated yet')
}
let openValue:JsValue=jsUndefined()
let closeValue:JsValue=jsUndefined()
let rmValue:JsValue=jsUndefined()
export function jsNodeFsSyncBinding(name:string):JsValue {
 if(name==='lstatSync')return jsNodeLstatBinding(false)
 if(name==='realpathSync')return jsNodeRealpathBinding(false)
 if(name==='existsSync'||name==='fsyncSync'||name==='unlinkSync'||name==='mkdirSync'||name==='writeFileSync'||name==='writeSync'||name==='readFileSync')return observedBinding(name,'node')
 if(name==='appendFileSync')return appendBinding(false)
 if(name==='openSync'){
  if(openValue.kind==='undefined')openValue=jsSourceCallable('openSync',3,nodeOpenSyncText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>nodeOpenSyncCall(self,args))
  return openValue
 }
 if(name==='closeSync'){
  if(closeValue.kind==='undefined')closeValue=jsSourceCallable('closeSync',1,nodeCloseSyncText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>nodeCloseSyncCall(self,args))
  return closeValue
 }
 if(name==='rmSync'){
  if(rmValue.kind==='undefined')rmValue=jsSourceCallable('rmSync',2,nodeRmSyncText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>nodeRmSyncCall(self,args))
  return rmValue
 }
 return jsFault('t2p: node:fs.'+name+' is not translated yet')
}

function appendDefaults(encoding:JsValue):JsValue {
 const value=jsObjectNew()
 if(value.kind!=='object')return jsFault('t2p: append options storage unavailable')
 defineData(value.value,'encoding',encoding,true,true,true);defineData(value.value,'mode',jsNumber(438),true,true,true);defineData(value.value,'flag',jsString('a'),true,true,true)
 return value
}
function appendOptions(value:JsValue):JsValue {
 if(value.kind==='undefined'||value.kind==='null'||jsIsCallable(value))return appendDefaults(jsString('utf8'))
 let options:JsValue=value
 if(value.kind==='string')options=appendDefaults(value)
 else if(value.kind!=='object')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "options" argument must be one of type string or object. Received ${jsNodeReceived(value)}`))
 const checked=jsGet(options,'encoding')
 if(!(checked.kind==='string'&&checked.value==='buffer'))validEncoding(jsGet(options,'encoding'))
 if(jsGet(options,'signal').kind!=='undefined')return jsFault('t2p: appendFileSync AbortSignal validation requires its admitted source profile')
 return options
}
function isDescriptor(value:JsValue):boolean {return value.kind==='number'&&integral(value.value)&&value.value>= -2147483648&&value.value<=2147483647}
function appendWriteError(code:string,fast:boolean):JsValue {
 if(fast)return hostError(code,'write','',false)
 // The JS writeSync path uses UVException(ctx), whose enumerable key order
 // differs from the binding's direct UV error used by fsync/open/close.
 for(let i=0;i<nodeRenameErrors.length;i++){
  const row=nodeRenameErrors[i];if(row.code!==code)continue
  const error=jsErrorNew(jsErrorClass(),`${row.code}: ${row.message}, write`)
  if(error.kind!=='object')return jsFault('t2p: append write error storage unavailable')
  defineData(error.value,'errno',jsNumber(row.errno),true,true,true);defineData(error.value,'syscall',jsString('write'),true,true,true);defineData(error.value,'code',jsString(row.code),true,true,true)
  return error
 }
 return jsFault('t2p: append write error is outside its native catalog')
}
function appendDescriptor(fd:number,syscall:string,fast:boolean):HostFilesystemRequest {
 if(fd<0){
  if(fast)jsThrow(appendWriteError('EBADF',true))
  else jsThrow(jsNodeNativeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE',`The value of "fd" is out of range. It must be >= 0 && <= 2147483647. Received ${jsToString(jsNumber(fd))}`))
 }
 for(let i=0;i<descriptors.length;i++)if(descriptors[i].fd===fd)return descriptors[i].file
 if(fd>=0&&fd<=2)jsFault('t2p: append to standard streams requires the original stream protocol')
 if(syscall==='write')jsThrow(appendWriteError('EBADF',fast));else jsThrow(hostError('EBADF',syscall,'',false))
 return {low:0,high:0}
}
function appendFileCall(args:JsValue[],electron:boolean):JsValue {
 const raw=jsArg(args,0),data=jsArg(args,1),source=appendOptions(jsArg(args,2))
 // Native copyObject is for-in assignment, including inherited enumerable
 // string keys, live getters and ordinary target setters; it is not spread.
 const copied=jsObjectNew(),iterator=jsForInStart(source)
 while(jsForInNext(iterator)){
  const key=jsForInValue(iterator)
  if(key.kind!=='string')return jsFault('t2p: append option enumeration key unavailable')
  jsSet(copied,key.value,jsGet(source,key.value))
 }
 if(!jsTruthy(jsGet(copied,'flag'))||isDescriptor(raw))jsSet(copied,'flag',jsString('a'))
 return writeFileNormalized(raw,data,appendOptions(copied),electron,'appendFileSync')
}
function writeFileNormalized(raw:JsValue,data:JsValue,options:JsValue,electron:boolean,api:string):JsValue {
 const flushValue=jsGet(options,'flush')
 let flush=false
 if(flushValue.kind!=='undefined'&&flushValue.kind!=='null'){
  if(flushValue.kind!=='boolean')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "options.flush" property must be of type boolean. Received ${jsNodeReceived(flushValue)}`))
  flush=flushValue.value
 }
 const rawFlag=jsGet(options,'flag'),flagValue=jsTruthy(rawFlag)?rawFlag:jsString('w')
 let fast=false
 if(data.kind==='string'){
  const first=jsGet(options,'encoding');fast=first.kind==='string'&&first.value==='utf8'
  if(!fast){const second=jsGet(options,'encoding');fast=second.kind==='string'&&second.value==='utf-8'}
 }
 if(data.kind!=='string'){
  if(data.kind==='object'&&!jsIsCallable(data))return jsFault('t2p: '+api+' binary data requires the original Buffer/TypedArray profile')
  return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "data" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received ${jsNodeReceived(data)}`))
 }
 if(!fast){
  const encoding=jsGet(options,'encoding')
  if(jsTruthy(encoding)&&!(encoding.kind==='string'&&(encodingName(encoding.value)==='utf8'||encodingName(encoding.value)==='utf-8'))){
   if(encoding.kind==='string'&&encoding.value==='buffer')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_UNKNOWN_ENCODING','Unknown encoding: buffer'))
   return jsFault('t2p: '+api+' encoding requires its original codec')
  }
 }
 const user=isDescriptor(raw)
 let path='',flag='a',mode=438
 // The slow path evaluates the mode getter as an openSync argument before
 // openSync validates the path. The fast binding reads it after path/flags.
 const capturedMode=!fast&&!user?jsGet(options,'mode'):jsUndefined()
 if(!user){if(electron)outsideArchive(raw,api);path=nodeFilesystemPath(raw)}
 if(fast||!user){flag=appendFlags(flagValue);mode=nodeFilesystemMode(fast?jsGet(options,'mode'):capturedMode,438)}
 const bytes=utf8Encode(data.value)
 start()
 let file:HostFilesystemRequest={low:0,high:0}
 if(!user){const opened=hostFilesystemOpenSync(path,mode,flag);if(opened.code!=='')return jsThrow(hostError(opened.code,'open',path,true));file={low:opened.low,high:opened.high}}
 try {
  let offset=0
  while(offset<bytes.length){
   if(user&&raw.kind==='number')file=appendDescriptor(raw.value,'write',fast)
   const reply=hostFilesystemWriteRangeSync(file,bytes,offset,bytes.length-offset)
   if(reply.code!=='')return jsThrow(appendWriteError(reply.code,fast))
   if(reply.count<=0||reply.count>bytes.length-offset)return jsFault('t2p: native append write progress is invalid')
   offset+=reply.count
  }
  // Preserve the separately witnessed native String fast path. Harness's
  // options object has no encoding and takes the actual fsync path below.
  if(flush&&!fast){
   if(user&&raw.kind==='number')file=appendDescriptor(raw.value,'fsync',false)
   const synced=hostFilesystemSync(file)
   if(synced.code!=='')return jsThrow(hostError(synced.code,'fsync','',false))
  }
 }finally{
  if(!user){const closed=hostFilesystemCloseSync(file);if(closed.code!=='')jsThrow(hostError(closed.code,'close','',false))}
 }
 return jsUndefined()
}
let appendValue:JsValue=jsUndefined()
let electronAppendValue:JsValue=jsUndefined()
function appendBinding(electron:boolean):JsValue {
 let value=electron?electronAppendValue:appendValue
 if(value.kind==='undefined'){
  value=jsSourceCallable('appendFileSync',3,nodeAppendFileSyncText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>appendFileCall(args,electron))
  if(electron)electronAppendValue=value;else appendValue=value
 }
 return value
}

interface ObservedValue {name:string;provider:string;value:JsValue}
const observedValues:ObservedValue[]=[]
function existsSyncCall(args:JsValue[],electron:boolean):JsValue {
 start()
 const value=jsArg(args,0)
 if(value.kind==='object')return jsFault('t2p: existsSync Buffer/URL/object validation requires its original path protocol')
 if(value.kind!=='string')return jsBoolean(false)
 const units=utf16UnitsIntrinsic(value.value)
 for(let i=0;i<units.length;i++)if(units[i]===0)return jsBoolean(false)
 if(electron&&nodeFilesystemHasAsar(value.value))return jsFault('t2p: Electron existsSync ASAR lookup requires its archive provider')
 return jsBoolean(hostFilesystemAccessSync(value.value,0).code==='')
}
function fsyncSyncCall(args:JsValue[]):JsValue {
 const fd=descriptorNumber(jsArg(args,0))
 start()
 for(let i=0;i<descriptors.length;i++)if(descriptors[i].fd===fd){
  const reply=hostFilesystemSync(descriptors[i].file)
  if(reply.code!=='')return jsThrow(hostError(reply.code,'fsync','',false))
  return jsUndefined()
 }
 if(fd<3)return jsFault('t2p: fsync of a standard stream descriptor requires its native stream protocol')
 return jsThrow(hostError('EBADF','fsync','',false))
}
function unlinkSyncCall(args:JsValue[],electron:boolean):JsValue {
 const raw=jsArg(args,0)
 if(electron)outsideArchive(raw,'unlinkSync')
 const path=nodeFilesystemPath(raw)
 start()
 const reply=hostFilesystemUnlinkSync(path)
 if(reply.code!=='')return jsThrow(hostError(reply.code,'unlink',path,true))
 return jsUndefined()
}
function observedBinding(name:string,provider:string):JsValue {
 const electron=provider!=='node'
 for(let i=0;i<observedValues.length;i++)if(observedValues[i].name===name&&observedValues[i].provider===provider)return observedValues[i].value
 const methods=electron?electronFsObservedMethods:nodeFsObservedMethods
 for(let i=0;i<methods.length;i++){
  const m=methods[i];if(m.key!==name)continue
  const value=jsSourceCallable(m.name,m.length,m.text,m.constructible,true,
   (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
    if(name==='existsSync'){
     const path=jsArg(args,0)
     if(provider==='electron-node'&&path.kind!=='string'&&path.kind!=='object')
      return jsFault('t2p: invalid fs.existsSync path types require the original DEP0187 warning')
     return existsSyncCall(args,electron)
    }
    if(name==='fsyncSync')return fsyncSyncCall(args)
    if(name==='unlinkSync')return unlinkSyncCall(args,electron)
    if(name==='mkdirSync')return nodeMkdirSyncCall(args)
    if(name==='writeFileSync')return writeFileNormalized(jsArg(args,0),jsArg(args,1),nodeWriteOptions(jsArg(args,2)),electron,'writeFileSync')
    if(name==='writeSync')return writeSyncCall(args)
    if(name==='readFileSync')return readFileSyncCall(args,electron)
    return jsFault('t2p: synchronous filesystem operation needs its source runtime: '+name)
   })
  observedValues.push({name,provider,value});return value
 }
 return jsFault('t2p: synchronous filesystem callable metadata unavailable: '+name)
}

// The admitted String overload writes once at the retained current position.
function writeSyncCall(args:JsValue[]):JsValue {
 const data=jsArg(args,1)
 if(data.kind!=='string'){
  if(data.kind==='object')return jsFault('t2p: writeSync binary data requires its ArrayBuffer view protocol')
  return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "buffer" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received ${jsNodeReceived(data)}`))
 }
 const position=jsArg(args,2),encoding=jsArg(args,3)
 if(position.kind!=='undefined'&&position.kind!=='null')return jsFault('t2p: positioned writeSync requires its native offset operation')
 if(encoding.kind!=='undefined'&&!(encoding.kind==='string'&&(encodingName(encoding.value)==='utf8'||encodingName(encoding.value)==='utf-8')))return jsFault('t2p: writeSync encoding requires its original codec')
 const fd=descriptorNumber(jsArg(args,0))
 const bytes=utf8Encode(data.value)
 start()
 const file=appendDescriptor(fd,'write',false)
 const result=hostFilesystemWriteRangeSync(file,bytes,0,bytes.length)
 if(result.code!=='')return jsThrow(appendWriteError(result.code,false))
 return jsNumber(result.count)
}
function readFileSyncCall(args:JsValue[],electron:boolean):JsValue {
 const raw=jsArg(args,0)
 if(electron)outsideArchive(raw,'readFileSync')
 const defaults=jsObjectNew()
 if(defaults.kind!=='object')return jsFault('t2p: readFileSync options storage unavailable')
 defineData(defaults.value,'flag',jsString('r'),true,true,true)
 const options=nodeFileOptions(jsArg(args,1),defaults,'readFileSync')
 const first=jsGet(options,'encoding')
 let fast=first.kind==='string'&&first.value==='utf8'
 if(!fast){const second=jsGet(options,'encoding');fast=second.kind==='string'&&second.value==='utf-8'}
 if(!fast)return jsFault('t2p: readFileSync requires its admitted lowercase UTF8 String path; Buffer and other dispatches remain separate')
 const user=isDescriptor(raw)
 let path=''
 if(!user)path=nodeFilesystemPath(raw)
 const flagValue=jsGet(options,'flag')
 const flag=flagValue.kind==='undefined'||flagValue.kind==='null'?'r':appendFlags(flagValue)
 start()
 let file:HostFilesystemRequest={low:0,high:0}
 if(user){
  const fd=raw.kind==='number'?raw.value:0
  let found=false
  for(let i=0;i<descriptors.length;i++)if(descriptors[i].fd===fd){file=descriptors[i].file;found=true}
  if(!found){if(fd>=0&&fd<3)return jsFault('t2p: readFileSync standard descriptors require their stream protocol');return jsThrow(hostError('EBADF','read','',false))}
 }else{
  const opened=hostFilesystemOpenSync(path,438,flag)
  if(opened.code!=='')return jsThrow(hostError(opened.code,'open',path,true))
  file={low:opened.low,high:opened.high}
 }
 try {
  let text=''
  const decoder=utf8Decoder()
  for(;;){
   const reply=hostFilesystemReadSync(file,8192)
   if(reply.code!=='')return jsThrow(hostError(reply.code,'read','',false))
   const done=reply.count===0
   text+=utf8Decode(decoder,reply.data,done)
   if(done)return jsString(text)
  }
 }finally{
  if(!user){
   const closed=hostFilesystemCloseSync(file)
   if(closed.code!=='')jsFault('t2p: readFileSync native close assertion requires its fatal-host profile')
  }
 }
}
