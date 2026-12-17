'use t2 static'
// Buffer.prototype of Node 24.21 over shared byte views, from lib/buffer.js and
// lib/internal/buffer.js: subarray and slice share memory; indexOf, includes,
// equals, copy, fill, write, toJSON and the 8, 16 and 32 bit integers, with
// writeUIntBE up to 48 bits. Every other member keeps its presence and flags as
// a named boundary. Node's small buffers are windows of a shared pool; here each
// buffer starts its own store, which only .buffer and .byteOffset can show.
import {type JsValue,type JsByteView,jsUndefined,jsString,jsNumber,jsBoolean,jsArg,jsCall,jsGet,jsSet,jsFault,jsThrow,jsToNumber,jsToString,jsToUint8,jsToUint32,
 jsTruthy,jsObjectNew,jsObjectValue,jsArrayNew,newObject,defineData,jsSourceCallable,jsDeferredProperty,jsTypeErrorClass,jsRangeErrorClass} from './core.ts'
import {jsNodeError,jsNodeReceived,jsNodeRangeReceived,jsNodeValidateInteger} from './node_errors.ts'
import {jsNodeIsByteView} from './node_web_crypto.ts'
import {type BufferPrototypeMember,bufferPrototypeMembers} from './node_buffer_prototype_metadata.ts'
declare function utf16UnitsIntrinsic(text:string):number[]
declare function utf16StringIntrinsic(units:number[],low:number,high:number):string

/** The encoder of node_buffer_boundary: bytes of text in a normalized encoding, and its name for a spelling. */
export interface BufferCodec {readonly codec:(name:string)=>string;readonly encode:(text:string,name:string)=>number[]}

