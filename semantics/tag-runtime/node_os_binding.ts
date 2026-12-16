'use t2 static'
// node:os homedir, type, release, tmpdir and constants for Electron 44.7.0 run as Node 24.21.0 (the Harness
// backend). Node 24.21's os module exports
//   homedir: getCheckedFunction(_getHomeDirectory), i.e. hideStackFrames(function
//     checkError() { const ctx = {}; const ret = fn(ctx);
//       if (ret === undefined) throw new ERR_SYSTEM_ERROR.HideStackFramesError(ctx); return ret; })
//   type: getOSType = () => type, the sysname captured from uname at module load,
// each with getHomeDirectory[SymbolToPrimitive] = () => getHomeDirectory() (and
// likewise for getOSType). The native _getHomeDirectory is libuv's uv_os_homedir:
// HOME from the process environment when it is set, even empty, otherwise the
// passwd entry's directory, which keeps a named boundary here.
//   tmpdir: function tmpdir() returning getTempDir() || '/tmp' off Windows, where
//     internalBinding('credentials').getTempDir reads TMPDIR, TMP and TEMP (the
//     first non-empty value, through process.env writes) and drops one trailing
//     '/' from a value longer than one unit; tmpdir[SymbolToPrimitive] = () => tmpdir().
import {type JsValue,jsUndefined,jsString,jsNumber,jsNull,jsFault,jsSourceCallable,defineData,defineDataKey,jsWellKnownSymbol,newObject,jsObjectValue,jsFreezeIntrinsic} from './core.ts'
import {hostProcessEnvironment,hostProcessPlatform,hostOperatingSystemRelease} from './host_process.ts'
import {nodeOsHomedirText,nodeOsHomedirCheckText,nodeOsHomedirPrimitiveText,nodeOsTypeText,nodeOsTypePrimitiveText,nodeOsReleaseText,nodeOsReleasePrimitiveText,nodeOsTmpdirText,nodeOsTmpdirPrimitiveText,
 type NodeOsConstantRow,nodeOsConstantsPlatform,nodeOsUdpReuseAddr,nodeOsConstantsDlopen,nodeOsConstantsErrno,nodeOsConstantsSignals,nodeOsConstantsPriority} from './node_os_metadata.ts'
declare function utf16UnitsIntrinsic(value:string):number[]
declare function utf16StringIntrinsic(units:number[],low:number,high:number):string

