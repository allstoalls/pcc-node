'use t2 static'
// Synchronous createRequire().resolve uses the caller's supplied parent.
// All file paths are resolved against the executing deployment.
import {JsValue,jsBoolean,jsUndefined,jsNull,jsString,jsArg,jsGet,jsSet,jsCall,jsConstruct,jsTruthy,jsToString,jsStrictEqual,
 jsObjectValue,newObject,jsSourceCallable,jsFreezeIntrinsic,jsArrayNew,jsFunctionPropertyBoundary,defineData,
 jsFunctionWithArity,jsTypeErrorClass,jsThrow,jsThrowTypeError,jsFault} from './core.ts'
import {nodeRequireText,nodeRequireResolveText,resolveContextText,cjsConditions,nodeBuiltinModules} from './node_module_hooks_metadata.ts'
import {requireDefaultNodeHooks,hasNodeResolveHooks,nodeResolveWithHooks} from './node_module_hooks.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {nodePosixFileHref,nodeFilePathFromArgs,jsNodeURLGlobal} from './node_file_url.ts'
import {nodeRealpathSyncCall} from './node_realpath.ts'
import {posixIsAbsolute,posixDirname,posixExtname,posixJoin,posixResolvedPath} from './posix_path.ts'
import {nodeAsarEntry} from './node_asar.ts'
import {hostFilesystemPathTypeSync} from './host_filesystem.ts'
import {jsElectronNodeFsSyncBinding} from './node_fs_sync.ts'
import {jsJsonParse} from './json.ts'
import {jsNativeAddon} from './native_addons.ts'
import {nodeDeployedFile} from './node_module_location.ts'
import {inspectPrimitive} from './console.ts'
declare function utf16UnitsIntrinsic(value:string):number[]
declare function utf16StringIntrinsic(units:number[],a:number,b:number):string
let binding:JsValue=jsUndefined(),conditions:JsValue=jsUndefined(),contextCtor:JsValue=jsUndefined()

function prefix(text:string,start:string):boolean {
 const input=utf16UnitsIntrinsic(text),begin=utf16UnitsIntrinsic(start)
 if(input.length<begin.length)return false
 for(let i=0;i<begin.length;i++)if(input[i]!==begin[i])return false
 return true
}
function builtin(spec:string):string {
 const prefixed=prefix(spec,'node:')
 for(let i=0;i<nodeBuiltinModules.length;i++){
  const name=nodeBuiltinModules[i]
  if(name===spec){
   if(!prefixed)return name
   const u=utf16UnitsIntrinsic(name)
   return utf16StringIntrinsic(u,5,u.length)
  }
  if(prefixed&&!prefix(name,'node:')&&spec==='node:'+name)return name
 }
 return ''
}
function defaultConditions():JsValue {
 if(conditions.kind==='undefined'){
  const items:JsValue[]=[]
  for(let i=0;i<cjsConditions.length;i++)items.push(jsString(cjsConditions[i]))
  conditions=jsFreezeIntrinsic(jsArrayNew(items))
 }
 return conditions
}
function makeContext(parentURL:string):JsValue {
 if(contextCtor.kind==='undefined'){
  contextCtor=jsSourceCallable('ModuleResolveContext',3,resolveContextText,true,true,
   (c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
    if(t.kind==='undefined')return jsThrowTypeError("Class constructor ModuleResolveContext cannot be invoked without 'new'")
    jsSet(self,'parentURL',jsArg(args,0));jsSet(self,'importAttributes',jsArg(args,1));jsSet(self,'conditions',jsArg(args,2))
    return self
   })
  if(contextCtor.kind==='object')defineData(contextCtor.value,'prototype',jsGet(contextCtor,'prototype'),false,false,false)
 }
 return jsConstruct(contextCtor,[jsString(parentURL),jsUndefined(),defaultConditions()])
}
function readManifest(file:string):JsValue {
 return jsJsonParse(jsToString(jsCall(jsElectronNodeFsSyncBinding('readFileSync'),jsUndefined(),[jsString(file),jsString('utf8')])),jsUndefined())
}
/** LOAD_NODE_MODULES for name/subpath: the first ancestor node_modules that holds
 * the package. Exports maps, main fields, self references and global folders
 * keep their named boundary. */
