'use t2 static'
// The CJS module, the named ESM export and the Node global share the original
// Buffer constructor. File buffers reuse the fixed-length unsigned-byte view.
import {type JsValue,type JsCall,type JsByteStore,jsConstruct,jsGetKey,jsUndefined,jsObjectNew,jsSet,jsFault,jsSourceCallable,jsArg,jsNumber,
 jsWellKnownSymbol,jsTruthy,jsToNumber,jsToString,jsBoolean,jsString,jsGet,jsInstanceOf,defineData,jsToPrimitive,jsThrow,jsTypeErrorClass,jsSymbolDescribed,defineDataKey,jsDeferredProperty,
 jsRangeErrorClass,jsThrowTypeError,jsSourceHostFunction,defineAccessorKey,jsIsArray,jsArrayLength,jsGetIndex,jsToInt32} from './core.ts'
import {jsNodeError,jsNodeReceived,jsNodeRangeReceived,jsNodeValidateInteger} from './node_errors.ts'
import {encodingName} from './node_fs_options.ts'
import {utf8Encode,utf8Decode,utf8Decoder} from './utf8.ts'
import {installBufferPrototype,bufferFill} from './node_buffer_prototype.ts'
import {jsNodeConstructByteView,jsNodeUint8Array,jsNodeOwnedByteChunk,jsNodeChunkBytes,jsNodeIsByteView} from './node_web_crypto.ts'
import {bufferConstructorText,bufferToStringText,bufferSpeciesText,bufferFastText,bufferMembers,bufferModuleKeys,bufferIsUtf8Text} from './node_buffer_metadata.ts'
import {nodeBufferMaxLength,nodeBufferMaxStringLength} from './node24_export_metadata.ts'
declare function utf16UnitsIntrinsic(text:string):number[]
declare function utf16StringIntrinsic(units:number[],low:number,high:number):string

let bufferModule:JsValue=jsUndefined()
let constructor:JsValue=jsUndefined()

function byteLength(args:JsValue[]):JsValue {
 const input=jsArg(args,0)
 if(jsNodeIsByteView(input))return jsGet(input,'byteLength')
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
 const enc=format.kind==='undefined'?'utf8':codec(jsToString(format))
 if(enc==='')return jsUndefined()
 if(start===0&&end===size)return jsString(decode(bytes,enc))
 const part:number[]=[]
 for(let i=start;i<end;i++)part.push(bytes[i])
 return jsString(decode(part,enc))
}

