'use t2 static'
// node:crypto createHash, randomBytes and randomInt for Electron 44.7.0 run as Node 24.21.0
// (the Harness backend). The functions follow the captured Node 24 sources in
// node_crypto_metadata.ts: createHash is `return new Hash(algorithm, options)`,
// and Hash (internal/crypto/hash) validates the algorithm, stores a native
// handle under the module's private Symbol(kHandle), a `{[kFinalized]: false}`
// state under Symbol(kState), then runs LazyTransform, which sets `_options`.
// Electron's BoringSSL accepts exactly the names listed in SHA1_NAMES and
// SHA256_NAMES for those digests; other algorithms, other typed arrays, XOF
// lengths and streams stop at named boundaries.
import {type JsValue,type JsObject,jsUndefined,jsNull,jsString,jsBoolean,jsArg,jsGet,jsGetKey,jsSetKey,jsThrow,jsFault,
 jsTruthy,jsTypeof,jsToString,jsConstruct,jsErrorClass,jsTypeErrorClass,jsSourceCallable,jsHostObject,jsObjectNew,
 defineData,defineDataKey,jsSymbolDescribed,jsStrictEqual,jsRangeErrorClass,jsNumber,jsObjectValue,newObject,
 jsFunctionWithArity,objectPrototype} from './core.ts'
import {jsElectronNodeRandomUUID} from './electron_node_uuid.ts'
import {hostEntropyBytes} from './host_entropy.ts'
import {jsNodeError,jsNodeNativeError,jsNodeReceived,jsNodeRangeReceived} from './node_errors.ts'
import {jsNodeIsByteView,jsNodeChunkBytes} from './node_web_crypto.ts'
import {jsNodeFileBuffer,jsNodeBufferText} from './node_buffer_boundary.ts'
import {nodeRandomFillSyncCallable} from './node_http_metadata.ts'
import {encodingName} from './node_fs_options.ts'
import {utf8Encode} from './utf8.ts'
import {type NodeCryptoMethod,nodeCryptoMethods} from './node_crypto_metadata.ts'

declare function utf16UnitsIntrinsic(text:string):number[]
declare function utf16StringIntrinsic(units:number[],low:number,high:number):string
declare function wordAndIntrinsic(left:number,right:number):number
declare function wordOrIntrinsic(left:number,right:number):number
declare function wordXorIntrinsic(left:number,right:number):number
declare function wordLeftIntrinsic(left:number,right:number):number
declare function wordUnsignedRightIntrinsic(left:number,right:number):number
declare function wordNotIntrinsic(value:number):number
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V

// randomBytes(size) without a callback returns the module's one Buffer class over fresh entropy.
function randomBytesCall(self:JsValue,args:JsValue[]):JsValue {
 const size=jsArg(args,0)
 if(jsArg(args,1).kind!=='undefined')return jsFault('t2p: node:crypto randomBytes with a callback needs the original Buffer protocol')
 if(size.kind!=='number')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "size" argument must be of type number. Received '+jsNodeReceived(size)))
 if(size.value!==size.value||size.value<0||size.value>2147483647)
  return jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE','The value of "size" is out of range. It must be >= 0 && <= 2147483647. Received '+jsNodeRangeReceived(size.value)))
 if(size.value>4096)return jsFault('t2p: node:crypto randomBytes beyond 4096 bytes needs the native entropy pool')
 return jsNodeFileBuffer(hostEntropyBytes(size.value-size.value%1))
}

