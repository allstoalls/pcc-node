'use t2 static'
// Node Web Crypto and the fixed-length unsigned-byte view used by the
// original Harness UUID generator. Iterators observe the same backing cells
// across refills. Native entropy completes before any byte is published.
import {type JsObject,type JsValue,jsUndefined,jsObjectValue,objectPrototype,arrayPrototype,jsHostObject,jsPartialHostObject,jsAdmitSymbolKeys,
 jsWellKnownSymbol,jsGet,jsArrayNew,jsSetIndex,jsGetIndex,jsCall,jsConstruct,jsArg,jsNumber,jsToNumber,jsString,jsToString,jsSameValue,jsThrow,
 jsTypeErrorClass,jsRangeErrorClass,jsThrowTypeError,jsSourceCallable,jsSourceHostFunction,jsFunctionPropertyBoundary,jsInstallSpeciesGetter,defineData,defineDataKey,defineAccessor,defineAccessorKey,jsFault,jsNativeFunctionNew,jsFunctionWithArity} from './core.ts'
import {hostEntropyBytes} from './host_entropy.ts'
import {jsNodeError} from './node_errors.ts'
import {jsDomExceptionClass} from './dom_exception.ts'
import {cryptoClassText,randomValuesText,uint8Text,typedClassText,typedValuesText,typedLengthText,typedByteLengthText,typedByteOffsetText,typedTagText,deferredTypedMembers} from './node_web_crypto_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
interface ByteView {length:number;storage:JsValue;initial:number[]}
const slots:WeakMap<JsObject,ByteView[]>=weakMapNewIntrinsic()
const intrinsicValues=jsGet(jsObjectValue(arrayPrototype),'values')
let uint8=jsUndefined(),cryptoClass=jsUndefined(),cryptoObject=jsUndefined()
function view(value:JsValue):ByteView[] {
 const empty:ByteView[]=[]
 if(value.kind!=='object')return empty
 return weakMapGetIntrinsic(slots,value.value,empty)
}
function backing(v:ByteView):JsValue{
 if(v.storage.kind==='undefined'){
  if(v.length>1048576)return jsFault('t2p: unsigned-byte view exceeds the bounded materialization size')
  const bytes:JsValue[]=[]
  for(let i=0;i<v.length;i++)bytes.push(jsNumber(v.initial.length===0?0:v.initial[i]))
  v.storage=jsArrayNew(bytes);v.initial=[]
 }
 return v.storage
}
function makeView(self:JsValue,args:JsValue[]):JsValue{
 const raw=jsArg(args,0)
 let length=0
 let initial:number[]=[]
 if(raw.kind==='object'){
  if(view(raw).length===0)return jsFault('t2p: unsigned-byte construction needs a known typed-array, array-like or iterator source')
  initial=jsNodeChunkBytes(raw);length=initial.length
 }else{
  const number=jsToNumber(raw)
  length=number!==number?0:number-number%1
  if(number===1/0||number===-1/0||length<0)return jsThrow(jsConstruct(jsRangeErrorClass(),[jsString('Invalid typed array length: '+jsToString(raw))]))
 }
 if(length>1048576)return jsFault('t2p: unsigned-byte allocation exceeds the admitted view extent')
 const state:ByteView={length,storage:jsUndefined(),initial}
 if(self.kind!=='object')return jsFault('t2p: missing unsigned-byte receiver')
 const allowed=['constructor','length','byteLength','byteOffset','BYTES_PER_ELEMENT','values','then','toString','valueOf']
 const shell=jsHostObject(self.value.proto, 'Uint8Array',allowed,false)
 if(shell.kind!=='object')return jsFault('t2p: missing unsigned-byte property boundary')
 self.value.internal=shell.value.internal
 jsAdmitSymbolKeys(self,[jsWellKnownSymbol('iterator'),jsWellKnownSymbol('toPrimitive'),jsWellKnownSymbol('toStringTag')])
 const stored:ByteView[]=[state]
 weakMapSetIntrinsic(slots,self.value,stored)
 return self
}
function sizeGetter(proto:JsObject,key:string,text:string):void{
 const get=jsSourceCallable('get '+key,0,text,false,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
  const owner=view(self)
  if(owner.length===0){
   if(self.kind==='object'||self.kind==='symbol')return jsFault('t2p: typed array receiver diagnostic needs the native object display')
   return jsThrowTypeError('Method get TypedArray.prototype.'+key+' called on incompatible receiver '+jsToString(self))
  }
  return jsNumber(key==='byteOffset'?0:owner[0].length)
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
 uint8=jsSourceHostFunction('Uint8Array',3,(self:JsValue,args:JsValue[]):JsValue=>jsThrowTypeError("Constructor Uint8Array requires 'new'"),makeView,uint8Text)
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
  return jsCall(intrinsicValues,backing(owner[0]),[])
 })
 defineData(root.value,'values',values,false,true,true);defineDataKey(root.value,jsWellKnownSymbol('iterator'),values,false,true,true)
 return uint8
}

/** The buffer constructors have their identity, prototype, tag and isView.
 * Byte views here own their cells, so no program value is a buffer yet and
 * creating one, like the members that read its storage, is a named boundary. */
let arrayBuffer=jsUndefined(),sharedArrayBuffer=jsUndefined()
function bufferClass(name:string,members:string[]):JsValue{
 const constructor=jsNativeFunctionNew(name,1,(self:JsValue,args:JsValue[]):JsValue=>jsThrowTypeError('Constructor '+name+" requires 'new'"),
  (self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: new '+name+' needs its original storage shared with views'))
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
  arrayBuffer=bufferClass('ArrayBuffer',['byteLength','slice','maxByteLength','resizable','resize','transfer','transferToFixedLength','detached'])
  if(arrayBuffer.kind==='object')defineData(arrayBuffer.value,'isView',jsFunctionWithArity('isView',1,(self:JsValue,args:JsValue[]):JsValue=>({kind:'boolean',value:jsNodeIsByteView(jsArg(args,0))})),false,true,true)
 }
 return arrayBuffer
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
 const target=backing(state)
 for(let i=0;i<bytes.length;i++)jsSetIndex(target,i,jsNumber(bytes[i]))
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

/** Fresh byte view for a native stream chunk, with no aliases to host memory. */
// A native read owns its byte vector. Materialize boxed cells only if a live
// iterator or native mutation needs them.
export function jsNodeOwnedByteChunk(bytes:number[]):JsValue {
 const result=jsConstruct(jsNodeUint8Array(),[jsNumber(bytes.length)])
 view(result)[0].initial=bytes
 return result
}
export function jsNodeByteChunk(bytes:number[]):JsValue {
 const owned:number[]=[]
 for(let i=0;i<bytes.length;i++)owned.push(bytes[i])
 return jsNodeOwnedByteChunk(owned)
}
export function jsNodeIsByteView(value:JsValue):boolean {return view(value).length!==0}
export function jsNodeChunkBytes(value:JsValue):number[]{
 const owner=view(value)
 if(owner.length===0){jsThrowTypeError('Expected a Uint8Array byte chunk');return []}
 const state=owner[0],bytes:number[]=[]
 if(state.storage.kind==='undefined'){
  for(let i=0;i<state.length;i++)bytes.push(state.initial.length===0?0:state.initial[i])
 }else{
  for(let i=0;i<state.length;i++)bytes.push(jsToNumber(jsGetIndex(state.storage,i)))
 }
 return bytes
}