// --- codecs ---
/** normalizeEncoding: one name per codec, or ''. */
function selectedCodec(name:string):string {
 const e=encodingName(name)
 if(e==='utf8'||e==='utf-8')return 'utf8'
 if(e==='latin1'||e==='binary')return 'latin1'
 if(e==='ucs2'||e==='ucs-2'||e==='utf16le'||e==='utf-16le')return 'utf16le'
 return e==='ascii'||e==='hex'||e==='base64'||e==='base64url'?e:''
}
/** getEncodingOps, which refuses an unknown encoding. */
function codec(name:string):string {
 const selected=selectedCodec(name)
 if(selected!=='')return selected
 jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_UNKNOWN_ENCODING','Unknown encoding: '+name))
 return ''
}
function base64Digit(unit:number):number {
 if(unit>=65&&unit<=90)return unit-65
 if(unit>=97&&unit<=122)return unit-71
 if(unit>=48&&unit<=57)return unit+4
 if(unit===43||unit===45)return 62
 if(unit===47||unit===95)return 63
 return -1
}
function hexDigit(unit:number):number {
 if(unit>=48&&unit<=57)return unit-48
 if(unit>=97&&unit<=102)return unit-87
 if(unit>=65&&unit<=70)return unit-55
 return -1
}
/** Either base64 alphabet is accepted, '=' ends the input and other characters are skipped. */
function base64Bytes(units:number[]):number[] {
 const bytes:number[]=[]
 let bits=0,held=0
 for(let i=0;i<units.length;i++){
  if(units[i]===61)return bytes
  const digit=base64Digit(units[i])
  if(digit<0)continue
  held=held*64+digit
  bits+=6
  if(bits>=8){
   bits-=8
   const scale=bits===4?16:bits===2?4:1
   const low=held%scale
   bytes.push((held-low)/scale)
   held=low
  }
 }
 return bytes
}
function base64Text(bytes:number[],url:boolean):string {
 const alphabet=utf16UnitsIntrinsic('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'+(url?'-_':'+/'))
 const units:number[]=[]
 for(let i=0;i<bytes.length;i+=3){
  const left=bytes.length-i
  const a=bytes[i],b=left>1?bytes[i+1]:0,c=left>2?bytes[i+2]:0
  units.push(alphabet[(a-a%4)/4])
  units.push(alphabet[a%4*16+(b-b%16)/16])
  if(left>1)units.push(alphabet[b%16*4+(c-c%64)/64])
  else if(!url)units.push(61)
  if(left>2)units.push(alphabet[c%64])
  else if(!url)units.push(61)
 }
 return utf16StringIntrinsic(units,0,units.length)
}
function encode(text:string,name:string):number[] {
 if(name==='utf8')return utf8Encode(text)
 const units=utf16UnitsIntrinsic(text),bytes:number[]=[]
 if(name==='base64'||name==='base64url')return base64Bytes(units)
 if(name==='hex'){
  for(let i=0;i+1<units.length;i+=2){
   const high=hexDigit(units[i]),low=hexDigit(units[i+1])
   if(high<0||low<0)return bytes
   bytes.push(high*16+low)
  }
  return bytes
 }
 for(let i=0;i<units.length;i++){
  const low=units[i]%256
  bytes.push(low)
  if(name==='utf16le')bytes.push((units[i]-low)/256)
 }
 return bytes
}
function decode(bytes:number[],name:string):string {
 if(name==='utf8')return utf8Decode(utf8Decoder(),bytes,true)
 if(name==='base64')return base64Text(bytes,false)
 if(name==='base64url')return base64Text(bytes,true)
 const units:number[]=[]
 if(name==='hex'){
  const digits=utf16UnitsIntrinsic('0123456789abcdef')
  for(let i=0;i<bytes.length;i++){units.push(digits[(bytes[i]-bytes[i]%16)/16]);units.push(digits[bytes[i]%16])}
 }else if(name==='utf16le'){for(let i=0;i+1<bytes.length;i+=2)units.push(bytes[i]+bytes[i+1]*256)}
 else for(let i=0;i<bytes.length;i++)units.push(name==='ascii'?bytes[i]%128:bytes[i])
 return utf16StringIntrinsic(units,0,units.length)
}