// internal/crypto/random uses an unsigned six-byte draw and discards the
// incomplete residue interval before reducing it modulo the requested range.
const RAND_MAX = 281474976710655
function randomIntBound(value: JsValue, name: string): number {
  if (value.kind === 'number' && value.value >= -9007199254740991 &&
      value.value <= 9007199254740991 && value.value % 1 === 0) return value.value
  jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE',
    'The "' + name + '" argument must be a safe integer. Received ' + jsNodeReceived(value)))
  return 0
}
function randomIntCall(self: JsValue, args: JsValue[]): JsValue {
  const first = jsArg(args, 0), second = jsArg(args, 1)
  const single = second.kind === 'undefined' || jsTypeof(second) === 'function'
  const callback = single ? second : jsArg(args, 2)
  if (callback.kind !== 'undefined' && jsTypeof(callback) !== 'function')
    return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE',
      'The "callback" argument must be of type function. Received ' + jsNodeReceived(callback)))
  const min = single ? 0 : randomIntBound(first, 'min')
  const max = randomIntBound(single ? first : second, 'max')
  if (max <= min) {
    const received = max === 0 && 1 / max < 0 ? '-0' : jsNodeRangeReceived(max)
    return jsThrow(jsNodeError(jsRangeErrorClass(), 'ERR_OUT_OF_RANGE',
      'The value of "max" is out of range. It must be greater than the value of "min" (' +
      jsToString(jsNumber(min)) + '). Received ' + received))
  }
  const range = max - min
  if (range > RAND_MAX) {
    const name = single ? 'max' : 'max - min'
    return jsThrow(jsNodeError(jsRangeErrorClass(), 'ERR_OUT_OF_RANGE',
      'The value of "' + name + '" is out of range. It must be <= 281474976710655. Received ' + jsNodeRangeReceived(range)))
  }
  if (callback.kind !== 'undefined')
    return jsFault('t2p: node:crypto randomInt callback requires the native asynchronous refill and nextTick queue')
  const limit = RAND_MAX - RAND_MAX % range
  while (true) {
    const bytes = hostEntropyBytes(6)
    let sample = 0
    for (let i = 0; i < 6; i++) sample = sample * 256 + bytes[i]
    if (sample < limit) return jsNumber((sample % range) + min)
  }
}

