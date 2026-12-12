'use t2 static'
// node:os homedir and type for Electron 44.7.0 run as Node 24.21.0 (the Harness
// backend). Node 24.21's os module exports
//   homedir: getCheckedFunction(_getHomeDirectory), i.e. hideStackFrames(function
//     checkError() { const ctx = {}; const ret = fn(ctx);
//       if (ret === undefined) throw new ERR_SYSTEM_ERROR.HideStackFramesError(ctx); return ret; })
//   type: getOSType = () => type, the sysname captured from uname at module load,
// each with getHomeDirectory[SymbolToPrimitive] = () => getHomeDirectory() (and
// likewise for getOSType). The native _getHomeDirectory is libuv's uv_os_homedir:
// HOME from the process environment when it is set, even empty, otherwise the
// passwd entry's directory, which keeps a named boundary here.
import {type JsValue,jsUndefined,jsString,jsFault,jsSourceCallable,defineData,defineDataKey,jsWellKnownSymbol} from './core.ts'
import {hostProcessEnvironment,hostProcessPlatform} from './host_process.ts'
import {nodeOsHomedirText,nodeOsHomedirCheckText,nodeOsHomedirPrimitiveText,nodeOsTypeText,nodeOsTypePrimitiveText} from './node_os_metadata.ts'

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
let homedirValue:JsValue=jsUndefined()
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
export function jsElectronNodeOsBinding(name:string):JsValue {
 if(name==='homedir')return homedirBinding()
 if(name==='type')return typeBinding()
 return jsFault('t2p: node:os.'+name+' is not translated yet')
}