// --- Buffer.from, concat and alloc ---
function fromArrayBuffer(buffer:JsValue,store:JsByteStore,args:JsValue[]):JsValue {
 let offset=jsArg(args,1).kind==='undefined'?0:jsToNumber(jsArg(args,1))
 if(offset!==offset)offset=0
 const most=store.bytes.length-offset
 if(most<0)return jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_BUFFER_OUT_OF_BOUNDS','"offset" is outside of buffer bounds'))
 let length=jsArg(args,2).kind==='undefined'?most:jsToNumber(jsArg(args,2))
 if(!(length>0))length=0
 if(length>most)return jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_BUFFER_OUT_OF_BOUNDS','"length" is outside of buffer bounds'))
 return jsConstruct(jsGetKey(jsElectronNodeBuffer(),jsWellKnownSymbol('species')),[buffer,jsNumber(offset),jsNumber(length)])
}
function from(args:JsValue[]):JsValue {
 const value=jsArg(args,0),format=jsArg(args,1)
 if(value.kind==='string'){
  const name=format.kind==='string'&&format.value!==''?codec(format.value):'utf8'
  return name===''?jsUndefined():jsNodeFileBuffer(encode(value.value,name))
 }
 if(jsNodeIsByteView(value))return jsNodeFileBuffer(jsNodeChunkBytes(value))
 if(jsIsArray(value)){
  const bytes:number[]=[],length=jsArrayLength(value)
  for(let i=0;i<length;i++){
   const n=jsToInt32(jsGetIndex(value,i))%256
   bytes.push(n<0?n+256:n)
  }
  return jsNodeFileBuffer(bytes)
 }
 if(value.kind==='object'&&value.value.internal.kind==='byte_buffer')return fromArrayBuffer(value,value.value.internal.store,args)
 if(value.kind==='object')return jsFault('t2p: node:buffer Buffer.from of this object needs its source binary protocol')
 return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The first argument must be of type string or an instance of '+
  'Buffer, ArrayBuffer, or Array or an Array-like Object. Received '+jsNodeReceived(value)))
}
function concat(args:JsValue[]):JsValue {
 const list=jsArg(args,0),total=jsArg(args,1)
 if(!jsIsArray(list))return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "list" argument must be an instance of Array. Received '+jsNodeReceived(list)))
 const count=jsArrayLength(list),bytes:number[]=[]
 if(count===0)return jsNodeFileBuffer(bytes)
 // Without a length every byte is copied; with one, the rest is cut or zero-filled.
 const bounded=total.kind!=='undefined'
 const length=bounded?jsNodeValidateInteger(total,'length',0,nodeBufferMaxLength):0
 for(let i=0;i<count;i++){
  const item=jsGetIndex(list,i)
  if(!jsNodeIsByteView(item))return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "list['+jsToString(jsNumber(i))+
   ']" argument must be an instance of Buffer or Uint8Array. Received '+jsNodeReceived(item)))
  const part=jsNodeChunkBytes(item)
  for(let k=0;k<part.length&&(!bounded||bytes.length<length);k++)bytes.push(part[k])
 }
 while(bytes.length<length)bytes.push(0)
 return jsNodeFileBuffer(bytes)
}
/** alloc, allocUnsafe and allocUnsafeSlow. Unspecified contents are zeros here. */
function allocate(name:string,args:JsValue[]):JsValue {
 const size=jsArg(args,0),fill=jsArg(args,1),bytes:number[]=[]
 if(size.kind!=='number')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "size" argument must be of type number. Received '+jsNodeReceived(size)))
 if(!(size.value>=0&&size.value<=nodeBufferMaxLength))return jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE',
  'The value of "size" is out of range. It must be >= 0 && <= '+jsToString(jsNumber(nodeBufferMaxLength))+'. Received '+jsNodeRangeReceived(size.value)))
 if(size.value>16777216)return jsFault('t2p: unsigned-byte allocation exceeds the admitted view extent')
 for(let i=1;i<=size.value;i++)bytes.push(0)
 const buffer=jsNodeFileBuffer(bytes)
 return name==='alloc'&&fill.kind!=='undefined'&&!(fill.kind==='number'&&fill.value===0)&&size.value>0
  ?bufferFill(buffer,[fill,jsNumber(0),jsNumber(bytes.length),jsArg(args,2)],{codec,encode}):buffer
}
/** FastBuffer, the Uint8Array subclass whose prototype is Buffer.prototype. */
function fastBuffer():JsValue {
 const fast=jsSourceHostFunction('FastBuffer',0,(self:JsValue,args:JsValue[]):JsValue=>jsThrowTypeError("Class constructor FastBuffer cannot be invoked without 'new'"),
  jsNodeConstructByteView,bufferFastText)
 if(fast.kind!=='object')return jsFault('t2p: missing FastBuffer storage')
 fast.value.proto=jsNodeUint8Array()
 defineData(fast.value,'prototype',jsGet(constructor,'prototype'),false,false,false)
 return fast
}
/** Native bytes as text in the named encoding, or as a Buffer for any other name. */
export function jsNodeBufferText(bytes:number[],encoding:string):JsValue {
 const selected=selectedCodec(encoding)
 return selected===''||encoding===''?jsNodeFileBuffer(bytes):jsString(decode(bytes,selected))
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
function bufferMember(key:string):JsCall {
 if(key==='from')return (self:JsValue,args:JsValue[]):JsValue=>from(args)
 if(key==='concat')return (self:JsValue,args:JsValue[]):JsValue=>concat(args)
 if(key==='byteLength')return (self:JsValue,args:JsValue[]):JsValue=>byteLength(args)
 if(key==='alloc'||key==='allocUnsafe'||key==='allocUnsafeSlow')return (self:JsValue,args:JsValue[]):JsValue=>allocate(key,args)
 if(key==='isBuffer')return (self:JsValue,args:JsValue[]):JsValue=>jsBoolean(jsInstanceOf(jsArg(args,0),constructor))
 if(key==='isEncoding')return (self:JsValue,args:JsValue[]):JsValue=>{
  const name=jsArg(args,0)
  return jsBoolean(name.kind==='string'&&name.value!==''&&selectedCodec(name.value)!=='')
 }
 return (self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: node:buffer Buffer.'+key+' needs its source binary protocol')
}
export function jsElectronNodeBuffer():JsValue {
 if(constructor.kind==='undefined'){
  const uint8=jsNodeUint8Array()
  constructor=jsSourceCallable('Buffer',3,bufferConstructorText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>
   jsFault('t2p: node:buffer Buffer needs its source binary protocol'))
  const proto=jsGet(constructor,'prototype')
  if(constructor.kind!=='object'||proto.kind!=='object')return jsFault('t2p: missing node:buffer Buffer storage')
  constructor.value.proto=uint8
  proto.value.proto=jsGet(uint8,'prototype')
  installBufferPrototype(proto,{codec,encode})
  defineData(proto.value,'toString',jsSourceCallable('toString',3,bufferToStringText,true,true,fileText),true,true,true)
  const members=bufferMembers()
  for(let i=0;i<members.length;i++){
   const m=members[i],call=bufferMember(m.key)
   jsSet(constructor,m.key,m.kind==='number'?jsNumber(m.length):jsSourceCallable(m.key,m.length,m.text,true,true,
    (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>call(self,args)))
  }
  const fast=fastBuffer()
  defineAccessorKey(constructor.value,jsWellKnownSymbol('species'),
   jsSourceCallable('get',0,bufferSpeciesText,false,true,(c:JsValue,t:JsValue,r:JsValue,args:JsValue[]):JsValue=>fast),jsUndefined(),false)
  defineDataKey(constructor.value,jsSymbolDescribed('kIsEncodingSymbol'),jsGet(constructor,'isEncoding'),true,true,true)
 }
 return constructor
}
/** Whether the bytes are well-formed UTF-8 (no surrogates, overlong forms or values past U+10FFFF). */
function wellFormed(bytes:number[]):boolean {
 let i=0
 while(i<bytes.length){
  const lead=bytes[i]
  if(lead<128){i++;continue}
  const more=lead>=194&&lead<=223?1:lead>=224&&lead<=239?2:lead>=240&&lead<=244?3:0
  if(more===0||i+more>=bytes.length)return false
  for(let k=1;k<=more;k++){
   const low=k>1?128:lead===224?160:lead===240?144:128
   const high=k>1?191:lead===237?159:lead===244?143:191
   if(bytes[i+k]<low||bytes[i+k]>high)return false
  }
  i+=more+1
 }
 return true
}
function isUtf8(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue {
 const input=jsArg(args,0)
 if(jsNodeIsByteView(input))return jsBoolean(wellFormed(jsNodeChunkBytes(input)))
 if(input.kind==='object')return jsFault('t2p: node:buffer isUtf8 of this object needs its source binary protocol')
 return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "input" argument must be an instance of ArrayBuffer, Buffer, or TypedArray. Received '+jsNodeReceived(input)))
}
export function jsElectronNodeBufferModule():JsValue {
 if(bufferModule.kind==='undefined'){
  bufferModule=jsObjectNew()
  for(let i=0;i<bufferModuleKeys.length;i++){
   const key=bufferModuleKeys[i]
   if(key==='Buffer')jsSet(bufferModule,key,jsElectronNodeBuffer())
   else if(key==='isUtf8')jsSet(bufferModule,key,jsSourceCallable(key,1,bufferIsUtf8Text,true,true,isUtf8))
   else if(key==='kMaxLength')jsSet(bufferModule,key,jsNumber(nodeBufferMaxLength))
   else if(key==='kStringMaxLength')jsSet(bufferModule,key,jsNumber(nodeBufferMaxStringLength))
   else if(key==='constants'&&bufferModule.kind==='object')defineData(bufferModule.value,key,jsElectronNodeBufferConstants(),true,false,false)
   else jsDeferredProperty(bufferModule,key,'node:buffer.'+key,key==='INSPECT_MAX_BYTES',true)
  }
 }
 return bufferModule
}
