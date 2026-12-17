'use t2 static'
import {type JsValue,type JsObject,jsUndefined,jsBoolean,jsNumber,jsString,jsArg,jsGet,jsCall,jsIsCallable,jsStrictEqual,jsFault,jsThrow,jsErrorNew,jsTypeErrorClass,jsSourceCallable,defineData,defineAccessor,newObject,jsObjectValue,objectPrototype,jsHasProperty} from './core.ts'
import {jsToString,jsToNumber,jsBigIntLiteral,jsBigIntBinary,jsConstruct} from './core.ts'
import {jsDateGlobal} from './date.ts'
import {nodeBigIntStatsPrototype,nodeBigIntStatsFields} from './node_file_handle_metadata.ts'
import {jsBitAnd} from './bitwise.ts'
import {type HostPathIdentityReply,hostFilesystemIdentity} from './host_filesystem.ts'
import {nodeFilesystemPath,nodeFilesystemHasAsar,nodeFilesystemErrorFrom} from './node_filesystem_common.ts'
import {nodeRenameErrors} from './node_rename_metadata.ts'
import {hostProcessPlatform} from './host_process.ts'
import {type StatsMethod,type StatsProperty,nodeStatsPrototype,nodeStatsBase,nodeStatsStats,electronStatsPrototype,electronStatsBase,electronStatsStats,nodeLstatSyncMeta,electronLstatSyncMeta,statsModeMask,statsKinds} from './node_fs_stats_metadata.ts'
declare function utf16UnitsIntrinsic(value:string):number[]
interface StatsRealm {prototype:JsValue;base:JsValue;constructor:JsValue;fields:StatsProperty[]}
const realms:StatsRealm[]=[]
function callable(m:StatsMethod,body:(self:JsValue,args:JsValue[])=>JsValue):JsValue {
 return jsSourceCallable(m.name,m.length,m.text,m.constructible,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>body(self,args))
}
/** setOwnProperty(this, name, value). */
function setOwn(self:JsValue,key:string,value:JsValue):JsValue {
 if(self.kind!=='object')return jsFault('t2p: Stats.'+key+' needs an object receiver')
 defineData(self.value,key,value,true,true,true)
 return value
}
function install(proto:JsValue,definitions:StatsProperty[],big:boolean):void {
 if(proto.kind!=='object'){jsFault('t2p: Stats prototype storage unavailable');return}
 for(let i=0;i<definitions.length;i++){
  const d=definitions[i],key=d.key
  if(d.accessor){
   const get=callable(d.getter,(self:JsValue,args:JsValue[]):JsValue=>{
    // dateFromMs(this[name + 'Ms']): new Date(MathRound(Number(ms))).
    const raw=jsGet(self,key+'Ms'),shifted=(raw.kind==='bigint'?jsToNumber(jsString(jsToString(raw))):jsToNumber(raw))+0.5
    return setOwn(self,key,jsConstruct(jsDateGlobal(),[jsNumber(shifted-((shifted%1)+1)%1)]))
   })
   const set=callable(d.setter,(self:JsValue,args:JsValue[]):JsValue=>{setOwn(self,key,jsArg(args,0));return jsUndefined()})
   defineAccessor(proto.value,key,get,set,d.enumerable)
  }else{
   const fn=callable(d.method,(self:JsValue,args:JsValue[]):JsValue=>{
    if(key==='constructor')return jsFault('t2p: explicit Stats construction requires its complete field protocol')
    if(key==='_checkModeProperty'&&big)return jsBoolean(jsStrictEqual(jsBigIntBinary('And',jsGet(self,'mode'),whole(statsModeMask)),whole(jsToNumber(jsArg(args,0)))))
    if(key==='_checkModeProperty')return jsBoolean(jsStrictEqual(jsBitAnd(jsGet(self,'mode'),jsNumber(statsModeMask)),jsArg(args,0)))
    for(let k=0;k<statsKinds.length;k++)if(statsKinds[k].name===key){
     const target=jsGet(self,'_checkModeProperty')
     if(!jsIsCallable(target))return jsThrow(jsErrorNew(jsTypeErrorClass(),'this._checkModeProperty is not a function'))
     return jsCall(target,self,[jsNumber(statsKinds[k].value)])
    }
    return jsFault('t2p: unknown native Stats method')
   })
   if(key==='constructor'&&fn.kind==='object')defineData(fn.value,'prototype',proto,false,true,false)
   defineData(proto.value,key,fn,d.enumerable,d.writable,d.configurable)
  }
 }
}
function realm(electron:boolean):StatsRealm {
 const index=electron?1:0
 while(realms.length<=index){
  const selected=realms.length===1
  const base=jsObjectValue(newObject(jsObjectValue(objectPrototype),{kind:'ordinary'}))
  const proto=jsObjectValue(newObject(base,{kind:'ordinary'}))
  install(base,selected?electronStatsBase:nodeStatsBase,false);install(proto,selected?electronStatsPrototype:nodeStatsPrototype,false)
  realms.push({prototype:proto,base,constructor:jsGet(proto,'constructor'),fields:selected?electronStatsStats:nodeStatsStats})
 }
 return realms[index]
}
let electronNodeStatsExport:JsValue=jsUndefined()
/** node:fs Stats under Electron run as Node: Node 24's deprecate(Stats, ...,
 * 'DEP0180') wrapper, which inherits from Stats and shares Stats.prototype, so
 * instanceof works without calling it. A call first emits the deprecation
 * warning; that warning protocol is not admitted here. */
