'use t2 static'
// Original Node22 fs/promises.stat over a queued native stat identity.
import {type JsValue,jsUndefined,jsArg,jsCall,jsGet,jsBoolean,jsThrow,jsFault,jsFunctionWithArity,jsSourceCallable,jsAsyncFunction,jsObjectPrototype,jsObjectNew,jsTypeof,jsTruthy,jsTypeErrorClass,jsRegisteredSymbol,defineDataKey,jsNull} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {jsPromiseCapability,jsPromiseThenIntrinsic,jsPromiseObserve} from './promise.ts'
import {type HostPathIdentityReply,hostFilesystemIdentityStart,hostFilesystemIdentityComplete} from './host_filesystem.ts'
import {nodeFilesystemPath,nodeFilesystemErrorFrom,nodeFilesystemStart,nodeFilesystemHasAsar} from './node_filesystem_common.ts'
import {jsNodeFilesystemSubmitJob} from './node_filesystem_tasks.ts'
import {nodeStatsFromIdentity} from './node_fs_stats.ts'
import {nodeRenameErrors} from './node_rename_metadata.ts'
import {nodeStatText,electronNodeStatText,electronNodeStatCallbackText} from './node_stat_metadata.ts'
// async function stat(path, options = { bigint: false }) {
//   const result = await PromisePrototypeThen(
//     binding.stat(getValidatedPath(path), options.bigint, kUsePromises),
//     undefined, handleErrorFromBinding);
//   return getStatsFromBinding(result);
// }
function statCall(self:JsValue,args:JsValue[]):JsValue {
 const result=jsPromiseCapability()
 try {
  // Argument evaluation order: the path is validated before options.bigint.
  const path=nodeFilesystemPath(jsArg(args,0))
  const options=jsArg(args,1)
  const big=options.kind==='undefined'?jsBoolean(false):jsGet(options,'bigint')
  // The binding selects BigIntStats only for a true Boolean (IsTrue).
  if(big.kind==='boolean'&&big.value)return jsFault('t2p: BigIntStats source values are not admitted')
  nodeFilesystemStart()
  // The binding promise carries only the raw stat result and the derived
  // promise forwards it unchanged; getStatsFromBinding runs after the await,
  // so the Stats object passes through exactly one thenable check, when the
  // async function returns it. The binding's Float64Array is not
  // materialized: undefined stands for it and observes no then lookup.
  const native=jsPromiseCapability()
  const forwarded=jsPromiseThenIntrinsic(native.promise,jsUndefined(),jsFunctionWithArity('handleErrorFromBinding',1,(self:JsValue,args:JsValue[]):JsValue=>jsThrow(jsArg(args,0))))
  const replies:HostPathIdentityReply[]=[]
  const returned=jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{
   if(replies.length!==1)return jsFault('t2p: stat completion lost its native reply')
   try{jsCall(result.resolve,jsUndefined(),[nodeStatsFromIdentity(replies[0],false)])}
   catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
   return jsUndefined()
  })
  jsPromiseObserve(forwarded,returned,result.reject)
  const request=hostFilesystemIdentityStart(path,true)
  jsNodeFilesystemSubmitJob(request,():void=>{
   const reply:HostPathIdentityReply=hostFilesystemIdentityComplete(request)
   if(!reply.ready){jsFault('t2p: selected filesystem completion is not ready');return}
   if(reply.code===''){replies.push(reply);jsCall(native.resolve,jsUndefined(),[jsUndefined()])}
   else jsCall(native.reject,jsUndefined(),[nodeFilesystemErrorFrom(nodeRenameErrors,reply.code,path,'stat',true)])
  })
 }catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
 return result.promise
}
let statValue:JsValue=jsUndefined()
export function jsNodeStatBinding():JsValue {
 if(statValue.kind==='undefined'){
  const value=jsSourceCallable('stat',1,nodeStatText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>statCall(self,args))
  const template=jsAsyncFunction('stat',1,statCall)
  if(value.kind==='object'&&template.kind==='object')value.value.proto=jsObjectPrototype(template.value)
  statValue=value
 }
 return statValue
}

