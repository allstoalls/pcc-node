'use t2 static'
// Node Web Crypto and the fixed-length unsigned-byte view used by the
// original Harness UUID generator. Iterators observe the same backing cells
// across refills. Native entropy completes before any byte is published.
import {type JsObject,type JsValue,type JsByteView,type JsByteStore,jsUndefined,jsObjectValue,newObject,objectPrototype,arrayPrototype,jsPartialHostObject,jsAdmitSymbolKeys,
 jsWellKnownSymbol,jsGet,jsGetIndex,jsIsArray,jsArrayLength,jsToUint8,jsCall,jsConstruct,jsArg,jsNumber,jsToNumber,jsString,jsToString,jsSameValue,jsThrow,
 jsTypeErrorClass,jsRangeErrorClass,jsThrowTypeError,jsSourceCallable,jsSourceHostFunction,jsFunctionPropertyBoundary,jsInstallSpeciesGetter,defineData,defineDataKey,defineAccessor,defineAccessorKey,jsFault,jsNativeFunctionNew,jsFunctionWithArity} from './core.ts'
import {hostEntropyBytes} from './host_entropy.ts'
import {jsNodeError} from './node_errors.ts'
import {jsDomExceptionClass} from './dom_exception.ts'
import {cryptoClassText,randomValuesText,uint8Text,typedClassText,typedValuesText,typedLengthText,typedByteLengthText,typedByteOffsetText,typedTagText,deferredTypedMembers} from './node_web_crypto_metadata.ts'
const intrinsicValues=jsGet(jsObjectValue(arrayPrototype),'values')
let uint8=jsUndefined(),cryptoClass=jsUndefined(),cryptoObject=jsUndefined()
function view(value:JsValue):JsByteView[] {
 return value.kind==='object'&&value.value.internal.kind==='byte_view'?[value.value.internal.view]:[]
}
/** %TypedArray%.prototype.slice and others copy; subarray shares the store. */
function bytesOf(v:JsByteView):number[] {
 const bytes:number[]=[]
 for(let i=0;i<v.length;i++)bytes.push(v.store.bytes[v.offset+i])
 return bytes
}
function toIndex(value:JsValue,what:string):number {
 const number=jsToNumber(value),whole=number!==number?0:number-number%1
 if(number===1/0||number===-1/0||whole<0||whole>9007199254740991){jsThrow(jsConstruct(jsRangeErrorClass(),[jsString(what)]));return 0}
 return whole
}
function zeros(length:number):JsByteStore {
 const bytes:number[]=[]
 if(length>16777216)jsFault('t2p: unsigned-byte allocation exceeds the admitted view extent')
 for(let i=0;i<length;i++)bytes.push(0)
 return {bytes,buffer:jsUndefined()}
}
/** new Uint8Array(source, byteOffset, length) into self, also for a subclass. */
export function jsNodeConstructByteView(self:JsValue,args:JsValue[]):JsValue{
 const raw=jsArg(args,0)
 if(self.kind!=='object')return jsFault('t2p: missing unsigned-byte receiver')
 let store:JsByteStore={bytes:[],buffer:jsUndefined()},offset=0,length=0
 if(raw.kind==='object'){
  const source=raw.value.internal
  if(source.kind==='byte_buffer'){
   store=source.store
   offset=toIndex(jsArg(args,1),'Start offset is too large:')
   if(jsArg(args,2).kind==='undefined'){
    if(offset>store.bytes.length)return jsThrow(jsConstruct(jsRangeErrorClass(),[jsString('Start offset '+jsToString(jsNumber(offset))+' is outside the bounds of the buffer')]))
    length=store.bytes.length-offset
   }else{
    length=toIndex(jsArg(args,2),'Invalid typed array length: '+jsToString(jsArg(args,2)))
    if(offset+length>store.bytes.length)return jsThrow(jsConstruct(jsRangeErrorClass(),[jsString('Invalid typed array length: '+jsToString(jsNumber(length)))]))
   }
  }else if(source.kind==='byte_view'){store.bytes=bytesOf(source.view);length=source.view.length}
  else if(jsIsArray(raw)){
   length=jsArrayLength(raw)
   for(let i=0;i<length;i++)store.bytes.push(jsToUint8(jsGetIndex(raw,i)))
  }else return jsFault('t2p: unsigned-byte construction needs a known typed-array, array-like or iterator source')
 }else{
  length=toIndex(raw,'Invalid typed array length: '+jsToString(raw))
  store=zeros(length)
 }
 self.value.internal={kind:'byte_view',view:{store,offset,length}}
 return self
}
function sizeGetter(proto:JsObject,key:string,text:string):void{
 const get=jsSourceCallable('get '+key,0,text,false,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
  const owner=view(self)
  if(owner.length===0){
   if(self.kind==='object'||self.kind==='symbol')return jsFault('t2p: typed array receiver diagnostic needs the native object display')
   return jsThrowTypeError('Method get TypedArray.prototype.'+key+' called on incompatible receiver '+jsToString(self))
  }
  return jsNumber(key==='byteOffset'?owner[0].offset:owner[0].length)
 })
 defineAccessor(proto,key,get,jsUndefined(),false)
}
function deferredStatic(owner:JsObject,label:string,key:string,arity:number):void{
 defineData(owner,key,jsFunctionWithArity(key,arity,(self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: '+label+'.'+key+' is not translated yet')),false,true,true)
}
export function jsNodeUint8Array():JsValue{
 if(uint8.kind!=='undefined')return uint8
 const abstract=(self:JsValue,args:JsValue[]):JsValue=>jsThrowTypeError('Abstract class TypedArray not directly constructable')
 const base=jsSourceHostFunction('TypedArray',0,abstract,abstract,typedClassText)
 const root=jsPartialHostObject(jsObjectValue(objectPrototype),'TypedArray.prototype',deferredTypedMembers)
 const proto=jsPartialHostObject(root,'Uint8Array.prototype',[])
 uint8=jsSourceHostFunction('Uint8Array',3,(self:JsValue,args:JsValue[]):JsValue=>jsThrowTypeError("Constructor Uint8Array requires 'new'"),jsNodeConstructByteView,uint8Text)
 if(uint8.kind!=='object'||base.kind!=='object'||root.kind!=='object'||proto.kind!=='object')return jsFault('t2p: missing typed array constructor')
 jsAdmitSymbolKeys(root,[jsWellKnownSymbol('iterator'),jsWellKnownSymbol('toStringTag'),jsWellKnownSymbol('toPrimitive')])
 jsAdmitSymbolKeys(proto,[jsWellKnownSymbol('iterator'),jsWellKnownSymbol('toStringTag'),jsWellKnownSymbol('toPrimitive')])
 uint8.value.proto=base
 defineData(base.value,'prototype',root,false,false,false);defineData(root.value,'constructor',base,false,true,true)
 defineData(uint8.value,'prototype',proto,false,false,false);defineData(proto.value,'constructor',uint8,false,true,true)
 // The remaining own keys of both constructors, so their inventories are complete.
 deferredStatic(base.value,'TypedArray','of',0);deferredStatic(base.value,'TypedArray','from',1);jsInstallSpeciesGetter(base)
 defineData(uint8.value,'BYTES_PER_ELEMENT',jsNumber(1),false,false,false)
 deferredStatic(uint8.value,'Uint8Array','fromBase64',1);deferredStatic(uint8.value,'Uint8Array','fromHex',1)
 defineData(proto.value,'BYTES_PER_ELEMENT',jsNumber(1),false,false,false)
 const tag=jsSourceCallable('get [Symbol.toStringTag]',0,typedTagText,false,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>view(self).length===0?jsUndefined():jsString('Uint8Array'))
 defineAccessorKey(root.value,jsWellKnownSymbol('toStringTag'),tag,jsUndefined(),false)
 sizeGetter(root.value,'length',typedLengthText);sizeGetter(root.value,'byteLength',typedByteLengthText);sizeGetter(root.value,'byteOffset',typedByteOffsetText)
 const values=jsSourceCallable('values',0,typedValuesText,false,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
  const owner=view(self)
  if(owner.length===0)return jsThrowTypeError('this is not a typed array.')
  return jsCall(intrinsicValues,self,[])
 })
 defineData(root.value,'values',values,false,true,true);defineDataKey(root.value,jsWellKnownSymbol('iterator'),values,false,true,true)
 const buffer=jsSourceCallable('get buffer',0,'function get buffer() { [native code] }',false,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
  const owner=view(self)
  return owner.length===0?jsFault('t2p: typed array receiver diagnostic needs the native object display'):jsNodeArrayBufferOf(owner[0].store)
 })
 defineAccessor(root.value,'buffer',buffer,jsUndefined(),false)
 const methods:string[]=['set','subarray','slice','fill'],arity:number[]=[1,2,2,1]
 for(let i=0;i<methods.length;i++){
  const name=methods[i]
  defineData(root.value,name,jsSourceCallable(name,arity[i],'function '+name+'() { [native code] }',false,true,
   (c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>viewMethod(name,self,args)),false,true,true)
 }
 return uint8
}
/** A relative index of slice, subarray and fill. */
function relative(value:JsValue,length:number,otherwise:number):number {
 if(value.kind==='undefined')return otherwise
 const n=jsToNumber(value)
 if(n!==n)return 0
 const whole=n===1/0||n===-1/0?n:n-n%1
 return whole<0?(length+whole<0?0:length+whole):whole>length?length:whole
}
/** set, subarray, slice and fill of %TypedArray%.prototype for byte views. */
function viewMethod(name:string,self:JsValue,args:JsValue[]):JsValue {
 const owner=view(self)
 if(owner.length===0)return jsThrowTypeError('this is not a typed array.')
 const v=owner[0]
 if(name==='set'){
  const source=jsArg(args,0),raw=jsToNumber(jsArg(args,1)),at=raw!==raw?0:raw===1/0||raw===-1/0?raw:raw-raw%1
  if(at<0)return jsThrow(jsConstruct(jsRangeErrorClass(),[jsString('offset is out of bounds')]))
  let bytes:number[]=[]
  const from=view(source)
  if(from.length===1)bytes=bytesOf(from[0])
  else if(jsIsArray(source))for(let i=0;i<jsArrayLength(source);i++)bytes.push(jsToUint8(jsGetIndex(source,i)))
  else return jsFault('t2p: typed array set of this source is not translated yet')
  if(at+bytes.length>v.length)return jsThrow(jsConstruct(jsRangeErrorClass(),[jsString('offset is out of bounds')]))
  for(let i=0;i<bytes.length;i++)v.store.bytes[v.offset+at+i]=bytes[i]
  return jsUndefined()
 }
 if(name==='fill'){
  const byte=jsToUint8(jsArg(args,0)),start=relative(jsArg(args,1),v.length,0),end=relative(jsArg(args,2),v.length,v.length)
  for(let i=start;i<end;i++)v.store.bytes[v.offset+i]=byte
  return self
 }
 // A subclass chooses its own result through Symbol.species.
 if(!jsSameValue(jsGet(self,'constructor'),uint8))return jsFault('t2p: typed array '+name+' of a subclass needs its species constructor')
 const start=relative(jsArg(args,0),v.length,0),end=relative(jsArg(args,1),v.length,v.length)
 const length=end>start?end-start:0
 if(name==='subarray')return jsConstruct(uint8,[jsNodeArrayBufferOf(v.store),jsNumber(v.offset+start),jsNumber(length)])
 const copy:number[]=[]
 for(let i=0;i<length;i++)copy.push(v.store.bytes[v.offset+start+i])
 return jsNodeOwnedByteChunk(copy)
}

/** ArrayBuffer has its identity, prototype, tag, isView, byteLength, slice and
 * fixed-length construction; resizing and SharedArrayBuffer are named boundaries. */
let arrayBuffer=jsUndefined(),sharedArrayBuffer=jsUndefined()
function bufferClass(name:string,members:string[]):JsValue{
 const constructor=jsNativeFunctionNew(name,1,(self:JsValue,args:JsValue[]):JsValue=>jsThrowTypeError('Constructor '+name+" requires 'new'"),
  (self:JsValue,args:JsValue[]):JsValue=>{
   if(name!=='ArrayBuffer'||self.kind!=='object'||jsArg(args,1).kind!=='undefined')return jsFault('t2p: new '+name+' needs its original shared or resizable storage')
   const store=zeros(toIndex(jsArg(args,0),'Array buffer allocation failed'))
   self.value.internal={kind:'byte_buffer',store};store.buffer=self
   return self
  })
 const proto=jsPartialHostObject(jsObjectValue(objectPrototype),name+'.prototype',members)
 if(constructor.kind!=='object'||proto.kind!=='object')return jsFault('t2p: missing '+name+' constructor')
 jsFunctionPropertyBoundary(constructor,name,[])
 jsAdmitSymbolKeys(constructor,[jsWellKnownSymbol('hasInstance'),jsWellKnownSymbol('toPrimitive'),jsWellKnownSymbol('toStringTag')])
 jsAdmitSymbolKeys(proto,[jsWellKnownSymbol('iterator'),jsWellKnownSymbol('toPrimitive'),jsWellKnownSymbol('toStringTag')])
 defineData(constructor.value,'prototype',proto,false,false,false);defineData(proto.value,'constructor',constructor,false,true,true)
 defineDataKey(proto.value,jsWellKnownSymbol('toStringTag'),jsString(name),false,false,true)
 return constructor
}
export function jsNodeBufferClass(shared:boolean):JsValue{
 if(shared){
  if(sharedArrayBuffer.kind==='undefined')sharedArrayBuffer=bufferClass('SharedArrayBuffer',['byteLength','slice','maxByteLength','growable','grow'])
  return sharedArrayBuffer
 }
 if(arrayBuffer.kind==='undefined'){
  arrayBuffer=bufferClass('ArrayBuffer',['maxByteLength','resizable','resize','transfer','transferToFixedLength','detached'])
  if(arrayBuffer.kind==='object')defineData(arrayBuffer.value,'isView',jsFunctionWithArity('isView',1,(self:JsValue,args:JsValue[]):JsValue=>({kind:'boolean',value:jsNodeIsByteView(jsArg(args,0))})),false,true,true)
  const proto=jsGet(arrayBuffer,'prototype')
  if(proto.kind==='object'){
   defineAccessor(proto.value,'byteLength',jsSourceCallable('get byteLength',0,'function get byteLength() { [native code] }',false,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>
    self.kind==='object'&&self.value.internal.kind==='byte_buffer'?jsNumber(self.value.internal.store.bytes.length):jsFault('t2p: ArrayBuffer receiver diagnostic needs the native object display')),jsUndefined(),false)
   defineData(proto.value,'slice',jsSourceCallable('slice',2,'function slice() { [native code] }',false,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
    if(self.kind!=='object'||self.value.internal.kind!=='byte_buffer')return jsFault('t2p: ArrayBuffer receiver diagnostic needs the native object display')
    const bytes=self.value.internal.store.bytes,start=relative(jsArg(args,0),bytes.length,0),end=relative(jsArg(args,1),bytes.length,bytes.length),copy:number[]=[]
    for(let i=start;i<end;i++)copy.push(bytes[i])
    return jsNodeArrayBufferOf({bytes:copy,buffer:jsUndefined()})
   }),false,true,true)
  }
 }
 return arrayBuffer
}
/** The ArrayBuffer object of a store, created when a program first asks for it. */
export function jsNodeArrayBufferOf(store:JsByteStore):JsValue {
 if(store.buffer.kind==='undefined')store.buffer=jsObjectValue(newObject(jsGet(jsNodeBufferClass(false),'prototype'),{kind:'byte_buffer',store}))
 return store.buffer
}
function randomValues(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue{
 if(!jsSameValue(self,cryptoObject))return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_THIS','Value of "this" must be of type Crypto'))
 if(args.length===0)return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_MISSING_ARGS',"Failed to execute 'getRandomValues' on 'Crypto': 1 argument required, but only 0 present."))
 const value=jsArg(args,0),owner=view(value)
 if(owner.length===0)return jsThrow(jsConstruct(jsDomExceptionClass(),[jsString('The data argument must be an integer-type TypedArray'),jsString('TypeMismatchError')]))
 const state=owner[0]
 if(state.length>65536)return jsThrow(jsConstruct(jsDomExceptionClass(),[jsString('The requested length exceeds 65,536 bytes'),jsString('QuotaExceededError')]))
 const bytes:number[]=[]
 while(bytes.length<state.length){
  let n=state.length-bytes.length
  if(n>4096)n=4096
  const part=hostEntropyBytes(n)
  for(let i=0;i<part.length;i++)bytes.push(part[i])
 }
 for(let i=0;i<bytes.length;i++)state.store.bytes[state.offset+i]=bytes[i]
 return value
}
export function jsNodeWebCrypto(asClass:boolean):JsValue{
 if(cryptoClass.kind==='undefined'){
  cryptoClass=jsSourceHostFunction('Crypto',0,(self:JsValue,args:JsValue[]):JsValue=>jsThrowTypeError("Class constructor Crypto cannot be invoked without 'new'"),
   (self:JsValue,args:JsValue[]):JsValue=>jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_ILLEGAL_CONSTRUCTOR','Illegal constructor')),cryptoClassText)
  const proto=jsPartialHostObject(jsObjectValue(objectPrototype),'Crypto.prototype',['subtle','randomUUID'])
  if(cryptoClass.kind!=='object'||proto.kind!=='object')return jsFault('t2p: missing Web Crypto prototype')
  jsAdmitSymbolKeys(proto,[jsWellKnownSymbol('toStringTag'),jsWellKnownSymbol('toPrimitive')])
  defineData(cryptoClass.value,'prototype',proto,false,false,false);defineData(proto.value,'constructor',cryptoClass,false,true,true)
  defineDataKey(proto.value,jsWellKnownSymbol('toStringTag'),jsString('Crypto'),false,false,true)
  defineData(proto.value,'getRandomValues',jsSourceCallable('getRandomValues',1,randomValuesText,true,true,randomValues),true,true,true)
  cryptoObject=jsPartialHostObject(proto,'Crypto',[])
  jsAdmitSymbolKeys(cryptoObject,[jsWellKnownSymbol('toStringTag'),jsWellKnownSymbol('toPrimitive')])
 }
 return asClass?cryptoClass:cryptoObject
}
export function jsNodeCryptoGlobalGet(self:JsValue,global:JsValue):JsValue {
 if(self.kind!=='undefined'&&self.kind!=='null'&&!jsSameValue(self,global))return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_THIS','Value of "this" must be of type nullish or must be the global object'))
 return jsNodeWebCrypto(false)
}

/** Fresh byte view for a native stream chunk, with no aliases to host memory.
 * The view owns the given vector. */
export function jsNodeOwnedByteChunk(bytes:number[]):JsValue {
 const proto=jsGet(jsNodeUint8Array(),'prototype')
 return jsObjectValue(newObject(proto,{kind:'byte_view',view:{store:{bytes,buffer:jsUndefined()},offset:0,length:bytes.length}}))
}
export function jsNodeByteChunk(bytes:number[]):JsValue {
 const owned:number[]=[]
 for(let i=0;i<bytes.length;i++)owned.push(bytes[i])
 return jsNodeOwnedByteChunk(owned)
}
export function jsNodeIsByteView(value:JsValue):boolean {return view(value).length!==0}
/** Store bytes into a view from offset, as a native read fills its target. */
export function jsNodeByteViewWrite(value:JsValue,offset:number,bytes:number[]):void {
 const owner=view(value)
 if(owner.length===0||offset+bytes.length>owner[0].length){jsFault('t2p: native bytes exceed their target view');return}
 const v=owner[0]
 for(let i=0;i<bytes.length;i++)v.store.bytes[v.offset+offset+i]=bytes[i]
}
export function jsNodeChunkBytes(value:JsValue):number[]{
 const owner=view(value)
 if(owner.length===0){jsThrowTypeError('Expected a Uint8Array byte chunk');return []}
 return bytesOf(owner[0])
}
