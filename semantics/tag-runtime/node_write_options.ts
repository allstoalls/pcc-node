'use t2 static'
// Original getOptions for the finite String writeFile profile. The caller keeps
// this exact live object across open; there is no spread or options snapshot.
import {type JsValue,jsUndefined,jsString,jsNumber,jsBoolean,jsObjectNew,defineData,jsIsCallable,jsGet,jsTruthy,jsThrow,jsFault,jsTypeErrorClass,jsCopyDataProperties} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {validEncoding,encodingName} from './node_fs_options.ts'
export function nodeWriteSignal(value:JsValue):void {
 if(value.kind!=='undefined')jsFault('t2p: writeFile AbortSignal values require the original Node signal protocol')
}
function defaults(encoding:JsValue):JsValue {
 const value=jsObjectNew()
 if(value.kind!=='object')return jsFault('t2p: writeFile options storage unavailable')
 defineData(value.value,'encoding',encoding,true,true,true)
 defineData(value.value,'mode',jsNumber(438),true,true,true)
 defineData(value.value,'flag',jsString('w'),true,true,true)
 defineData(value.value,'flush',jsBoolean(false),true,true,true)
 return value
}
export function nodeFileOptions(value:JsValue,defaultOptions:JsValue,label:string):JsValue {
 if(value.kind==='undefined'||value.kind==='null'||jsIsCallable(value))return defaultOptions
 let options:JsValue=value
 if(value.kind==='string'){
  options=jsObjectNew();jsCopyDataProperties(options,defaultOptions)
  if(options.kind!=='object')return jsFault('t2p: filesystem options storage unavailable')
  defineData(options.value,'encoding',value,true,true,true)
 }else if(value.kind!=='object')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "options" argument must be one of type string or object. Received ${jsNodeReceived(value)}`))
 const encoding=jsGet(options,'encoding')
 if(!(encoding.kind==='string'&&encoding.value==='buffer'))validEncoding(jsGet(options,'encoding'))
 if(jsGet(options,'signal').kind!=='undefined'){
  if(jsGet(options,'signal').kind!=='undefined')return jsFault('t2p: '+label+' AbortSignal values require their original Node signal protocol')
 }
 return options
}
export function nodeWriteOptions(value:JsValue):JsValue {
 return nodeFileOptions(value,defaults(jsString('utf8')),'writeFile')
}
export function nodeWriteFlush(value:JsValue):boolean {
 if(value.kind==='undefined'||value.kind==='null')return false
 if(value.kind==='boolean')return value.value
 jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "options.flush" property must be of type boolean. Received ${jsNodeReceived(value)}`))
 return false
}
export function nodeWriteEncoding(value:JsValue):void {
 // Buffer.from(String, encoding): a non-String/empty encoding defaults to UTF8.
 if(value.kind!=='string'||value.value==='')return
 const encoding=encodingName(value.value)
 if(encoding==='utf8'||encoding==='utf-8')return
 if(encoding==='buffer'){
  jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_UNKNOWN_ENCODING','Unknown encoding: buffer'));return
 }
 jsFault('t2p: writeFile text encoding requires its original codec')
}