// Electron 44.7.0 run as Node 24.21.0, the Harness backend runtime. Electron's
// ASAR support replaces fs.promises.stat with util.promisify(fs.stat):
//   function fn(...args) { return new Promise((resolve, reject) => {
//     ArrayPrototypePush(args, (err, ...values) => err ? reject(err) : resolve(values[0]))
//     ReflectApply(original, this, args) }) }
// where original is ASAR's fs.stat,
//   (e,r,s)=>{const{isAsar:n}=splitPath(e);if("function"==typeof r&&(s=r,r={}),!n)return d(e,r,s);...}
// and d is Node 24.21's callback stat:
//   function stat(path, options = { bigint: false, throwIfNoEntry: true }, callback) {
//     if (typeof options === 'function') { callback = options; options = kEmptyObject; }
//     else if (options === null || typeof options !== 'object') options = kEmptyObject;
//     else options = getOptions(options, { bigint: false });
//     callback = makeStatsCallback(callback);
//     path = getValidatedPath(path);
//     if (checkAborted(options.signal, callback)) return;
//     const req = new FSReqCallback(options.bigint);
//     req.oncomplete = callback;
//     binding.stat(getValidatedPath(path), options.bigint, req, options.throwIfNoEntry); }
// An options object is read as encoding, encoding, signal (getOptions), then
// after path validation signal, bigint, bigint, throwIfNoEntry. Only a false
// throwIfNoEntry turns ENOENT into an undefined result.
const encodings=['utf8','utf-8','ucs2','ucs-2','utf16le','utf-16le','latin1','binary','base64','base64url','hex','ascii']
declare function utf16UnitsIntrinsic(value:string):number[]
// Buffer.isEncoding: ASCII case-insensitive names.
function knownEncoding(value:string):boolean {
 const units=utf16UnitsIntrinsic(value)
 for(let i=0;i<encodings.length;i++){
  const name=utf16UnitsIntrinsic(encodings[i])
  if(name.length!==units.length)continue
  let same=true
  for(let j=0;j<units.length;j++){const u=units[j]>=65&&units[j]<=90?units[j]+32:units[j];if(u!==name[j]){same=false;break}}
  if(same)return true
 }
 return false
}
// inspect() quotes a plain string in single quotes; anything needing escapes or truncation is left to the original.
function plainQuoted(value:string):boolean {
 const units=utf16UnitsIntrinsic(value)
 if(units.length>120)return false
 for(let i=0;i<units.length;i++)if(units[i]<32||units[i]===39||units[i]===92||units[i]>126)return false
 return true
}
// ASAR's fs.stat (e,r,s) and Node 24.21's callback stat d(path, options, callback)
// up to the request; throws synchronously as the original does. The callback s
// receives (err), (null, undefined) for a suppressed ENOENT, or (null, stats).
function asarStat(e:JsValue,r0:JsValue,s0:JsValue):void {
 // splitPath: archive paths are served by ASAR; this runtime has none.
 if(e.kind==='string'&&nodeFilesystemHasAsar(e.value)){jsFault('t2p: original Electron ASAR stat is not admitted');return}
 if(e.kind==='object'&&jsTypeof(e)!=='function'){jsFault('t2p: Electron ASAR Buffer/URL stat path is not admitted');return}
 let r=r0,s=s0
 if(jsTypeof(r)==='function'){s=r;r=jsObjectNew()}
 // options = { bigint: false, throwIfNoEntry: true } by default; null and
 // primitives become kEmptyObject; an object goes through getOptions.
 const observed=r.kind==='object'
 if(observed){
  const encoding=jsGet(r,'encoding')
  if(!(encoding.kind==='string'&&encoding.value==='buffer')){
   const checked=jsGet(r,'encoding')
   if(jsTruthy(checked)){
    if(checked.kind!=='string'){jsFault('t2p: Electron stat options.encoding of another type needs its original inspection');return}
    if(!knownEncoding(checked.value)){
     if(!plainQuoted(checked.value)){jsFault('t2p: Electron stat options.encoding diagnostic needs its original inspection');return}
     jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_VALUE',"The argument 'encoding' is invalid encoding. Received '"+checked.value+"'"));return
    }
   }
  }
  if(jsGet(r,'signal').kind!=='undefined'){jsFault('t2p: Electron stat options.signal needs the original AbortSignal protocol');return}
 }
 // makeStatsCallback(callback)
 if(jsTypeof(s)!=='function'){jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "cb" argument must be of type function. Received '+jsNodeReceived(s)));return}
 if(e.kind==='object'){jsFault('t2p: a function stat path needs its original path diagnostic');return}
 const validated=nodeFilesystemPath(e)
 let big=false,throwIfNoEntry=true
 if(observed){
  if(jsGet(r,'signal').kind!=='undefined'){jsFault('t2p: Electron stat options.signal needs the original AbortSignal protocol');return}
  const first=jsGet(r,'bigint'),second=jsGet(r,'bigint'),entry=jsGet(r,'throwIfNoEntry')
  // FSReqCallback and binding.stat each select BigIntStats only for true.
  big=(first.kind==='boolean'&&first.value)||(second.kind==='boolean'&&second.value)
  throwIfNoEntry=!(entry.kind==='boolean'&&!entry.value)
 } else if(r.kind!=='undefined')throwIfNoEntry=true
 if(big){jsFault('t2p: BigIntStats source values are not admitted');return}
 const callback=s
 nodeFilesystemStart()
 const request=hostFilesystemIdentityStart(validated,true)
 jsNodeFilesystemSubmitJob(request,():void=>{
  const reply:HostPathIdentityReply=hostFilesystemIdentityComplete(request)
  if(!reply.ready){jsFault('t2p: selected filesystem completion is not ready');return}
  if(reply.code==='ENOENT'&&!throwIfNoEntry){jsCall(callback,jsUndefined(),[jsNull(),jsUndefined()]);return}
  if(reply.code!==''){jsCall(callback,jsUndefined(),[nodeFilesystemErrorFrom(nodeRenameErrors,reply.code,validated,'stat',true)]);return}
  jsCall(callback,jsUndefined(),[jsNull(),nodeStatsFromIdentity(reply,true)])
 })
}
// ASAR's fs.lstat replaces Node 24.21's callback lstat for archive paths:
//   (t,e,r)=>{const s=splitPath(t);if("function"==typeof e&&(r=e,e={}),!s.isAsar)return c(t,e,r);...}
// where c is Node 24.21's
//   function lstat(path, options = { bigint: false }, callback) {
//     if (typeof options === 'function') { callback = options; options = kEmptyObject; }
//     callback = makeStatsCallback(callback);
//     path = getValidatedPath(path);
//     if (permission.isEnabled() && !permission.has('fs.read', path)) {...}
//     const req = new FSReqCallback(options.bigint);
//     req.oncomplete = callback;
//     binding.lstat(path, options.bigint, req); }
// Options are not normalized: an object is read as bigint, bigint after path
// validation, null throws on that read, and other primitives read undefined.
function asarLstat(t:JsValue,e0:JsValue,r0:JsValue):void {
 if(t.kind==='string'&&nodeFilesystemHasAsar(t.value)){jsFault('t2p: original Electron ASAR lstat is not admitted');return}
 if(t.kind==='object'&&jsTypeof(t)!=='function'){jsFault('t2p: Electron ASAR Buffer/URL lstat path is not admitted');return}
 let e=e0,r=r0
 if(jsTypeof(e)==='function'){r=e;e=jsObjectNew()}
 if(jsTypeof(r)!=='function'){jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "cb" argument must be of type function. Received '+jsNodeReceived(r)));return}
 if(t.kind==='object'){jsFault('t2p: a function lstat path needs its original path diagnostic');return}
 const validated=nodeFilesystemPath(t)
 let big=false
 if(e.kind!=='undefined'){
  // FSReqCallback and binding.lstat each select BigIntStats only for true.
  const first=jsGet(e,'bigint'),second=jsGet(e,'bigint')
  big=(first.kind==='boolean'&&first.value)||(second.kind==='boolean'&&second.value)
 }
 if(big){jsFault('t2p: BigIntStats source values are not admitted');return}
 const callback=r
 nodeFilesystemStart()
 const request=hostFilesystemIdentityStart(validated,false)
 jsNodeFilesystemSubmitJob(request,():void=>{
  const reply:HostPathIdentityReply=hostFilesystemIdentityComplete(request)
  if(!reply.ready){jsFault('t2p: selected filesystem completion is not ready');return}
  if(reply.code!==''){jsCall(callback,jsUndefined(),[nodeFilesystemErrorFrom(nodeRenameErrors,reply.code,validated,'lstat',true)]);return}
  jsCall(callback,jsUndefined(),[jsNull(),nodeStatsFromIdentity(reply,true)])
 })
}
// util.promisify(original): ArrayPrototypePush(args, callback), then
// ReflectApply(original, this, args); ASAR's arrows take the first three.
function electronStatCall(self:JsValue,args:JsValue[]):JsValue {return promisified(args,false)}
function electronLstatCall(self:JsValue,args:JsValue[]):JsValue {return promisified(args,true)}
function promisified(args:JsValue[],link:boolean):JsValue {
 const result=jsPromiseCapability()
 const settle=jsFunctionWithArity('',0,(receiver:JsValue,values:JsValue[]):JsValue=>{
  const error=jsArg(values,0)
  if(jsTruthy(error))jsCall(result.reject,jsUndefined(),[error])
  else jsCall(result.resolve,jsUndefined(),[jsArg(values,1)])
  return jsUndefined()
 })
 try{
  const all:JsValue[]=[]
  for(let i=0;i<args.length;i++)all.push(args[i])
  all.push(settle)
  if(link)asarLstat(jsArg(all,0),jsArg(all,1),jsArg(all,2))
  else asarStat(jsArg(all,0),jsArg(all,1),jsArg(all,2))
 }catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
 return result.promise
}
let electronCallbackValue:JsValue=jsUndefined()
/** node:fs stat under Electron run as Node: ASAR's (e,r,s) arrow. */
export function jsElectronNodeStatCallbackBinding():JsValue {
 if(electronCallbackValue.kind==='undefined')electronCallbackValue=jsSourceCallable('',3,electronNodeStatCallbackText,false,true,
  (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{asarStat(jsArg(args,0),jsArg(args,1),jsArg(args,2));return jsUndefined()})
 return electronCallbackValue
}
let electronStatValue:JsValue=jsUndefined()
export function jsElectronNodeStatBinding():JsValue {
 if(electronStatValue.kind==='undefined'){
  // promisify copies the ASAR arrow's length 3 and empty name onto an ordinary
  // strict function and adds Symbol.for('nodejs.util.promisify.custom').
  const value=jsSourceCallable('',3,electronNodeStatText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>electronStatCall(self,args))
  if(value.kind==='object')defineDataKey(value.value,jsRegisteredSymbol('nodejs.util.promisify.custom'),value,false,false,true)
  electronStatValue=value
 }
 return electronStatValue
}
let electronLstatValue:JsValue=jsUndefined()
/** fs/promises lstat under Electron run as Node: util.promisify(fs.lstat), the same promisify text as stat. */
export function jsElectronNodeLstatBinding():JsValue {
 if(electronLstatValue.kind==='undefined'){
  const value=jsSourceCallable('',3,electronNodeStatText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>electronLstatCall(self,args))
  if(value.kind==='object')defineDataKey(value.value,jsRegisteredSymbol('nodejs.util.promisify.custom'),value,false,false,true)
  electronLstatValue=value
 }
 return electronLstatValue
}