export function jsElectronNodeStatsExport(text:string):JsValue {
 if(electronNodeStatsExport.kind==='undefined'){
  const r=realm(true)
  const value=jsSourceCallable('deprecated',14,text,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: calling node:fs Stats needs the original DEP0180 deprecation warning protocol'))
  if(value.kind==='object'){
   value.value.proto=r.constructor
   for(let i=0;i<value.value.props.length;i++){const p=value.value.props[i];if(p.key.kind==='string'&&p.key.value==='prototype')p.value=r.prototype}
  }
  electronNodeStatsExport=value
 }
 return electronNodeStatsExport
}
/** Index of a Stats field in the identity's stat values (a time field names
 * its seconds; the nanoseconds follow), or -1 for dev, mode and ino. */
function statIndex(key:string):number {
 const counts=['nlink','uid','gid','rdev','size','blksize','blocks']
 for(let i=0;i<counts.length;i++)if(counts[i]===key)return i
 if(key==='atimeMs')return 7
 if(key==='mtimeMs')return 9
 if(key==='ctimeMs')return 11
 if(key==='birthtimeMs')return 13
 return -1
}
/** The provider observed this field (availability bit 1: blksize/blocks, bit 2: birthtime). */
function statAvailable(stat:number[],key:string):boolean {
 const bits=stat[15]
 if(key==='blksize'||key==='blocks')return bits%2===1
 if(key==='birthtimeMs')return bits>=2
 return true
}
let bigPrototype:JsValue=jsUndefined()
/** BigIntStats.prototype: the date accessors and _checkModeProperty over StatsBase.prototype. */
function bigIntStatsPrototype():JsValue {
 if(bigPrototype.kind==='undefined'){
  const proto=jsObjectValue(newObject(realm(true).base,{kind:'ordinary'}))
  install(proto,nodeBigIntStatsPrototype(),true)
  bigPrototype=proto
 }
 return bigPrototype
}
function whole(value:number):JsValue {return jsBigIntLiteral(jsToString(jsNumber(value))+'n')}
/** Nanoseconds of a timespec, exactly: seconds and nanoseconds each fit a Number. */
function nanoseconds(seconds:number,nanos:number):JsValue {
 let digits=jsToString(jsNumber(nanos))
 while(utf16UnitsIntrinsic(digits).length<9)digits='0'+digits
 return jsBigIntLiteral(jsToString(jsNumber(seconds))+digits+'n')
}
/** new BigIntStats(...) of getStatsFromBinding for a BigInt64Array reply. */
export function nodeBigIntStatsFromIdentity(reply:HostPathIdentityReply):JsValue {
 const object=newObject(bigIntStatsPrototype(),{kind:'ordinary'})
 const million=jsBigIntLiteral('1000000n')
 for(let i=0;i<nodeBigIntStatsFields.length;i++){
  const key=nodeBigIntStatsFields[i],nanosecond=key==='atimeNs'||key==='mtimeNs'||key==='ctimeNs'||key==='birthtimeNs'
  const base=key==='atimeNs'?'atimeMs':key==='mtimeNs'?'mtimeMs':key==='ctimeNs'?'ctimeMs':key==='birthtimeNs'?'birthtimeMs':key
  let value=jsUndefined(),missing='Stats.'+key
  if(key==='mode'){value=whole(reply.mode);missing=''}
  else if(key==='dev'){value=wideWord(reply.deviceHigh,reply.deviceLow);missing=''}
  else if(key==='ino'){value=wideWord(reply.inodeHigh,reply.inodeLow);missing=''}
  else{
   const at=statIndex(base)
   if(at>=0&&reply.stat.length===16&&statAvailable(reply.stat,base)){
    if(at<7)value=whole(reply.stat[at])
    else{
     value=nanoseconds(reply.stat[at],reply.stat[at+1])
     if(!nanosecond)value=jsBigIntBinary('Div',value,million)
    }
    missing=''
   }
  }
  object.props.push({key:jsString(key),value,getter:jsUndefined(),setter:jsUndefined(),accessor:false,enumerable:true,writable:true,configurable:true,unimplemented:missing})
 }
 return jsObjectValue(object)
}
function wideWord(high:number,low:number):JsValue {
 return jsBigIntBinary('Add',jsBigIntBinary('Mul',whole(high),jsBigIntLiteral('4294967296n')),whole(low))
}
/** One native-style Stats instance from an identity observation (sync or queued). */
export function nodeStatsFromIdentity(reply:HostPathIdentityReply,electron:boolean):JsValue {return stats(reply,electron)}
function stats(reply:HostPathIdentityReply,electron:boolean):JsValue {
 const r=realm(electron)
 if(!jsStrictEqual(jsGet(r.constructor,'prototype'),r.prototype))return jsFault('t2p: modified native Stats construction requires its complete field protocol')
 // The native constructor uses assignments. Do not skip user-defined inherited
 // setters/read-only fields when unavailable host fields cannot be supplied.
 for(let i=0;i<r.fields.length;i++)if(jsHasProperty(r.prototype,r.fields[i].key))return jsFault('t2p: inherited Stats field construction requires its complete field protocol')
 const object=newObject(r.prototype,{kind:'ordinary'})
 for(let i=0;i<r.fields.length;i++){
  const p=r.fields[i];let value=jsUndefined(),missing='Stats.'+p.key
  if(p.key==='mode'){value=jsNumber(reply.mode);missing=''}
  if(p.key==='dev'){value=jsNumber(reply.deviceHigh*4294967296+reply.deviceLow);missing=''}
  if(p.key==='ino'){value=jsNumber(reply.inodeHigh*4294967296+reply.inodeLow);missing=''}
  const at=statIndex(p.key)
  if(at>=0&&reply.stat.length===16&&statAvailable(reply.stat,p.key)){
   // getStatsFromBinding: counts as stored, times through msFromTimeSpec(sec, nsec).
   value=jsNumber(at<7?reply.stat[at]:reply.stat[at]*1000+reply.stat[at+1]/1000000);missing=''
  }
  object.props.push({key:jsString(p.key),value,getter:jsUndefined(),setter:jsUndefined(),accessor:false,enumerable:p.enumerable,writable:p.writable,configurable:p.configurable,unimplemented:missing})
 }
 return jsObjectValue(object)
}
export function nodeLstatSyncCall(args:JsValue[],electron:boolean):JsValue {
 const raw=jsArg(args,0)
 if(electron&&(raw.kind==='object'||(raw.kind==='string'&&nodeFilesystemHasAsar(raw.value))))return jsFault('t2p: Electron lstatSync ASAR/Buffer/URL path requires its original protocol')
 const path=nodeFilesystemPath(raw),options=jsArg(args,1)
 const big=options.kind==='undefined'?jsBoolean(false):jsGet(options,'bigint')
 const noEntry=options.kind==='undefined'?jsBoolean(true):jsGet(options,'throwIfNoEntry')
 if(big.kind==='boolean'&&big.value)return jsFault('t2p: BigIntStats source values are not admitted')
 if(hostProcessPlatform()!=='macos')return jsFault('t2p: lstatSync requires its qualified executing platform')
 const reply=hostFilesystemIdentity(path,false)
 if(reply.code!==''){
  if(reply.code==='ENOENT'&&noEntry.kind==='boolean'&&!noEntry.value)return jsUndefined()
  return jsThrow(nodeFilesystemErrorFrom(nodeRenameErrors,reply.code,path,'lstat',true))
 }
 return stats(reply,electron)
}
let nodeValue=jsUndefined(),electronValue=jsUndefined()
export function jsNodeLstatBinding(electron:boolean):JsValue {
 let value=electron?electronValue:nodeValue
 if(value.kind==='undefined'){
  value=callable(electron?electronLstatSyncMeta:nodeLstatSyncMeta,(self:JsValue,args:JsValue[]):JsValue=>nodeLstatSyncCall(args,electron))
  if(electron)electronValue=value;else nodeValue=value
 }
 return value
}