// FIPS 180-4 SHA-1 and SHA-256 over exact 32-bit words; sums stay below 2^53 before
// reduction. The number of chaining words, five or eight, tells the digests apart.
const ROUND:number[]=[1116352408,1899447441,3049323471,3921009573,961987163,1508970993,2453635748,2870763221,3624381080,310598401,607225278,1426881987,1925078388,2162078206,2614888103,3248222580,3835390401,4022224774,264347078,604807628,770255983,1249150122,1555081692,1996064986,2554220882,2821834349,2952996808,3210313671,3336571891,3584528711,113926993,338241895,666307205,773529912,1294757372,1396182291,1695183700,1986661051,2177026350,2456956037,2730485921,2820302411,3259730800,3345764771,3516065817,3600352804,4094571909,275423344,430227734,506948616,659060556,883997877,958139571,1322822218,1537002063,1747873779,1955562222,2024104815,2227730452,2361852424,2428436474,2756734187,3204031479,3329325298]
const WORD=4294967296
const HEX:string[]=['0','1','2','3','4','5','6','7','8','9','a','b','c','d','e','f']
interface Sha256 {h:number[];block:number[];length:number;done:boolean;digest:number[]}
function sha256New():Sha256 {
 return {h:[1779033703,3144134277,1013904242,2773480762,1359893119,2600822924,528734635,1541459225],block:[],length:0,done:false,digest:[]}
}
function sha1New():Sha256 {return {h:[1732584193,4023233417,2562383102,271733878,3285377520],block:[],length:0,done:false,digest:[]}}
function sha256Copy(state:Sha256):Sha256 {
 const h:number[]=[],block:number[]=[]
 for(let i=0;i<state.h.length;i++)h.push(state.h[i])
 for(let i=0;i<state.block.length;i++)block.push(state.block[i])
 return {h,block,length:state.length,done:false,digest:[]}
}
function rotate(x:number,n:number):number {return wordOrIntrinsic(wordUnsignedRightIntrinsic(x,n),wordLeftIntrinsic(x,32-n))}
function compressSha1(state:Sha256):void {
 const b=state.block,w:number[]=[],h=state.h
 for(let i=0;i<16;i++)w.push(((b[4*i]*256+b[4*i+1])*256+b[4*i+2])*256+b[4*i+3])
 for(let i=16;i<80;i++)w.push(rotate(wordXorIntrinsic(wordXorIntrinsic(w[i-3],w[i-8]),wordXorIntrinsic(w[i-14],w[i-16])),31))
 let a=h[0],c1=h[1],c2=h[2],d=h[3],e=h[4]
 for(let i=0;i<80;i++){
  const parity=wordXorIntrinsic(wordXorIntrinsic(c1,c2),d)
  const mixed=i<20?wordXorIntrinsic(wordAndIntrinsic(c1,c2),wordAndIntrinsic(wordNotIntrinsic(c1),d))
   :i<40||i>=60?parity
   :wordXorIntrinsic(wordXorIntrinsic(wordAndIntrinsic(c1,c2),wordAndIntrinsic(c1,d)),wordAndIntrinsic(c2,d))
  const round=i<20?1518500249:i<40?1859775393:i<60?2400959708:3395469782
  const next=(rotate(a,27)+mixed+e+round+w[i])%WORD
  e=d;d=c2;c2=rotate(c1,2);c1=a;a=next
 }
 h[0]=(h[0]+a)%WORD;h[1]=(h[1]+c1)%WORD;h[2]=(h[2]+c2)%WORD;h[3]=(h[3]+d)%WORD;h[4]=(h[4]+e)%WORD
 state.block=[]
}
function compress(state:Sha256):void {
 if(state.h.length===5){compressSha1(state);return}
 const b=state.block,w:number[]=[]
 for(let i=0;i<16;i++)w.push(((b[4*i]*256+b[4*i+1])*256+b[4*i+2])*256+b[4*i+3])
 for(let i=16;i<64;i++){
  const x=w[i-15],y=w[i-2]
  const s0=wordXorIntrinsic(wordXorIntrinsic(rotate(x,7),rotate(x,18)),wordUnsignedRightIntrinsic(x,3))
  const s1=wordXorIntrinsic(wordXorIntrinsic(rotate(y,17),rotate(y,19)),wordUnsignedRightIntrinsic(y,10))
  w.push((w[i-16]+s0+w[i-7]+s1)%WORD)
 }
 const h=state.h
 let a=h[0],c1=h[1],c2=h[2],d=h[3],e=h[4],f=h[5],g=h[6],k=h[7]
 for(let i=0;i<64;i++){
  const big1=wordXorIntrinsic(wordXorIntrinsic(rotate(e,6),rotate(e,11)),rotate(e,25))
  const choose=wordXorIntrinsic(wordAndIntrinsic(e,f),wordAndIntrinsic(wordNotIntrinsic(e),g))
  const t1=(k+big1+choose+ROUND[i]+w[i])%WORD
  const big0=wordXorIntrinsic(wordXorIntrinsic(rotate(a,2),rotate(a,13)),rotate(a,22))
  const major=wordXorIntrinsic(wordXorIntrinsic(wordAndIntrinsic(a,c1),wordAndIntrinsic(a,c2)),wordAndIntrinsic(c1,c2))
  const t2=(big0+major)%WORD
  k=g;g=f;f=e;e=(d+t1)%WORD;d=c2;c2=c1;c1=a;a=(t1+t2)%WORD
 }
 h[0]=(h[0]+a)%WORD;h[1]=(h[1]+c1)%WORD;h[2]=(h[2]+c2)%WORD;h[3]=(h[3]+d)%WORD
 h[4]=(h[4]+e)%WORD;h[5]=(h[5]+f)%WORD;h[6]=(h[6]+g)%WORD;h[7]=(h[7]+k)%WORD
 state.block=[]
}
function sha256Update(state:Sha256,bytes:number[]):void {
 for(let i=0;i<bytes.length;i++){
  state.block.push(bytes[i])
  if(state.block.length===64)compress(state)
 }
 state.length+=bytes.length
}
function sha256Finish(state:Sha256):number[] {
 if(state.done)return state.digest
 const bits=state.length*8,low=bits%WORD,high=(bits-low)/WORD
 state.block.push(128)
 if(state.block.length===64)compress(state)
 while(state.block.length!==56){state.block.push(0);if(state.block.length===64)compress(state)}
 const tail:number[]=[wordUnsignedRightIntrinsic(high,24),wordAndIntrinsic(wordUnsignedRightIntrinsic(high,16),255),wordAndIntrinsic(wordUnsignedRightIntrinsic(high,8),255),wordAndIntrinsic(high,255),
  wordUnsignedRightIntrinsic(low,24),wordAndIntrinsic(wordUnsignedRightIntrinsic(low,16),255),wordAndIntrinsic(wordUnsignedRightIntrinsic(low,8),255),wordAndIntrinsic(low,255)]
 for(let i=0;i<8;i++)state.block.push(tail[i])
 compress(state)
 const out:number[]=[]
 for(let i=0;i<state.h.length;i++){
  const v=state.h[i]
  out.push(wordUnsignedRightIntrinsic(v,24));out.push(wordAndIntrinsic(wordUnsignedRightIntrinsic(v,16),255))
  out.push(wordAndIntrinsic(wordUnsignedRightIntrinsic(v,8),255));out.push(wordAndIntrinsic(v,255))
 }
 state.done=true
 state.digest=out
 return out
}
function hexText(bytes:number[]):string {
 let text=''
 for(let i=0;i<bytes.length;i++)text+=HEX[wordUnsignedRightIntrinsic(bytes[i],4)]+HEX[wordAndIntrinsic(bytes[i],15)]
 return text
}