const noView:JsByteView={store:{bytes:[],buffer:jsUndefined()},offset:0,length:0,format:0}
function viewOf(value:JsValue):JsByteView {
 if(value.kind==='object'&&value.value.internal.kind==='byte_view'&&value.value.internal.view.format===0)return value.value.internal.view
 jsFault('t2p: a Buffer method needs its original byte view receiver');return noView
}
function typeError(name:string,expected:string,value:JsValue):void {
 jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "${name}" argument must be ${expected}. Received ${jsNodeReceived(value)}`))
}
function outOfRange(name:string,range:string,value:number):void {
 jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE',`The value of "${name}" is out of range. It must be ${range}. Received ${jsNodeRangeReceived(value)}`))
}
function outOfBounds(name:string):void {
 jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_BUFFER_OUT_OF_BOUNDS',name===''?'Attempt to access memory outside buffer bounds':`"${name}" is outside of buffer bounds`))
}
function boundsError(value:number,length:number):void {
 if(value%1!==0){outOfRange('offset','an integer',value);return}
 if(length<0)outOfBounds('');else outOfRange('offset',`>= 0 and <= ${jsToString(jsNumber(length))}`,value)
}
/** The offset of a size-byte access, checked as buf[offset] and buf[offset + size - 1]. */
function position(raw:JsValue,view:JsByteView,size:number):number {
 const value=raw.kind==='undefined'?jsNumber(0):raw
 if(value.kind!=='number'){typeError('offset','of type number',value);return 0}
 const offset=value.value
 if(!(offset>=0&&offset+size<=view.length&&offset%1===0))boundsError(offset,view.length-size)
 return offset
}
function readInteger(view:JsByteView,at:number,size:number,little:boolean,signed:boolean):JsValue {
 let value=0,scale=1
 for(let i=0;i<size;i++){
  const byte=view.store.bytes[view.offset+at+(little?size-1-i:i)]
  value=value*256+byte;scale*=256
 }
 return jsNumber(signed&&value>=scale/2?value-scale:value)
}
function writeInteger(view:JsByteView,args:JsValue[],size:number,little:boolean,signed:boolean,at:JsValue):JsValue {
 const value=jsToNumber(jsArg(args,0))
 let scale=1
 for(let i=0;i<size;i++)scale*=256
 const low=signed?-scale/2:0,high=signed?scale/2-1:scale-1
 const bits=jsToString(jsNumber(size*8)),half=jsToString(jsNumber(size*8-1))
 // writeU_Int8 checks the offset's type before the value's range.
 if(size===1&&at.kind!=='undefined'&&at.kind!=='number')typeError('offset','of type number',at)
 if(value>high||value<low){
  const exact=`>= ${jsToString(jsNumber(low))} and <= ${jsToString(jsNumber(high))}`
  outOfRange('value',size<=4?exact:signed?`>= -(2 ** ${half}) and < 2 ** ${half}`:`>= 0 and < 2 ** ${bits}`,value)
 }
 const offset=position(at,view,size)
 let rest=value!==value?0:value-value%1
 if(rest<0)rest+=scale
 for(let i=0;i<size;i++){
  const byte=rest%256
  view.store.bytes[view.offset+offset+(little?i:size-1-i)]=byte
  rest=(rest-byte)/256
 }
 return jsNumber(offset+size)
}
function adjustOffset(value:JsValue,length:number):number {
 const n=jsToNumber(value)
 if(n!==n)return 0
 const whole=n===1/0||n===-1/0?n:n-n%1
 if(whole===0)return 0
 if(whole<0)return whole+length>0?whole+length:0
 return whole<length?whole:length
}
function subarray(self:JsValue,args:JsValue[]):JsValue {
 const view=viewOf(self),start=adjustOffset(jsArg(args,0),view.length)
 const end=jsArg(args,1).kind!=='undefined'?adjustOffset(jsArg(args,1),view.length):view.length
 return shared(view,start,end>start?end-start:0)
}
/** new FastBuffer(view.buffer, view.byteOffset + start, length) */
function shared(view:JsByteView,start:number,length:number):JsValue {
 return jsObjectValue(newObject(prototype,{kind:'byte_view',view:{store:view.store,offset:view.offset+start,length,format:0}}))
}
let prototype:JsValue=jsUndefined()

/** bidirectionalIndexOf: indexOf and includes search forwards, lastIndexOf backwards. */
function indexOf(self:JsValue,args:JsValue[],ops:BufferCodec,forward:boolean):number {
 const view=viewOf(self),needle=jsArg(args,0)
 let from=jsArg(args,1),encoding=jsArg(args,3)
 const end=jsArg(args,2)
 if(end.kind==='string')encoding=end
 else if(end.kind!=='undefined'){jsFault('t2p: Buffer indexOf with an end offset is not translated yet');return -1}
 if(from.kind==='string'){encoding=from;from=jsUndefined()}
 let offset=jsToNumber(from)
 if(offset!==offset)offset=forward?0:view.length
 if(offset>2147483647)offset=2147483647
 if(offset<-2147483648)offset=-2147483648
 offset-=offset%1
 let wanted:number[]=[]
 if(needle.kind==='number')wanted=[jsToUint32(needle)%256]
 else if(needle.kind==='string'){
  const name=encoding.kind==='undefined'?'utf8':ops.codec(jsToString(encoding))
  if(name!=='utf8'&&name!=='latin1'){jsFault('t2p: Buffer indexOf in this encoding is not translated yet');return -1}
  wanted=ops.encode(needle.value,name)
 }else if(jsNodeIsByteView(needle)){
  const other=viewOf(needle)
  for(let i=0;i<other.length;i++)wanted.push(other.store.bytes[other.offset+i])
 }else{typeError('value','one of type number or string or an instance of Buffer or Uint8Array',needle);return -1}
 // node_buffer.cc IndexOfOffset.
 const length=view.length,size=wanted.length
 const start=offset<0?(offset+length>=0?offset+length:forward||size===0?0:-1):offset+size<=length?offset:size===0?length:forward?-1:length-1
 if(start<0||size===0)return start
 const bytes=view.store.bytes
 const step=forward?1:-1
 for(let at=forward||start+size<=length?start:length-size;at>=0&&at+size<=length;at+=step){
  let same=0
  while(same<size&&bytes[view.offset+at+same]===wanted[same])same++
  if(same===size)return at
 }
 return -1
}
function equals(self:JsValue,other:JsValue):boolean {
 if(!jsNodeIsByteView(other)){typeError('otherBuffer','an instance of Buffer or Uint8Array',other);return false}
 const a=viewOf(self),b=viewOf(other)
 if(a.length!==b.length)return false
 for(let i=0;i<a.length;i++)if(a.store.bytes[a.offset+i]!==b.store.bytes[b.offset+i])return false
 return true
}
/** copyImpl's argument: an integer, or toInteger(value, 0). */
function copyBound(value:JsValue,name:string,otherwise:number,limit:number):number {
 if(value.kind==='undefined')return otherwise
 const raw=jsToNumber(value),n=raw!==raw||raw>9007199254740991||raw<-9007199254740991?0:raw-raw%1
 if(n<0||(limit>=0&&n>limit))outOfRange(name,limit>=0?`>= 0 && <= ${jsToString(jsNumber(limit))}`:'>= 0',n)
 return n
}
function copy(self:JsValue,args:JsValue[]):JsValue {
 const target=jsArg(args,0)
 if(!jsNodeIsByteView(target)){typeError('target','an instance of Buffer or Uint8Array',target);return jsUndefined()}
 const from=viewOf(self),to=viewOf(target)
 const targetStart=copyBound(jsArg(args,1),'targetStart',0,-1),sourceStart=copyBound(jsArg(args,2),'sourceStart',0,from.length)
 let sourceEnd=copyBound(jsArg(args,3),'sourceEnd',from.length,-1)
 if(targetStart>=to.length||sourceStart>=sourceEnd)return jsNumber(0)
 if(sourceEnd-sourceStart>to.length-targetStart)sourceEnd=sourceStart+to.length-targetStart
 let count=sourceEnd-sourceStart
 if(count>from.length-sourceStart)count=from.length-sourceStart
 const moved:number[]=[]
 for(let i=0;i<count;i++)moved.push(from.store.bytes[from.offset+sourceStart+i])
 for(let i=0;i<count;i++)to.store.bytes[to.offset+targetStart+i]=moved[i]
 return jsNumber(count<0?0:count)
}
function write(self:JsValue,args:JsValue[],ops:BufferCodec):JsValue {
 const view=viewOf(self),text=jsArg(args,0),rawOffset=jsArg(args,1),rawLength=jsArg(args,2)
 let offset=0,length=view.length,encoding=jsArg(args,3)
 if(rawOffset.kind==='undefined')encoding=jsUndefined()
 else if(rawLength.kind==='undefined'&&rawOffset.kind==='string')encoding=rawOffset
 else{
  offset=jsNodeValidateInteger(rawOffset,'offset',0,view.length)
  length=view.length-offset
  if(rawLength.kind==='string')encoding=rawLength
  else if(rawLength.kind!=='undefined'){const asked=jsNodeValidateInteger(rawLength,'length',0,view.length);if(asked<length)length=asked}
 }
 const name=jsTruthy(encoding)?ops.codec(jsToString(encoding)):'utf8'
 if(name==='')return jsUndefined()
 if(text.kind!=='string')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','argument must be a string'))
 const bytes=ops.encode(text.value,name)
 let count=bytes.length<length?bytes.length:length
 // Only whole characters are written.
 if(count<bytes.length){
  if(name==='utf8')while(count>0&&bytes[count]>=128&&bytes[count]<192)count--
  if(name==='utf16le')count-=count%2
 }
 for(let i=0;i<count;i++)view.store.bytes[view.offset+offset+i]=bytes[i]
 return jsNumber(count)
}
/** lib/buffer.js _fill */
export function bufferFill(self:JsValue,args:JsValue[],ops:BufferCodec):JsValue {
 const view=viewOf(self),value=jsArg(args,0)
 let rawOffset=jsArg(args,1),rawEnd=jsArg(args,2),encoding=jsArg(args,3)
 let pattern:number[]=[0]
 if(value.kind==='string'){
  if(rawOffset.kind==='undefined'||rawOffset.kind==='string'){encoding=rawOffset;rawOffset=jsUndefined()}
  else if(rawEnd.kind==='string'){encoding=rawEnd;rawEnd=jsUndefined()}
  if(encoding.kind!=='undefined'&&encoding.kind!=='string')return jsFault('t2p: Buffer fill with this encoding is not translated yet')
  const name=encoding.kind==='string'&&encoding.value!==''?ops.codec(encoding.value):'utf8'
  if(name==='')return jsUndefined()
  if(value.value!=='')pattern=ops.encode(value.value,name)
  if(pattern.length===0)return jsFault('t2p: Buffer fill with an undecodable value needs its original inspection')
 }else if(value.kind==='number'||value.kind==='undefined'||value.kind==='boolean')pattern=[jsToUint8(value)]
 else return jsFault('t2p: Buffer fill with this value is not translated yet')
 let offset=0,end=view.length
 if(rawOffset.kind!=='undefined'){
  offset=jsNodeValidateInteger(rawOffset,'offset',0,9007199254740991)
  if(rawEnd.kind!=='undefined')end=jsNodeValidateInteger(rawEnd,'end',0,view.length)
 }
 for(let i=offset;i<end;i++)view.store.bytes[view.offset+i]=pattern[(i-offset)%pattern.length]
 return self
}
function toJSON(self:JsValue):JsValue {
 const view=viewOf(self),data:JsValue[]=[],result=jsObjectNew()
 for(let i=0;i<view.length;i++)data.push(jsNumber(view.store.bytes[view.offset+i]))
 jsSet(result,'type',jsString('Buffer'));jsSet(result,'data',jsArrayNew(data))
 return result
}

/** readUInt16LE and its family: [bytes, little, signed], or nothing for another name. */
function integerShape(key:string,prefix:string):number[] {
 const units=utf16UnitsIntrinsic(key),lead=utf16UnitsIntrinsic(prefix)
 let i=0
 while(i<lead.length)if(units[i]!==lead[i])return [];else i++
 const signed=units[i]===73
 const rest=utf16StringIntrinsic(units,i+(signed?3:4),units.length)
 const sign=signed?1:0
 if(rest==='8')return [1,0,sign]
 if(rest==='16LE')return [2,1,sign]
 if(rest==='16BE')return [2,0,sign]
 if(rest==='32LE')return [4,1,sign]
 if(rest==='32BE')return [4,0,sign]
 return []
}
function call(key:string,self:JsValue,args:JsValue[],ops:BufferCodec):JsValue {
 if(key==='subarray')return subarray(self,args)
 if(key==='slice')return jsCallSubarray(self,args)
 if(key==='indexOf')return jsNumber(indexOf(self,args,ops,true))
 if(key==='lastIndexOf')return jsNumber(indexOf(self,args,ops,false))
 if(key==='includes')return jsBoolean(indexOf(self,args,ops,true)!==-1)
 if(key==='equals')return jsBoolean(equals(self,jsArg(args,0)))
 if(key==='copy')return copy(self,args)
 if(key==='write')return write(self,args,ops)
 if(key==='fill')return bufferFill(self,args,ops)
 if(key==='toJSON')return toJSON(self)
 if(key==='writeUIntBE'||key==='writeUIntLE'){
  const size=jsArg(args,2)
  if(size.kind!=='number'||!(size.value>=1&&size.value<=6&&size.value%1===0))return jsFault('t2p: Buffer '+key+' byteLength needs its original validation')
  if(jsArg(args,1).kind==='undefined'){typeError('offset','of type number',jsArg(args,1));return jsUndefined()}
  return writeInteger(viewOf(self),args,size.value,key==='writeUIntLE',false,jsArg(args,1))
 }
 const reading=integerShape(key,'read')
 if(reading.length===3){const view=viewOf(self);return readInteger(view,position(jsArg(args,0),view,reading[0]),reading[0],reading[1]===1,reading[2]===1)}
 const writing=integerShape(key,'write')
 return writeInteger(viewOf(self),args,writing[0],writing[1]===1,writing[2]===1,jsArg(args,1))
}
/** slice is this.subarray(start, end), which a subclass can replace. */
function jsCallSubarray(self:JsValue,args:JsValue[]):JsValue {return jsCall(jsGet(self,'subarray'),self,[jsArg(args,0),jsArg(args,1)])}
const translated:string[]=['subarray','slice','indexOf','lastIndexOf','includes','equals','copy','write','fill','toJSON','writeUIntBE','writeUIntLE']
function isTranslated(key:string):boolean {
 for(let i=0;i<translated.length;i++)if(translated[i]===key)return true
 return integerShape(key,'read').length===3||integerShape(key,'write').length===3
}
export function installBufferPrototype(target:JsValue,ops:BufferCodec):void {
 prototype=target
 const rows=bufferPrototypeMembers()
 for(let i=0;i<rows.length;i++)installMember(target,rows[i],ops)
}
function installMember(target:JsValue,row:BufferPrototypeMember,ops:BufferCodec):void {
 const origin=row.same===''?row.key:row.same
 if(!isTranslated(origin)){jsDeferredProperty(target,row.key,'node:buffer Buffer.prototype.'+row.key,row.accessor,true);return}
 if(target.kind!=='object'){jsFault('t2p: missing Buffer.prototype storage');return}
 defineData(target.value,row.key,row.same!==''?jsGet(target,row.same):jsSourceCallable(row.name,row.length,row.text,row.constructible,true,
  (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>call(origin,self,args,ops)),true,true,true)
}
