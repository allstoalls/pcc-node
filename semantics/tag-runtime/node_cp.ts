'use t2 static'
import {type JsValue,jsUndefined,jsBoolean,jsNumber,jsArg,jsGet,jsSet,jsDefine,jsCall,jsTruthy,jsIsArray,jsIsCallable,jsObjectNew,jsCopyDataProperties,jsTypeErrorClass,jsThrow,jsFault,jsSourceCallable,jsFunctionWithArity} from './core.ts'
import {jsNodeError,jsNodeReceived,jsNodeValidateInteger} from './node_errors.ts'
import {jsPromiseAwait,jsPromiseCapability} from './promise.ts'
import {nodeFilesystemNamedPath,nodeFilesystemHasAsar} from './node_filesystem_common.ts'

let binding=jsUndefined()
function invalid(name:string,type:string,value:JsValue,property:boolean):JsValue {
 const where=property?'property':'argument'
 return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "${name}" ${where} must be of type ${type}. Received ${jsNodeReceived(value)}`))
}
function options(input:JsValue):JsValue {
 if(input.kind!=='undefined'&&(input.kind!=='object'||jsIsArray(input)||jsIsCallable(input)))return invalid('options','object',input,false)
 const out=jsObjectNew()
 jsDefine(out,'dereference',jsBoolean(false));jsDefine(out,'errorOnExist',jsBoolean(false))
 jsDefine(out,'filter',jsUndefined());jsDefine(out,'force',jsBoolean(true))
 jsDefine(out,'preserveTimestamps',jsBoolean(false));jsDefine(out,'recursive',jsBoolean(false))
 jsDefine(out,'verbatimSymlinks',jsBoolean(false))
 if(input.kind==='undefined')return out
 jsCopyDataProperties(out,input)
 const names:string[]=['dereference','errorOnExist','force','preserveTimestamps','recursive','verbatimSymlinks']
 for(let i=0;i<names.length;i++){
  const value=jsGet(out,names[i])
  if(value.kind!=='boolean')return invalid('options.'+names[i],'boolean',value,true)
 }
 const mode=jsGet(out,'mode')
 jsSet(out,'mode',jsNumber(mode.kind==='null'||mode.kind==='undefined'?0:jsNodeValidateInteger(mode,'mode',0,7)))
 if(jsTruthy(jsGet(out,'dereference'))&&jsTruthy(jsGet(out,'verbatimSymlinks')))
  return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INCOMPATIBLE_OPTION_PAIR','Option "dereference" cannot be used in combination with option "verbatimSymlinks"'))
 const filter=jsGet(out,'filter')
 if(filter.kind!=='undefined'&&!jsIsCallable(filter))return invalid('options.filter','function',filter,true)
 return out
}

// checkPaths awaits the filter before issuing stat. cpFn then awaits checkPaths,
// and the public async function adopts cpFn's promise.
function checkPaths(src:JsValue,dest:JsValue,opts:JsValue):JsValue {
 const result=jsPromiseCapability()
 try{
  const filter=jsGet(opts,'filter')
  if(!jsTruthy(filter))return jsFault('t2p: cp included entries require native copy and metadata operations')
  const selected=jsCall(filter,opts,[src,dest])
  jsPromiseAwait(selected,jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{
   if(jsTruthy(jsArg(args,0)))return jsFault('t2p: cp included entries require native copy and metadata operations')
   return jsCall(result.resolve,jsUndefined(),[jsUndefined()])
  }),result.reject)
 }catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
 return result.promise
}
function copy(args:JsValue[]):JsValue {
 const src=jsArg(args,0),dest=jsArg(args,1)
 if(src.kind==='string'&&nodeFilesystemHasAsar(src.value))return jsFault('t2p: cp of an ASAR source needs archive extraction')
 const outer=jsPromiseCapability()
 try{
  const opts=options(jsArg(args,2))
  nodeFilesystemNamedPath(src,'src');nodeFilesystemNamedPath(dest,'dest')
  const traversal=jsPromiseCapability()
  jsPromiseAwait(checkPaths(src,dest,opts),traversal.resolve,traversal.reject)
  jsCall(outer.resolve,jsUndefined(),[traversal.promise])
 }catch(error){jsCall(outer.reject,jsUndefined(),[error as JsValue])}
 return outer.promise
}
export function jsElectronNodeCp(source:string):JsValue {
 if(binding.kind==='undefined')binding=jsSourceCallable('',0,source,true,true,
  (callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue=>copy(args))
 return binding
}
