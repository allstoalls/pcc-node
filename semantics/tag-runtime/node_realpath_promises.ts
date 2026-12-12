'use t2 static'
// fs/promises realpath for Electron 44.7.0 run as Node 24.21.0 (the Harness
// backend). ASAR installs util.promisify of its realpath wrapper
//   function(r,s,n){const a=splitPath(r);if(!a.isAsar)return t.apply(this,arguments);...}
// whose t is the original fs.realpath.native (observed: errors carry syscall
// realpath and the whole path), Node 24.21's
//   realpath.native = (path, options, callback) => {
//     callback = makeCallback(callback || options);
//     options = getOptions(options);
//     path = getValidatedPath(path);
//     const req = new FSReqCallback(); req.oncomplete = callback;
//     binding.realpath(path, options.encoding, req); };
// The binding runs realpath(3) on the pool: the portable IR's PathRealPath.
import {type JsValue,jsUndefined,jsNull,jsString,jsArg,jsCall,jsGet,jsSet,jsThrow,jsFault,jsTypeof,jsTruthy,
 jsTypeErrorClass,jsSourceCallable,jsObjectNew,jsObjectValue,newObject,jsHasProperty,jsFunctionWithArity,
 defineData,defineDataKey,jsRegisteredSymbol} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {jsPromiseCapability} from './promise.ts'
import {hostFilesystemRealPathStart,hostFilesystemReadComplete} from './host_filesystem.ts'
import {nodeFilesystemPath,nodeFilesystemErrorFrom,nodeFilesystemStart,nodeFilesystemHasAsar} from './node_filesystem_common.ts'
import {jsNodeFilesystemSubmitJob} from './node_filesystem_tasks.ts'
import {nodeRenameErrors} from './node_rename_metadata.ts'
import {validEncoding,encodingName} from './node_fs_options.ts'
import {utf8Decoder,utf8Decode} from './utf8.ts'
import {electronNodeStatText} from './node_stat_metadata.ts'
import {electronNodeRealpathWrapperText} from './node_realpath_promises_metadata.ts'

/** internal/fs/utils getOptions(options) with kEmptyObject as the default. */
function getOptions(raw:JsValue):JsValue {
 if(raw.kind==='undefined'||raw.kind==='null'||jsTypeof(raw)==='function')return jsObjectValue(newObject(jsNull(),{kind:'ordinary'}))
 let options:JsValue=raw
 if(raw.kind==='string'){options=jsObjectNew();jsSet(options,'encoding',raw)}
 else if(raw.kind!=='object')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "options" argument must be one of type string or object. Received '+jsNodeReceived(raw)))
 const encoding=jsGet(options,'encoding')
 if(!(encoding.kind==='string'&&encoding.value==='buffer'))validEncoding(jsGet(options,'encoding'))
 if(jsGet(options,'signal').kind!=='undefined'){
  // validateAbortSignal(options.signal, 'options.signal')
  const signal=jsGet(options,'signal')
  if(signal.kind!=='undefined'&&(signal.kind!=='object'||jsTypeof(signal)==='function'||!jsHasProperty(signal,'aborted')))
   return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "options.signal" property must be an instance of AbortSignal. Received '+jsNodeReceived(signal)))
 }
 return options
}

/** realpath.native(path, options, callback) up to the native request. */
function realpathNative(rawPath:JsValue,rawOptions:JsValue,rawCallback:JsValue):void {
 // callback = makeCallback(callback || options)
 const callback=jsTruthy(rawCallback)?rawCallback:rawOptions
 if(jsTypeof(callback)!=='function'){
  jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "cb" argument must be of type function. Received '+jsNodeReceived(callback)));return
 }
 const options=getOptions(rawOptions)
 const path=nodeFilesystemPath(rawPath)
 // binding.realpath(path, options.encoding, req): ParseEncoding takes any
 // spelling of UTF-8 (and anything unrecognized) as UTF-8.
 const encoding=jsGet(options,'encoding')
 if(encoding.kind==='string'){
  const name=encodingName(encoding.value)
  if(name==='buffer'){jsFault('t2p: realpath Buffer results require their source binary protocol');return}
  if(name!=='utf8'&&name!=='utf-8'){jsFault('t2p: realpath result encoding '+encoding.value+' requires its source codec');return}
 }
 nodeFilesystemStart()
 const request=hostFilesystemRealPathStart(path)
 jsNodeFilesystemSubmitJob(request,():void=>{
  const reply=hostFilesystemReadComplete(request)
  if(!reply.ready){jsFault('t2p: realpath completion is not ready');return}
  if(reply.code!==''){jsCall(callback,jsUndefined(),[nodeFilesystemErrorFrom(nodeRenameErrors,reply.code,path,'realpath',true)]);return}
  jsCall(callback,jsUndefined(),[jsNull(),jsString(utf8Decode(utf8Decoder(),reply.data,true))])
 })
}
/** ASAR's wrapper: archive paths are served by ASAR; everything else is t.apply(this, arguments). */
function asarRealpath(rawPath:JsValue,rawOptions:JsValue,rawCallback:JsValue):void {
 if(rawPath.kind==='string'&&nodeFilesystemHasAsar(rawPath.value)){jsFault('t2p: original Electron ASAR realpath is not admitted');return}
 realpathNative(rawPath,rawOptions,rawCallback)
}

let promisedValue:JsValue=jsUndefined()
/** util.promisify(wrapper): append the settling callback, apply the wrapper. */
function realpathCall(args:JsValue[]):JsValue {
 const result=jsPromiseCapability()
 const settle=jsFunctionWithArity('',0,(self:JsValue,values:JsValue[]):JsValue=>{
  const error=jsArg(values,0)
  if(jsTruthy(error))jsCall(result.reject,jsUndefined(),[error])
  else jsCall(result.resolve,jsUndefined(),[jsArg(values,1)])
  return jsUndefined()
 })
 try{
  const all:JsValue[]=[]
  for(let i=0;i<args.length;i++)all.push(args[i])
  all.push(settle)
  asarRealpath(jsArg(all,0),jsArg(all,1),jsArg(all,2))
 }catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
 return result.promise
}
export function jsElectronNodeRealpathBinding():JsValue {
 if(promisedValue.kind==='undefined'){
  // ASAR's wrapper, a function distinct from fs.realpath with the same text.
  const wrapper=jsSourceCallable('',3,electronNodeRealpathWrapperText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
   asarRealpath(jsArg(args,0),jsArg(args,1),jsArg(args,2));return jsUndefined()})
  // promisify copies the wrapper's length, name and prototype descriptors.
  const value=jsSourceCallable('',3,electronNodeStatText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>realpathCall(args))
  if(value.kind==='object'){
   defineData(value.value,'prototype',jsGet(wrapper,'prototype'),false,true,false)
   defineDataKey(value.value,jsRegisteredSymbol('nodejs.util.promisify.custom'),value,false,false,true)
  }
  promisedValue=value
 }
 return promisedValue
}
