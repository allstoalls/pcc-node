'use t2 static'
// Original POSIX JS realpath walk. Link identities remain exact two-word pairs;
// the source's local known-hard and seen-link caches are not OS realpath calls.
import {type JsValue,jsUndefined,jsString,jsNumber,jsNull,jsArg,jsGet,jsGetKey,jsCall,jsSymbolGlobal,jsObjectValue,newObject,jsTruthy,jsToString,jsAdd,jsFault,jsThrow,jsSourceCallable} from './core.ts'
import {nodeFileOptions} from './node_write_options.ts'
import {encodingName} from './node_fs_options.ts'
import {nodeFilesystemPath,nodeFilesystemHasAsar,nodeFilesystemErrorFrom} from './node_filesystem_common.ts'
import {nodeRenameErrors} from './node_rename_metadata.ts'
import {hostFilesystemIdentity,hostFilesystemReadLink,type HostPathIdentityReply} from './host_filesystem.ts'
import {nodeAsarEntry} from './node_asar.ts'
import {posixJoin} from './posix_path.ts'
import {jsNodePathCall} from './node_path.ts'
import {hostProcessPlatform} from './host_process.ts'
import {utf8Decoder,utf8Decode} from './utf8.ts'
import {nodeRealpathSyncMeta,electronRealpathSyncMeta} from './node_fs_stats_metadata.ts'
declare function utf16UnitsIntrinsic(text:string):number[]
declare function utf16StringIntrinsic(units:number[],low:number,high:number):string
interface ArchivePath {source:string; physical:string}
const archivePaths:ArchivePath[]=[]
interface SeenLink {deviceLow:number;deviceHigh:number;inodeLow:number;inodeHigh:number;target:string}
let cacheSymbol=jsUndefined(),nodeValue=jsUndefined(),electronValue=jsUndefined()
function key():JsValue {
 if(cacheSymbol.kind==='undefined')cacheSymbol=jsCall(jsSymbolGlobal(),jsUndefined(),[jsString('realpathCacheKey')])
 return cacheSymbol
}
function resolve(parts:JsValue[]):string {
 const out=jsNodePathCall('resolve',parts)
 if(out.kind==='string')return out.value
 jsFault('t2p: POSIX resolve returned no String');return ''
}
function kind(mode:number):number {return mode%65536-mode%4096}
function same(a:SeenLink,b:HostPathIdentityReply):boolean {
 return a.deviceLow===b.deviceLow&&a.deviceHigh===b.deviceHigh&&a.inodeLow===b.inodeLow&&a.inodeHigh===b.inodeHigh
}
function fail(code:string,path:string,syscall:string):JsValue {return jsThrow(nodeFilesystemErrorFrom(nodeRenameErrors,code,path,syscall,true))}
export function nodeRealpathSyncCall(args:JsValue[],electron:boolean):JsValue {
 const raw=jsArg(args,0)
 if(electron&&raw.kind==='object')return jsFault('t2p: Electron realpathSync Buffer/URL input requires its original protocol')
 if(electron&&raw.kind==='string'&&nodeFilesystemHasAsar(raw.value)){
  const entry=nodeAsarEntry(raw.value)
  if(entry.archive!==''){
   let physical=''
   for(let i=0;i<archivePaths.length;i++)if(archivePaths[i].source===entry.archive)physical=archivePaths[i].physical
   if(physical===''){
    physical=jsToString(nodeRealpathSyncCall([jsString(entry.archive)],false))
    archivePaths.push({source:entry.archive,physical})
   }
   const result=posixJoin([physical,entry.member]),opts=jsArg(args,1)
   const encoding=!jsTruthy(opts)?jsNull():opts.kind==='string'?opts:jsGet(opts,'encoding')
   if(!jsTruthy(encoding)||(encoding.kind==='string'&&(encoding.value==='utf8'||encoding.value==='utf-8')))return jsString(result)
   return jsFault('t2p: ASAR realpath result requires its selected Buffer codec')
  }
 }
 const options=nodeFileOptions(jsArg(args,1),jsObjectValue(newObject(jsNull(),{kind:'ordinary'})),'realpathSync')
 if(raw.kind==='object')return jsFault('t2p: realpathSync object/URL/Buffer conversion requires its original protocol')
 const converted=raw.kind==='string'?raw:jsAdd(raw,jsString(''))
 const source=nodeFilesystemPath(converted)
 if(hostProcessPlatform()!=='macos')return jsFault('t2p: realpathSync requires its qualified executing platform')
 let path=resolve([jsString(source)])
 const external=jsGetKey(options,key())
 if(external.kind!=='undefined'&&external.kind!=='null')return jsFault('t2p: realpathSync external cache objects require their original protocol')
 const known:string[]=[],seen:SeenLink[]=[]
 let current='/',position=1,floatMode=0
 while(position<utf16UnitsIntrinsic(path).length){
  const units=utf16UnitsIntrinsic(path),previous=current
  let end=-1
  for(let i=position;i<units.length;i++)if(units[i]===47){end=i;break}
  let base=''
  if(end<0){const part=utf16StringIntrinsic(units,position,units.length);current+=part;base=previous+part;position=units.length}
  else{current+=utf16StringIntrinsic(units,position,end+1);base=previous+utf16StringIntrinsic(units,position,end);position=end+1}
  let hard=false
  for(let i=0;i<known.length;i++)if(known[i]===base)hard=true
  if(hard){if(kind(floatMode)===4096||kind(floatMode)===49152)break;continue}
  const identity=hostFilesystemIdentity(base,false)
  if(identity.code!=='')return fail(identity.code,base,'lstat')
  if(kind(identity.mode)!==40960){known.push(base);continue}
  let target='',found=false
  for(let i=0;i<seen.length;i++)if(same(seen[i],identity)){target=seen[i].target;found=true;break}
  if(!found){
   const followed=hostFilesystemIdentity(base,true)
   if(followed.code!=='')return fail(followed.code,base,'stat')
   floatMode=followed.mode
   const linked=hostFilesystemReadLink(base)
   if(linked.code!=='')return fail(linked.code,base,'readlink')
   target=utf8Decode(utf8Decoder(),linked.data,true)
  }
  const resolved=resolve([jsString(previous),jsString(target)])
  if(!found)seen.push({deviceLow:identity.deviceLow,deviceHigh:identity.deviceHigh,inodeLow:identity.inodeLow,inodeHigh:identity.inodeHigh,target})
  const tail=utf16StringIntrinsic(units,position,units.length)
  path=resolve([jsString(resolved),jsString(tail)]);current='/';position=1
 }
 // Preserve the original final getter observations even for UTF8 aliases.
 if(!jsTruthy(jsGet(options,'encoding')))return jsString(path)
 const plain=jsGet(options,'encoding')
 if(plain.kind==='string'&&plain.value==='utf8')return jsString(path)
 const buffer=jsGet(options,'encoding')
 if(buffer.kind==='string'&&buffer.value==='buffer')return jsFault('t2p: realpathSync Buffer results require their source binary protocol')
 const encoding=jsGet(options,'encoding')
 if(encoding.kind==='undefined')return jsString(path)
 if(encoding.kind==='string'&&(encodingName(encoding.value)==='utf8'||encodingName(encoding.value)==='utf-8'))return jsString(path)
 return jsFault('t2p: realpathSync result encoding requires its source codec')
}
function makeRealpath(electron:boolean):JsValue {
  const m=electron?electronRealpathSyncMeta:nodeRealpathSyncMeta
  const value=jsSourceCallable(m.name,m.length,m.text,m.constructible,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>nodeRealpathSyncCall(args,electron))
  // The original native convenience variant has an independent algorithm.
  if(value.kind==='object')value.value.props.push({key:jsString('native'),value:jsUndefined(),getter:jsUndefined(),setter:jsUndefined(),accessor:false,enumerable:true,writable:true,configurable:true,unimplemented:'realpathSync.native'})
  return value
}
let backendValue:JsValue=jsUndefined()
export function jsBackendRealpathBinding():JsValue {
 if(backendValue.kind==='undefined')backendValue=makeRealpath(true)
 return backendValue
}
export function jsNodeRealpathBinding(electron:boolean):JsValue {
 if(electron){
  if(electronValue.kind==='undefined')electronValue=makeRealpath(true)
  return electronValue
 }
 if(nodeValue.kind==='undefined')nodeValue=makeRealpath(false)
 return nodeValue
}