export function nodeSha256Bytes(data:number[]):string {
 const state=sha256New()
 sha256Update(state,data)
 return hexText(sha256Finish(state))
}

function base64Url(bytes:number[]):string {
 const alphabet=utf16UnitsIntrinsic('ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_')
 const units:number[]=[]
 let bits=0,buffer=0
 for(let i=0;i<bytes.length;i++){
  buffer=buffer*256+bytes[i]
  bits+=8
  while(bits>=6){
   bits-=6
   units.push(alphabet[wordUnsignedRightIntrinsic(buffer,bits)])
   buffer=wordAndIntrinsic(buffer,wordLeftIntrinsic(1,bits)-1)
  }
 }
 if(bits>0)units.push(alphabet[wordLeftIntrinsic(buffer,6-bits)])
 return utf16StringIntrinsic(units,0,units.length)
}

function oneShotHash(self:JsValue,args:JsValue[]):JsValue {
 const algorithm=jsArg(args,0),input=jsArg(args,1),options=jsArg(args,2)
 if(algorithm.kind!=='string')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "algorithm" argument must be of type string. Received '+jsNodeReceived(algorithm)))
 if(input.kind!=='string')return jsFault('t2p: crypto.hash input needs its original ArrayBufferView and validation protocol')
 if(options.kind!=='undefined'&&options.kind!=='string')return jsFault('t2p: crypto.hash options need the original live options protocol')
 const encoding=options.kind==='string'?encodingName(options.value):'hex'
 if(!isSha256(algorithm.value))return jsFault('t2p: crypto.hash digest algorithm "'+algorithm.value+'" is not translated yet')
 const state=sha256New()
 sha256Update(state,utf8Encode(input.value))
 const bytes=sha256Finish(state)
 if(encoding==='hex')return jsString(hexText(bytes))
 if(encoding==='base64url')return jsString(base64Url(bytes))
 return jsFault('t2p: crypto.hash output encoding needs the original digest codec')
}

/** Names Electron 44.7.0's BoringSSL resolves to SHA-256 (case-sensitive). */
const SHA256_NAMES:string[]=['sha256','SHA256','RSA-SHA256','sha256WithRSAEncryption']
function isSha256(name:string):boolean {
 for(let i=0;i<SHA256_NAMES.length;i++)if(SHA256_NAMES[i]===name)return true
 return false
}
/** The names it resolves to SHA-1. */
const SHA1_NAMES:string[]=['sha1','SHA1','RSA-SHA1','sha1WithRSAEncryption','DSA-SHA1','ecdsa-with-SHA1']
function isSha1(name:string):boolean {
 for(let i=0;i<SHA1_NAMES.length;i++)if(SHA1_NAMES[i]===name)return true
 return false
}
interface CryptoRealm {hash:JsValue;prototype:JsValue;createHash:JsValue;randomBytes:JsValue;randomInt:JsValue;randomUUID:JsValue;kHandle:JsValue;kState:JsValue;kFinalized:JsValue}
const realms:CryptoRealm[]=[]
// Native _Hash handles: the only objects `algorithm instanceof _Hash` accepts.
const handles=weakMapNewIntrinsic<JsObject,Sha256>()
const noHandle:Sha256=sha256New()