function packageFile(request:string,parent:string):string {
 const u=utf16UnitsIntrinsic(request),scoped=u.length>0&&u[0]===64
 let end=0,slashes=0
 while(end<u.length){
  if(u[end]===47){slashes++;if(slashes===(scoped?2:1))break}
  end++
 }
 if(end>=u.length-1){jsFault('t2p: require.resolve of a package entry needs its deployed package resolution graph');return ''}
 const name=utf16StringIntrinsic(u,0,end),subpath=utf16StringIntrinsic(u,end+1,u.length)
 let directory=posixDirname(parent),scope=false
 for(;;){
  if(!scope&&hostFilesystemPathTypeSync(posixJoin([directory,'package.json'])).count===2){
   scope=true
   if(jsStrictEqual(jsGet(readManifest(posixJoin([directory,'package.json'])),'name'),jsString(name))){jsFault('t2p: require.resolve of its own package needs the deployed exports map');return ''}
  }
  const base=utf16UnitsIntrinsic(directory),tail=utf16UnitsIntrinsic('/node_modules')
  let inside=base.length>=tail.length
  for(let i=0;inside&&i<tail.length;i++)if(base[base.length-tail.length+i]!==tail[i])inside=false
  if(!inside){
   const root=posixJoin([directory,'node_modules',name]),manifest=posixJoin([root,'package.json'])
   if(hostFilesystemPathTypeSync(manifest).count===2){
    if(jsGet(readManifest(manifest),'exports').kind!=='undefined'){jsFault('t2p: require.resolve through a package exports map needs its deployed resolution graph');return ''}
    return posixJoin([root,subpath])
   }
  }
  const up=posixDirname(directory)
  if(up===directory)break
  directory=up
 }
 jsFault('t2p: require.resolve package search needs a deployed package: '+name);return ''
}
function filename(spec:JsValue,parent:string,options:JsValue):string {
 if(spec.kind!=='string'){jsFault('t2p: rewritten require.resolve specifier needs Node request validation');return ''}
 if(builtin(spec.value)!=='')return spec.value
 if(options.kind!=='undefined'&&options.kind!=='null'){jsFault('t2p: require.resolve options need the paths lookup protocol');return ''}
 let target=spec.value
 if(!posixIsAbsolute(target)){
  if(!prefix(target,'./')&&!prefix(target,'../'))target=packageFile(target,parent)
  else target=posixJoin([posixDirname(parent),target])
 }
 const spelling=utf16UnitsIntrinsic(spec.value)
 let last=spelling.length
 while(last>0&&spelling[last-1]!==47)last--
 const leaf=utf16StringIntrinsic(spelling,last,spelling.length)
 if(leaf===''||leaf==='.'||leaf==='..'){jsFault('t2p: require.resolve directory needs package or index lookup');return ''}
 target=posixResolvedPath(target)
 const archive=nodeAsarEntry(target)
 const matched=archive.archive!==''?archive.file:hostFilesystemPathTypeSync(target).count===2
 if(!matched){jsFault('t2p: require.resolve needs a matched deployed regular file or its original extension/package search');return ''}
 return jsToString(nodeRealpathSyncCall([jsString(target)],true))
}
function resolveRequest(parent:string,parentURL:string,args:JsValue[]):JsValue {
 const request=jsArg(args,0),options=jsArg(args,1)
 if(request.kind!=='string')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "request" argument must be of type string. Received '+jsNodeReceived(request)))
 if(!hasNodeResolveHooks())return jsString(filename(request,parent,options))
 const context=makeContext(parentURL)
 const leaf=jsFunctionWithArity('defaultResolve',2,
  (self:JsValue,argv:JsValue[]):JsValue=>{
   const selected=jsGet(jsArg(argv,1),'conditions')
   if(selected.kind!=='undefined'&&!jsStrictEqual(selected,defaultConditions()))
    return jsFault('t2p: changed CommonJS conditions require the deployed package resolver')
   const file=filename(jsArg(argv,0),parent,options),id=builtin(file)
   const result=jsObjectValue(newObject(jsNull(),{kind:'ordinary'}))
   jsSet(result,'url',jsString(id===''?nodePosixFileHref(file):'node:'+id));jsSet(result,'format',jsUndefined())
   return result
  })
 const result=nodeResolveWithHooks(request,context,leaf),url=jsGet(result,'url')
 if(url.kind!=='string')return jsFault('t2p: expected validated resolve URL')
 if(url.value===request.value&&prefix(request.value,'node:'))return request
 const id=builtin(url.value)
 if(id!=='')return jsString(id)
 if(prefix(url.value,'file://'))return nodeFilePathFromArgs([url])
 return url
}
// One CommonJS cache per linked loader. Resolved aliases share a parsed value.
// Only successfully loaded requests enter either index.
let manifests:JsValue=jsUndefined(),directories:JsValue=jsUndefined()
function dictionary():JsValue {return jsObjectValue(newObject(jsNull(),{kind:'ordinary'}))}
/** Module._extensions['.node']: process.dlopen of a recognized addon package. */
function requireAddon(parent:string,id:JsValue):JsValue {
 requireDefaultNodeHooks()
 const file=filename(id,parent,jsUndefined()),directory=posixDirname(posixDirname(file)),manifest=posixJoin([directory,'package.json'])
 if(hostFilesystemPathTypeSync(manifest).count!==2)return jsFault('t2p: a native addon needs its package manifest: '+file)
 const name=jsGet(readManifest(manifest),'name')
 const u=utf16UnitsIntrinsic(file)
 const value=name.kind==='string'?jsNativeAddon(name.value,utf16StringIntrinsic(u,utf16UnitsIntrinsic(directory).length+1,u.length)):jsUndefined()
 if(value.kind==='undefined')return jsFault('t2p: this native addon has no translated provider: '+file)
 return value
}
function requireJson(parent:string,args:JsValue[]):JsValue {
 const id=jsArg(args,0)
 if(id.kind!=='string')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "id" argument must be of type string. Received '+jsNodeReceived(id)))
 const spec=id.value
 if(spec==='')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_VALUE',"The argument 'id' must be a non-empty string. Received ''"))
 if(posixExtname(spec)==='.node'&&posixIsAbsolute(spec))return requireAddon(parent,id)
 if(posixExtname(spec)!=='.json'||(!posixIsAbsolute(spec)&&!prefix(spec,'./')&&!prefix(spec,'../')))
  return jsFault('t2p: createRequire loading needs the translated module target map')
 requireDefaultNodeHooks()
 if(manifests.kind==='undefined'){manifests=dictionary();directories=dictionary()}
 const dir=posixDirname(parent)
 let requests=jsGet(directories,dir)
 if(requests.kind!=='undefined'){
  const cached=jsGet(requests,spec)
  if(cached.kind!=='undefined')return cached
 }
 const file=filename(id,parent,jsUndefined())
 if(posixExtname(file)!=='.json'||nodeAsarEntry(file).archive!=='')
  return jsFault('t2p: CommonJS JSON loading needs a deployed regular JSON file')
 let value=jsGet(manifests,file)
 if(value.kind==='undefined'){
  const content=jsCall(jsElectronNodeFsSyncBinding('readFileSync'),jsUndefined(),[jsString(file),jsString('utf8')])
  if(content.kind!=='string')return jsFault('t2p: CommonJS JSON source must decode to text')
  let text=content.value
  const units=utf16UnitsIntrinsic(text)
  if(units.length>0&&units[0]===65279)text=utf16StringIntrinsic(units,1,units.length)
  try {value=jsJsonParse(text,jsUndefined())}
  catch(error){
   const reason=error as JsValue
   jsSet(reason,'message',jsString(file+': '+jsToString(jsGet(reason,'message'))))
   return jsThrow(reason)
  }
  jsSet(manifests,file,value)
 }
 if(requests.kind==='undefined'){requests=dictionary();jsSet(directories,dir,requests)}
 jsSet(requests,spec,value)
 return value
}
// A wrapper and createRequire observe the same file, request cache and errors.
export function jsNodeCommonJsJson(relativeParent:string,specifier:string):JsValue {
 const parent=nodeDeployedFile(relativeParent)
 if(parent==='')return jsFault('t2p: CommonJS JSON needs a deployed module directory')
 return requireJson(parent,[jsString(specifier)])
}
function invalidParent(value:JsValue):JsValue {
 if(value.kind==='object')return jsFault('t2p: invalid createRequire filename needs Node object inspection')
 return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_VALUE',
  "The argument 'filename' must be a file URL object, file URL string, or absolute path string. Received "+inspectPrimitive(value,10000,0)))
}
function create(callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue {
 const input=jsArg(args,0)
 let file='',url=''
 if(input.kind==='string'&&posixIsAbsolute(input.value))file=input.value
 else{
  if(input.kind!=='string'&&(input.kind!=='object'||!jsTruthy(jsGet(input,'href'))||!jsTruthy(jsGet(input,'protocol'))||jsGet(input,'auth').kind!=='undefined'||jsGet(input,'path').kind!=='undefined'))return invalidParent(input)
  try {
   const location=jsConstruct(jsNodeURLGlobal(),[input])
   file=jsToString(nodeFilePathFromArgs([location]));url=jsToString(jsGet(location,'href'))
  } catch(error){return invalidParent(input)}
 }
 const u=utf16UnitsIntrinsic(file)
 if(u.length>0&&u[u.length-1]===47)file=posixJoin([file,'noop.js'])
 if(url==='')url=nodePosixFileHref(file)
 const req=jsSourceCallable('require',1,nodeRequireText,true,true,
  (c:JsValue,t:JsValue,r:JsValue,argv:JsValue[]):JsValue=>requireJson(file,argv))
 const resolve=jsSourceCallable('resolve',2,nodeRequireResolveText,true,true,
  (c:JsValue,t:JsValue,r:JsValue,argv:JsValue[]):JsValue=>resolveRequest(file,url,argv))
 jsFunctionPropertyBoundary(resolve,'require.resolve',['paths'])
 if(req.kind==='object')defineData(req.value,'resolve',resolve,true,true,true)
 return jsFunctionPropertyBoundary(req,'require',['main','extensions','cache'])
}
export function jsNodeCreateRequire(source:string):JsValue {
 if(binding.kind==='undefined')binding=jsSourceCallable('createRequire',1,source,true,true,create)
 return binding
}

let isBuiltinBinding:JsValue=jsUndefined()
export function jsNodeIsBuiltin(source:string):JsValue {
 if(isBuiltinBinding.kind==='undefined'){
  isBuiltinBinding=jsSourceCallable('isBuiltin',1,source,false,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
   const id=jsArg(args,0)
   return jsBoolean(id.kind==='string'&&builtin(id.value)!=='')
  })
 }
 return isBuiltinBinding
}
