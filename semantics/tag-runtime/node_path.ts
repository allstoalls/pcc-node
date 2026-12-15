'use t2 static'
import {type JsValue,type JsNamespaceBinding,jsUndefined,jsArg,jsString,jsBoolean,jsFault,jsThrow,jsTypeErrorClass,jsSourceCallable,jsNamespaceNew,jsObjectNew,defineData} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {hostProcessPlatform,hostProcessWorkingDirectory} from './host_process.ts'
import {nodePathMethods} from './node_path_metadata.ts'
import {posixNormalize,posixJoin,posixResolvedPath,posixIsAbsolute,posixDirname,posixBasename,posixExtname} from './posix_path.ts'

interface PathBinding {name:string;value:JsValue}
const values:PathBinding[]=[]
function pathString(value:JsValue,name:string):string {
 if(value.kind==='string')return value.value
 jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "'+name+'" argument must be of type string. Received '+jsNodeReceived(value)))
 return ''
}
// posix.resolve over already validated parts, scanning from the right.
export function nodePosixResolve(parts:string[]):string {
 let joined='',absolute=false
 for(let i=parts.length-1;i>=0&&!absolute;i--){
  const part=parts[i]
  if(part!==''){joined=part+'/'+joined;absolute=posixIsAbsolute(part)}
 }
 if(!absolute){
  const platform=hostProcessPlatform()
  if(platform!=='macos'&&platform!=='linux'){jsFault('t2p: POSIX resolve needs its executing-provider cwd conversion');return ''}
  joined=hostProcessWorkingDirectory()+'/'+joined
 }
 return posixResolvedPath(joined)
}
declare function utf16UnitsIntrinsic(value:string):number[]
declare function utf16StringIntrinsic(units:number[],low:number,high:number):string
/** Node's posix.relative(from, to) on validated strings. Its canonical home is
 * pcc-node's semantics/posix_path.ts, which does not carry it yet. */
function relative(fromText:string,toText:string):string {
 if(fromText===toText)return ''
 const from=utf16UnitsIntrinsic(nodePosixResolve([fromText])),to=utf16UnitsIntrinsic(nodePosixResolve([toText]))
 if(from.length===to.length){let same=true;for(let k=0;k<from.length;k++)if(from[k]!==to[k]){same=false;break}if(same)return ''}
 const fromStart=1,fromEnd=from.length,fromLen=fromEnd-fromStart,toStart=1,toLen=to.length-toStart
 const length=fromLen<toLen?fromLen:toLen
 let lastCommonSep=-1,i=0
 for(;i<length;i++){
  const code=from[fromStart+i]
  if(code!==to[toStart+i])break
  else if(code===47)lastCommonSep=i
 }
 if(i===length){
  if(toLen>length){
   if(to[toStart+i]===47)return utf16StringIntrinsic(to,toStart+i+1,to.length)
   if(i===0)return utf16StringIntrinsic(to,toStart+i,to.length)
  }else if(fromLen>length){
   if(from[fromStart+i]===47)lastCommonSep=i
   else if(i===0)lastCommonSep=0
  }
 }
 let out=''
 for(i=fromStart+lastCommonSep+1;i<=fromEnd;++i){
  if(i===fromEnd||from[i]===47)out+=out.length===0?'..':'/..'
 }
 return out+utf16StringIntrinsic(to,toStart+lastCommonSep,to.length)
}
/** Node's posix.parse(path) on a validated string: { root, dir, base, ext,
 * name } in literal order, scanning the last component from the right. */