function homedir():JsValue {
 // uv_os_homedir reads the environment the process sees, including process.env writes.
 const home=hostProcessEnvironment('HOME')
 if(home.present)return jsString(home.value)
 return jsFault('t2p: os.homedir without HOME needs the passwd home directory query')
}
function osType():JsValue {
 const platform=hostProcessPlatform()
 if(platform==='macos')return jsString('Darwin')
 if(platform==='linux')return jsString('Linux')
 return jsFault('t2p: os.type needs the executing platform\'s uname sysname')
}
function tmpdir():JsValue {
 // Windows reads TEMP, TMP and SystemRoot/windir case-insensitively; keep it named.
 if(hostProcessPlatform()==='windows')return jsFault('t2p: os.tmpdir on Windows needs case-insensitive TEMP, TMP and SystemRoot lookup')
 const names=['TMPDIR','TMP','TEMP']
 for(let i=0;i<names.length;i++){
  const value=hostProcessEnvironment(names[i])
  if(value.present&&value.value!==''){
   const units=utf16UnitsIntrinsic(value.value)
   if(units.length>1&&units[units.length-1]===47)return jsString(utf16StringIntrinsic(units,0,units.length-1))
   return jsString(value.value)
  }
 }
 return jsString('/tmp')
}
let homedirValue:JsValue=jsUndefined()
let tmpdirValue:JsValue=jsUndefined()
let typeValue:JsValue=jsUndefined()
function homedirBinding():JsValue {
 if(homedirValue.kind==='undefined'){
  const value=jsSourceCallable('wrappedFn',0,nodeOsHomedirText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>homedir())
  const check=jsSourceCallable('checkError',0,nodeOsHomedirCheckText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>homedir())
  const primitive=jsSourceCallable('',0,nodeOsHomedirPrimitiveText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>homedir())
  if(value.kind==='object'){
   defineData(value.value,'withoutStackTrace',check,true,true,true)
   defineDataKey(value.value,jsWellKnownSymbol('toPrimitive'),primitive,true,true,true)
  }
  homedirValue=value
 }
 return homedirValue
}
function typeBinding():JsValue {
 if(typeValue.kind==='undefined'){
  const value=jsSourceCallable('getOSType',0,nodeOsTypeText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>osType())
  const primitive=jsSourceCallable('',0,nodeOsTypePrimitiveText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>osType())
  if(value.kind==='object')defineDataKey(value.value,jsWellKnownSymbol('toPrimitive'),primitive,true,true,true)
  typeValue=value
 }
 return typeValue
}
// os.constants: a null-prototype object with read-only UV_UDP_REUSEADDR, then
// writable, configurable null-prototype tables of read-only numbers (signals
// frozen). The values are the captured platform's; others keep a boundary.
let constantsValue:JsValue=jsUndefined()
function constantTable(rows:NodeOsConstantRow[],frozen:boolean):JsValue {
 const table=newObject(jsNull(),{kind:'ordinary'})
 for(let i=0;i<rows.length;i++)defineData(table,rows[i].name,jsNumber(rows[i].value),true,false,false)
 const value=jsObjectValue(table)
 if(frozen)jsFreezeIntrinsic(value)
 return value
}
function constantsBinding():JsValue {
 if(constantsValue.kind==='undefined'){
  const platform=hostProcessPlatform()
  if(platform!=='macos'||nodeOsConstantsPlatform!=='darwin')return jsFault('t2p: os.constants needs the '+platform+' native constant tables')
  const constants=newObject(jsNull(),{kind:'ordinary'})
  defineData(constants,'UV_UDP_REUSEADDR',jsNumber(nodeOsUdpReuseAddr),true,false,false)
  defineData(constants,'dlopen',constantTable(nodeOsConstantsDlopen,false),true,true,true)
  defineData(constants,'errno',constantTable(nodeOsConstantsErrno,false),true,true,true)
  defineData(constants,'signals',constantTable(nodeOsConstantsSignals,true),true,true,true)
  defineData(constants,'priority',constantTable(nodeOsConstantsPriority,false),true,true,true)
  constantsValue=jsObjectValue(constants)
 }
 return constantsValue
}
function tmpdirBinding():JsValue {
 if(tmpdirValue.kind==='undefined'){
  const value=jsSourceCallable('tmpdir',0,nodeOsTmpdirText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>tmpdir())
  const primitive=jsSourceCallable('',0,nodeOsTmpdirPrimitiveText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>tmpdir())
  if(value.kind==='object')defineDataKey(value.value,jsWellKnownSymbol('toPrimitive'),primitive,true,true,true)
  tmpdirValue=value
 }
 return tmpdirValue
}
// release: getOSRelease = () => release, uname's release.
let releaseValue:JsValue=jsUndefined()
function osRelease():JsValue {return jsString(hostOperatingSystemRelease())}
function releaseBinding():JsValue {
 if(releaseValue.kind==='undefined'){
  const value=jsSourceCallable('getOSRelease',0,nodeOsReleaseText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>osRelease())
  const primitive=jsSourceCallable('',0,nodeOsReleasePrimitiveText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>osRelease())
  if(value.kind==='object')defineDataKey(value.value,jsWellKnownSymbol('toPrimitive'),primitive,true,true,true)
  releaseValue=value
 }
 return releaseValue
}
export function jsElectronNodeOsBinding(name:string):JsValue {
 if(name==='homedir')return homedirBinding()
 if(name==='tmpdir')return tmpdirBinding()
 if(name==='constants')return constantsBinding()
 if(name==='type')return typeBinding()
 if(name==='release')return releaseBinding()
 return jsFault('t2p: node:os.'+name+' is not translated yet')
}