function method(key:string):NodeCryptoMethod {
 const methods=nodeCryptoMethods()
 for(let i=0;i<methods.length;i++)if(methods[i].key===key)return methods[i]
 return {key,name:'',length:0,text:jsToString(jsFault('t2p: node:crypto metadata lacks '+key)),constructible:false}
}
/** A native object whose own keys and prototype identity are not translated. */
function opaque(label:string):JsValue {
 const value=jsHostObject(jsNull(),label,[],false)
 if(value.kind==='object')value.value.prototypeBoundary=label
 return value
}
function finalized():JsValue {return jsThrow(jsNodeError(jsErrorClass(),'ERR_CRYPTO_HASH_FINALIZED','Digest already called'))}
function handleState(r:CryptoRealm,self:JsValue,operation:string):Sha256 {
 const handle=jsGetKey(self,r.kHandle)
 if(handle.kind==='object'&&weakMapHasIntrinsic(handles,handle.value))return weakMapGetIntrinsic(handles,handle.value,noHandle)
 jsFault('t2p: node:crypto Hash.prototype.'+operation+' on another receiver needs the original native handle protocol')
 return noHandle
}

function hashCall(r:CryptoRealm,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue {
 const algorithm=jsArg(args,0),options=jsArg(args,1)
 // if (!new.target) return new Hash(algorithm, options);
 if(newTarget.kind==='undefined')return jsConstruct(r.hash,[algorithm,options])
 if(algorithm.kind==='object'&&algorithm.value.internal.kind==='proxy')return jsFault('t2p: node:crypto Hash instanceof on a Proxy algorithm is not translated yet')
 const isCopy=algorithm.kind==='object'&&weakMapHasIntrinsic(handles,algorithm.value)
 if(!isCopy&&algorithm.kind!=='string')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "algorithm" argument must be of type string. Received '+jsNodeReceived(algorithm)))
 if(jsTypeof(options)==='object'&&options.kind!=='null'&&jsGet(options,'outputLength').kind!=='undefined')return jsFault('t2p: node:crypto Hash options.outputLength needs the original XOF digest protocol')
 let state=noHandle
 if(isCopy&&algorithm.kind==='object'){
  const source=weakMapGetIntrinsic(handles,algorithm.value,noHandle)
  if(source.done)return jsFault('t2p: copying a digested native Hash handle is not translated yet')
  state=sha256Copy(source)
 }else if(algorithm.kind==='string'){
  if(isSha1(algorithm.value))state=sha1New()
  else if(isSha256(algorithm.value))state=sha256New()
  else return jsFault('t2p: node:crypto digest algorithm "'+algorithm.value+'" is not translated yet')
 }
 // The fresh receiver's chain is Hash.prototype, then LazyTransform/stream
 // prototypes, which define no kHandle, kState or _options setter.
 if(self.kind!=='object'||!jsStrictEqual(self.value.proto,r.prototype)||r.prototype.kind!=='object')return jsFault('t2p: node:crypto Hash construction for another newTarget needs the original LazyTransform receiver protocol')
 const props=r.prototype.value.props
 for(let i=0;i<props.length;i++){const key=props[i].key;if(key.kind==='string'&&key.value==='_options')return jsFault('t2p: node:crypto Hash.prototype._options needs the original LazyTransform assignment protocol')}
 const handle=opaque('node:crypto native Hash handle')
 if(handle.kind==='object')weakMapSetIntrinsic(handles,handle.value,state)
 defineDataKey(self.value,r.kHandle,handle,true,true,true)
 const record=jsObjectNew()
 if(record.kind==='object')defineDataKey(record.value,r.kFinalized,jsBoolean(false),true,true,true)
 defineDataKey(self.value,r.kState,record,true,true,true)
 // FunctionPrototypeCall(LazyTransform, this, options): this._options = options.
 defineData(self.value,'_options',options,true,true,true)
 return jsUndefined()
}
function updateCall(r:CryptoRealm,self:JsValue,args:JsValue[]):JsValue {
 const state=jsGetKey(self,r.kState)
 if(jsTruthy(jsGetKey(state,r.kFinalized)))return finalized()
 const data=jsArg(args,0),encoding=jsArg(args,1),view=jsNodeIsByteView(data)
 if(data.kind!=='string'&&!view)return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "data" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received '+jsNodeReceived(data)))
 // validateEncoding only rejects odd-length hex; native ParseEncoding then reads UTF-8.
 if(!view&&encoding.kind==='string'){const name=encodingName(encoding.value);if(name!=='utf8'&&name!=='utf-8')return jsFault('t2p: node:crypto Hash.update encoding '+encoding.value+' needs its original codec')}
 else if(!view&&encoding.kind!=='undefined'&&encoding.kind!=='null')return jsFault('t2p: node:crypto Hash.update encoding of another type needs its original normalization')
 const handle=handleState(r,self,'update')
 if(handle.done)return jsFault('t2p: updating a digested native Hash handle is not translated yet')
 sha256Update(handle,data.kind==='string'?utf8Encode(data.value):jsNodeChunkBytes(data))
 return self
}
function digestCall(r:CryptoRealm,self:JsValue,args:JsValue[]):JsValue {
 const state=jsGetKey(self,r.kState)
 if(jsTruthy(jsGetKey(state,r.kFinalized)))return finalized()
 // Explicit conversion of truthy values: outputEncoding && `${outputEncoding}`.
 const raw=jsArg(args,0)
 const encoding=jsTruthy(raw)?jsString(jsToString(raw)):raw
 const handle=handleState(r,self,'digest')
 const bytes=sha256Finish(handle)
 jsSetKey(state,r.kFinalized,jsBoolean(true))
 // An unknown or falsy encoding returns a Buffer.
 return jsNodeBufferText(bytes,encoding.kind==='string'?encoding.value:'')
}
function copyCall(r:CryptoRealm,self:JsValue,args:JsValue[]):JsValue {
 const state=jsGetKey(self,r.kState)
 if(jsTruthy(jsGetKey(state,r.kFinalized)))return finalized()
 return jsConstruct(r.hash,[jsGetKey(self,r.kHandle),jsArg(args,0)])
}
function sourceMethod(key:string,call:(self:JsValue,args:JsValue[])=>JsValue):JsValue {
 const m=method(key)
 return jsSourceCallable(m.name,m.length,m.text,m.constructible,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>call(self,args))
}
function realm():CryptoRealm {
 if(realms.length>0)return realms[0]
 const kHandle=jsSymbolDescribed('kHandle'),kState=jsSymbolDescribed('kState'),kFinalized=jsSymbolDescribed('kFinalized')
 const r:CryptoRealm={hash:jsUndefined(),prototype:jsUndefined(),createHash:jsUndefined(),randomBytes:jsUndefined(),randomInt:jsUndefined(),randomUUID:jsElectronNodeRandomUUID(),kHandle,kState,kFinalized}
 realms.push(r)
 const m=method('Hash')
 const hash=jsSourceCallable(m.name,m.length,m.text,m.constructible,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>hashCall(r,newTarget,self,args))
 r.hash=hash
 r.prototype=jsGet(hash,'prototype')
 // ObjectSetPrototypeOf(Hash.prototype, LazyTransform.prototype) and
 // ObjectSetPrototypeOf(Hash, LazyTransform): the stream chain is not translated.
 if(hash.kind==='object'){hash.value.proto=opaque('node:crypto LazyTransform');hash.value.prototypeBoundary='node:crypto Hash'}
 const prototype=r.prototype
 if(prototype.kind==='object'){
  prototype.value.proto=opaque('node:crypto LazyTransform.prototype')
  prototype.value.prototypeBoundary='node:crypto Hash.prototype'
  defineData(prototype.value,'copy',sourceMethod('Hash.prototype.copy',(self:JsValue,args:JsValue[]):JsValue=>copyCall(r,self,args)),true,true,true)
  defineData(prototype.value,'_transform',sourceMethod('Hash.prototype._transform',(self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: node:crypto Hash._transform needs the original LazyTransform stream protocol')),true,true,true)
  defineData(prototype.value,'_flush',sourceMethod('Hash.prototype._flush',(self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: node:crypto Hash._flush needs the original LazyTransform stream protocol')),true,true,true)
  defineData(prototype.value,'update',sourceMethod('Hash.prototype.update',(self:JsValue,args:JsValue[]):JsValue=>updateCall(r,self,args)),true,true,true)
  defineData(prototype.value,'digest',sourceMethod('Hash.prototype.digest',(self:JsValue,args:JsValue[]):JsValue=>digestCall(r,self,args)),true,true,true)
 }
 // function createHash(algorithm, options) { return new Hash(algorithm, options); }
 r.createHash=sourceMethod('createHash',(self:JsValue,args:JsValue[]):JsValue=>jsConstruct(r.hash,[jsArg(args,0),jsArg(args,1)]))
 r.randomBytes=sourceMethod('randomBytes',randomBytesCall)
 r.randomInt=sourceMethod('randomInt',randomIntCall)
 return r
}
/** timingSafeEqual is a native function: no name, length 0, every byte compared. */
function timingSafeEqual(self:JsValue,args:JsValue[]):JsValue {
 const sides:number[][]=[]
 for(let i=0;i<2;i++){
  const value=jsArg(args,i)
  if(value.kind==='object'&&!jsNodeIsByteView(value))return jsFault('t2p: node:crypto timingSafeEqual needs the original ArrayBuffer and TypedArray protocol')
  if(value.kind!=='object')return jsThrow(jsNodeNativeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',
   'The "buf'+jsToString(jsNumber(i+1))+'" argument must be an instance of ArrayBuffer, Buffer, TypedArray, or DataView.'))
  sides.push(jsNodeChunkBytes(value))
 }
 if(sides[0].length!==sides[1].length)
  return jsThrow(jsNodeNativeError(jsRangeErrorClass(),'ERR_CRYPTO_TIMING_SAFE_EQUAL_LENGTH','Input buffers must have the same byte length'))
 let difference=0
 for(let i=0;i<sides[0].length;i++)difference=wordOrIntrinsic(difference,wordXorIntrinsic(sides[0][i],sides[1][i]))
 return jsBoolean(difference===0)
}
let timingSafeEqualValue:JsValue=jsUndefined()
export function jsElectronNodeCryptoBinding(name:string):JsValue {
 const r=realm()
 if(name==='randomFillSync'){
  const m=nodeRandomFillSyncCallable
  return jsSourceCallable(m.name,m.length,m.text,true,true,(c:JsValue,t:JsValue,s:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: node:crypto randomFillSync is not translated yet'))
 }
 if(name==='timingSafeEqual'){
  if(timingSafeEqualValue.kind==='undefined')timingSafeEqualValue=jsFunctionWithArity('',0,timingSafeEqual)
  return timingSafeEqualValue
 }
 if(name==='createHash')return r.createHash
 if(name==='randomBytes')return r.randomBytes
 if(name==='randomInt')return r.randomInt
 if(name==='randomUUID')return r.randomUUID
 return jsFault('t2p: node:crypto.'+name+' is not translated yet')
}

let cryptoModule: JsValue = jsUndefined()
export function jsElectronNodeCryptoModule(): JsValue {
  if (cryptoModule.kind === 'undefined') {
    const names = ['hash', 'createHash', 'randomBytes', 'randomInt', 'randomUUID', 'timingSafeEqual', 'randomFillSync']
    const value = jsHostObject(jsObjectValue(objectPrototype), 'node:crypto', names, false)
    if (value.kind !== 'object') return value
    for (let i = 0; i < names.length; i++)
      defineData(value.value, names[i], names[i]==='hash'?sourceMethod('hash',oneShotHash):jsElectronNodeCryptoBinding(names[i]), true, true, true)
    cryptoModule = value
  }
  return cryptoModule
}