function parse(path:string):JsValue {
 const u=utf16UnitsIntrinsic(path)
 let root='',dir='',base='',ext='',name=''
 if(u.length>0){
  const isAbsolute=u[0]===47
  let start=0
  if(isAbsolute){root='/';start=1}
  let startDot=-1,startPart=0,end=-1,matchedSlash=true,preDotState=0
  for(let i=u.length-1;i>=start;--i){
   const code=u[i]
   if(code===47){
    if(!matchedSlash){startPart=i+1;break}
    continue
   }
   if(end===-1){matchedSlash=false;end=i+1}
   if(code===46){
    if(startDot===-1)startDot=i
    else if(preDotState!==1)preDotState=1
   }else if(startDot!==-1)preDotState=-1
  }
  if(end!==-1){
   const first=startPart===0&&isAbsolute?1:startPart
   if(startDot===-1||preDotState===0||(preDotState===1&&startDot===end-1&&startDot===startPart+1)){
    base=utf16StringIntrinsic(u,first,end);name=base
   }else{
    name=utf16StringIntrinsic(u,first,startDot)
    base=utf16StringIntrinsic(u,first,end)
    ext=utf16StringIntrinsic(u,startDot,end)
   }
  }
  if(startPart>0)dir=utf16StringIntrinsic(u,0,startPart-1)
  else if(isAbsolute)dir='/'
 }
 const result=jsObjectNew()
 if(result.kind!=='object')return jsFault('t2p: missing Node path.parse result object')
 defineData(result.value,'root',jsString(root),true,true,true)
 defineData(result.value,'dir',jsString(dir),true,true,true)
 defineData(result.value,'base',jsString(base),true,true,true)
 defineData(result.value,'ext',jsString(ext),true,true,true)
 defineData(result.value,'name',jsString(name),true,true,true)
 return result
}
export function jsNodePathCall(name:string,args:JsValue[]):JsValue {
 // posix.toNamespacedPath is a non-op that returns its argument unvalidated.
 if(name==='toNamespacedPath')return jsArg(args,0)
 if(name==='join'){
  const parts:string[]=[]
  for(let i=0;i<args.length;i++)parts.push(pathString(args[i],'path'))
  return jsString(posixJoin(parts))
 }
 if(name==='resolve'){
  const parts:string[]=[]
  for(let i=0;i<args.length;i++)parts.push('')
  for(let i=args.length-1;i>=0;i--){parts[i]=pathString(args[i],'paths['+i+']');if(parts[i]!==''&&posixIsAbsolute(parts[i]))break}
  return jsString(nodePosixResolve(parts))
 }
 if(name==='relative'){
  const from=pathString(jsArg(args,0),'from'),to=pathString(jsArg(args,1),'to')
  return jsString(relative(from,to))
 }
 if(name==='basename'){
  const raw=jsArg(args,1)
  const suffix=raw.kind==='undefined'?'':pathString(raw,'suffix')
  return jsString(posixBasename(pathString(jsArg(args,0),'path'),suffix))
 }
 const path=pathString(jsArg(args,0),'path')
 if(name==='normalize')return jsString(posixNormalize(path))
 if(name==='dirname')return jsString(posixDirname(path))
 if(name==='extname')return jsString(posixExtname(path))
 if(name==='isAbsolute')return jsBoolean(posixIsAbsolute(path))
 if(name==='parse')return parse(path)
 return jsFault('t2p: Node POSIX path operation needs its source runtime: '+name)
}
export function jsNodePathBinding(name:string,explicitPosix:boolean):JsValue {
 if(!explicitPosix)requirePosixHost()
 if(name==='sep')return jsString('/')
 if(name==='delimiter')return jsString(':')
 for(let i=0;i<values.length;i++)if(values[i].name===name)return values[i].value
 for(let i=0;i<nodePathMethods.length;i++){
  const method=nodePathMethods[i]
  if(method.key!==name)continue
  const value=jsSourceCallable(method.name,method.length,method.text,method.constructible,true,
   (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsNodePathCall(name,args))
  if(value.kind==='object')value.value.constructBoundary='node:path.'+name+' requires its original nonconstructor diagnostic'
  values.push({name,value});return value
 }
 return jsFault('t2p: missing native Node path callable metadata: '+name)
}

// Node's builtin ESM namespace for node:path: the module's export keys plus
// default, sorted by the namespace; values read the source bindings. Exports
// without an admitted source runtime refuse when read.
const pathModuleKeys:string[]=['resolve','normalize','isAbsolute','join','relative','toNamespacedPath','dirname','basename','extname','format','parse','matchesGlob','sep','delimiter','win32','posix','_makeLong','default']
const admittedKeys:string[]=['resolve','normalize','isAbsolute','join','relative','toNamespacedPath','dirname','basename','extname','parse','sep','delimiter']
interface PathNamespace {posix:boolean;value:JsValue}
const pathNamespaces:PathNamespace[]=[]
function admitted(name:string):boolean {for(let i=0;i<admittedKeys.length;i++)if(admittedKeys[i]===name)return true;return false}
let posixModule:JsValue=jsUndefined()
function requirePosixHost():void {
 const platform=hostProcessPlatform()
 if(platform!=='macos'&&platform!=='linux')jsFault('t2p: default node:path requires its non-POSIX platform profile')
}
/** The platform-selected default and node:path/posix share one mutable object on
 * POSIX. Keep the captured own-key order, including unimplemented operations. */
export function jsNodePathModule(explicitPosix:boolean,winSource:string):JsValue {
 if(!explicitPosix)requirePosixHost()
 if(posixModule.kind!=='undefined')return posixModule
 const value=jsObjectNew()
 if(value.kind!=='object')return jsFault('t2p: missing Node path module object')
 posixModule=value
 for(let i=0;i<pathModuleKeys.length;i++){
  const key=pathModuleKeys[i]
  if(key==='default')continue
  if(admitted(key))defineData(value.value,key,jsNodePathBinding(key,true),true,true,true)
  else if(key==='posix')defineData(value.value,key,value,true,true,true)
  else if(key==='win32'&&winSource!=='')defineData(value.value,key,jsNodeWin32Path(winSource),true,true,true)
  else value.value.props.push({key:jsString(key),value:jsUndefined(),getter:jsUndefined(),setter:jsUndefined(),accessor:false,enumerable:true,writable:true,configurable:true,unimplemented:'node:path.'+key})
 }
 return value
}
function namespaceBinding(name:string,explicitPosix:boolean,winSource:string):JsNamespaceBinding {
 if(name==='default'||name==='posix')return {key:name,read:():JsValue=>jsNodePathModule(explicitPosix,winSource),initialized:():boolean=>true}
 if(name==='win32'&&winSource!=='')return {key:name,read:():JsValue=>jsNodeWin32Path(winSource),initialized:():boolean=>true}
 if(admitted(name))return {key:name,read:():JsValue=>jsNodePathBinding(name,explicitPosix),initialized:():boolean=>true}
 return {key:name,read:():JsValue=>jsFault('t2p: node:path.'+name+' in the module namespace needs its source runtime'),initialized:():boolean=>true}
}
export function jsNodePathNamespace(explicitPosix:boolean,winSource:string):JsValue {
 for(let i=0;i<pathNamespaces.length;i++)if(pathNamespaces[i].posix===explicitPosix)return pathNamespaces[i].value
 const bindings:JsNamespaceBinding[]=[]
 for(let i=0;i<pathModuleKeys.length;i++)bindings.push(namespaceBinding(pathModuleKeys[i],explicitPosix,winSource))
 const value=jsNamespaceNew(bindings)
 pathNamespaces.push({posix:explicitPosix,value})
 return value
}

let windowsPath=jsUndefined()
function winRoot(value:JsValue):boolean{
 const path=utf16UnitsIntrinsic(pathString(value,'path'))
 if(path.length===0)return false
 if(path[0]===47||path[0]===92)return true
 const letter=path[0]>=65&&path[0]<=90||path[0]>=97&&path[0]<=122
 return path.length>2&&letter&&path[1]===58&&(path[2]===47||path[2]===92)
}
/** The explicit win32 object is available on POSIX too. Hosts use its root
 * predicate when validating plugin paths. All native data slots retain order.
 * Observing an unimplemented function retains its own named boundary. */
export function jsNodeWin32Path(source:string):JsValue{
 if(windowsPath.kind!=='undefined')return windowsPath
 windowsPath=jsObjectNew()
 if(windowsPath.kind!=='object')return jsFault('t2p: missing Node path.win32 object')
 const method=jsSourceCallable('isAbsolute',1,source,false,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsBoolean(winRoot(jsArg(args,0))))
 for(let i=0;i<pathModuleKeys.length;i++){
  const k=pathModuleKeys[i]
  if(k==='default')continue
  if(k==='isAbsolute')defineData(windowsPath.value,k,method,true,true,true)
  else if(k==='sep')defineData(windowsPath.value,k,jsString('\\'),true,true,true)
  else if(k==='delimiter')defineData(windowsPath.value,k,jsString(';'),true,true,true)
  else if(k==='win32')defineData(windowsPath.value,k,windowsPath,true,true,true)
  else if(k==='posix')defineData(windowsPath.value,k,jsNodePathModule(true,source),true,true,true)
  else windowsPath.value.props.push({key:jsString(k),value:jsUndefined(),getter:jsUndefined(),setter:jsUndefined(),accessor:false,enumerable:true,writable:true,configurable:true,unimplemented:'Node path.win32.'+k})
 }
 return windowsPath
}
