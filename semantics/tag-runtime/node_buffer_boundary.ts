'use t2 static'
// The CJS module, the named ESM export and the Node global share the original
// Buffer constructor. File buffers reuse the fixed-length unsigned-byte view.
import {type JsValue,jsUndefined,jsObjectNew,jsSet,jsFault,jsSourceCallable,jsArg,jsNumber,
 jsAdmitSymbolKeys,jsWellKnownSymbol,jsTruthy,jsToNumber,jsToString,jsBoolean,jsString,jsGet,jsInstanceOf,defineData,jsToPrimitive,jsThrow,jsTypeErrorClass,jsFunctionPropertyBoundary} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {encodingName} from './node_fs_options.ts'
import {utf8Encode,utf8Decode,utf8Decoder} from './utf8.ts'
import {jsNodeUint8Array,jsNodeOwnedByteChunk,jsNodeChunkBytes} from './node_web_crypto.ts'
import {bufferConstructorText,bufferFromText,bufferByteLengthText,bufferToStringText,bufferIsBufferText,bufferUnsupportedKeys} from './node_buffer_metadata.ts'
import {nodeBufferMaxLength,nodeBufferMaxStringLength} from './node24_export_metadata.ts'
declare function utf16UnitsIntrinsic(text:string):number[]

let bufferModule:JsValue=jsUndefined()
let constructor:JsValue=jsUndefined()

function boundary(name:string,arity:number,text:string,diagnostic:string):JsValue {
 return jsSourceCallable(name,arity,text,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsFault(diagnostic))
}

function byteLength(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue {
 const input=jsArg(args,0)
 if(input.kind!=='string')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',
  'The "string" argument must be of type string or an instance of Buffer or ArrayBuffer. Received '+jsNodeReceived(input)))
 const units=utf16UnitsIntrinsic(input.value)
 let length=units.length
 if(length===0)return jsNumber(0)
 const format=jsArg(args,1)
 const encoding=jsTruthy(format)?encodingName(jsToString(jsToPrimitive(format,'default'))):'utf8'
 if(encoding==='base64'||encoding==='base64url'){
  if(units[length-1]===61)length--
  if(length>1&&units[length-1]===61)length--
  const bits=length*3
  return jsNumber((bits-bits%4)/4)
 }
 if(encoding==='hex')return jsNumber((length-length%2)/2)
 if(encoding==='ascii'||encoding==='latin1'||encoding==='binary')return jsNumber(length)
 if(encoding==='ucs2'||encoding==='ucs-2'||encoding==='utf16le'||encoding==='utf-16le')return jsNumber(length*2)
 return jsNumber(utf8Encode(input.value).length)
}

function position(value:JsValue,size:number,otherwise:number):number {
 if(value.kind==='undefined')return otherwise
 const n=jsToNumber(value)
 if(n!==n||n<=0)return 0
 if(n>=size)return size
 return n-n%1
}
function fileText(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue {
 const bytes=jsNodeChunkBytes(self),size=bytes.length
 const start=position(jsArg(args,1),size,0),end=position(jsArg(args,2),size,size)
 if(end<=start)return jsString('')
 const format=jsArg(args,0)
 const enc=format.kind==='undefined'?'utf8':encodingName(jsToString(format))
 if(enc!=='utf8'&&enc!=='utf-8')return jsFault('t2p: file Buffer.toString needs its selected codec')
 if(start===0&&end===size)return jsString(utf8Decode(utf8Decoder(),bytes,true))
 const part:number[]=[]
 for(let i=start;i<end;i++)part.push(bytes[i])
 return jsString(utf8Decode(utf8Decoder(),part,true))
}
export function jsNodeFileBuffer(bytes:number[]):JsValue {
 const value=jsNodeOwnedByteChunk(bytes)
 if(value.kind==='object')value.value.proto=jsGet(jsElectronNodeBuffer(),'prototype')
 return value
}

// buffer.constants: one ordinary object holding Electron's V8 limits as
// read-only, enumerable, nonconfigurable numbers.
let constantsValue:JsValue=jsUndefined()
export function jsElectronNodeBufferConstants():JsValue {
 if(constantsValue.kind==='undefined'){
  const value=jsObjectNew()
  if(value.kind!=='object')return jsFault('t2p: missing node:buffer constants object')
  defineData(value.value,'MAX_LENGTH',jsNumber(nodeBufferMaxLength),true,false,false)
  defineData(value.value,'MAX_STRING_LENGTH',jsNumber(nodeBufferMaxStringLength),true,false,false)
  constantsValue=value
 }
 return constantsValue
}
export function jsElectronNodeBuffer():JsValue {
 if(constructor.kind==='undefined'){
  constructor=boundary('Buffer',3,bufferConstructorText,'t2p: node:buffer Buffer needs its source binary protocol')
  jsSet(constructor,'from',boundary('from',3,bufferFromText,'t2p: node:buffer Buffer.from needs its source binary protocol'))
  jsSet(constructor,'byteLength',jsSourceCallable('byteLength',2,bufferByteLengthText,true,true,byteLength))
  const uint8=jsNodeUint8Array(),proto=jsGet(constructor,'prototype')
  if(constructor.kind==='object')constructor.value.proto=uint8
  if(proto.kind==='object'){
   proto.value.proto=jsGet(uint8,'prototype')
   defineData(proto.value,'toString',jsSourceCallable('toString',3,bufferToStringText,true,true,fileText),true,true,true)
  }
  jsSet(constructor,'isBuffer',jsSourceCallable('isBuffer',1,bufferIsBufferText,true,true,(c:JsValue,t:JsValue,r:JsValue,args:JsValue[]):JsValue=>jsBoolean(jsInstanceOf(jsArg(args,0),constructor))))
  jsFunctionPropertyBoundary(constructor,'Buffer',bufferUnsupportedKeys)
  jsAdmitSymbolKeys(constructor,[jsWellKnownSymbol('hasInstance')])
 }
 return constructor
}
export function jsElectronNodeBufferModule():JsValue {
 if(bufferModule.kind==='undefined'){
  bufferModule=jsObjectNew()
  jsSet(bufferModule,'Buffer',jsElectronNodeBuffer())
 }
 return bufferModule
}
