'use t2 static'
// node:util exports of Node 24.21 under Electron 44.7.0 run as Node, translated
// from lib/util.js, lib/internal/util.js and lib/internal/util/comparisons.js.
import {type JsValue,jsUndefined,jsString,jsNumber,jsBoolean,jsArg,jsGet,jsGetKey,jsTypeof,jsStrictEqual,jsSameValue,jsTruthy,jsThrow,jsFault,
 jsIsArray,jsSourceCallable,jsTypeErrorClass,jsRangeErrorClass,jsErrorClass,jsWellKnownSymbol,jsToString,jsHasOwnPropertyKey,jsInstanceOf,ordinaryInstanceOf,
 arrayIndex,ownKeys,jsRelational,jsArrayGlobal,jsBigIntGlobal,jsBooleanGlobal,jsFunctionGlobal,jsNumberGlobal,jsObjectGlobal,jsStringGlobal,jsSymbolGlobal,
 jsMapClass,jsSetClass,jsWeakMapClass,jsWeakSetClass,jsPrimordialPropertyIsEnumerable,jsPrimordialOwnPropertyKeys,jsPrimordialGetOwnPropertyDescriptor,
 jsPrimordialGetPrototypeOf,jsPrimordialObjectToString,jsRegisteredSymbol,jsFunctionWithArity,jsCall,defineData,defineDataKey,objectDefineProperty} from './core.ts'
import {jsDateGlobal} from './date.ts'
import {jsRegExpGlobal} from './regexp.ts'
import {jsPromiseGlobal,jsPromiseCapability} from './promise.ts'
import {jsNodeUint8Array,jsNodeIsByteView} from './node_web_crypto.ts'
import {jsElectronNodeBuffer} from './node_buffer_boundary.ts'
import {jsNodeError,jsNodeReceived,jsNodeRangeReceived} from './node_errors.ts'
import {nodeUtilIsDeepStrictEqualText,nodeUtilGetSystemErrorNameText,nodeUtilGetSystemErrorMessageText,nodeUtilPromisifyText,nodeUtilPromisifiedText,nodeUvErrors} from './node24_export_metadata.ts'

const kStrict=2,kStrictWithoutPrototypes=3
const kNoIterator=0,kIsArray=1

// comparisons.js's memos: `set` is its SafeSet of objects, by identity. An
// inactive record stands for its `memos` of null and is never written.
interface Memos {active:boolean;set:JsValue[];hasSet:boolean;a:JsValue;b:JsValue;c:JsValue;d:JsValue;deep:boolean}
function inactiveMemos():Memos {return {active:false,set:[],hasSet:false,a:jsUndefined(),b:jsUndefined(),c:jsUndefined(),d:jsUndefined(),deep:false}}
function setHas(set:JsValue[],value:JsValue):number {for(let i=0;i<set.length;i++)if(jsStrictEqual(set[i],value))return i;return -1}
function setAdd(set:JsValue[],value:JsValue):void {if(setHas(set,value)<0)set.push(value)}
function setDelete(set:JsValue[],value:JsValue):void {const at=setHas(set,value);if(at<0)return;for(let i=at;i+1<set.length;i++)set[i]=set[i+1];set.pop()}

// wellKnownConstructors. ArrayBuffer, DataView and the typed arrays other than
// Uint8Array are not provided by this runtime, so no value here can have one
// as its constructor.
let wellKnown:JsValue[]=[]
function isWellKnownConstructor(value:JsValue):boolean {
 if(wellKnown.length===0)wellKnown=[jsArrayGlobal(),jsBigIntGlobal(),jsBooleanGlobal(),jsElectronNodeBuffer(),jsDateGlobal(),jsErrorClass(),jsFunctionGlobal(),
  jsMapClass(),jsNumberGlobal(),jsObjectGlobal(),jsPromiseGlobal(),jsRegExpGlobal(),jsSetClass(),jsStringGlobal(),jsSymbolGlobal(),jsNodeUint8Array(),jsWeakMapClass(),jsWeakSetClass()]
 return setHas(wellKnown,value)>=0
}
// The internal variants this file compares, as strings: '' for a primitive,
// 'object' for any other object. Each one is compared against a literal tag.
function kind(value:JsValue):string {
 if(value.kind!=='object')return ''
 const internal=value.value.internal
 if(internal.kind==='set')return 'set'
 if(internal.kind==='map')return 'map'
 if(internal.kind==='date')return 'date'
 if(internal.kind==='regexp')return 'regexp'
 if(internal.kind==='boxed')return 'boxed'
 if(internal.kind==='weakmap')return 'weakmap'
 if(internal.kind==='weakset')return 'weakset'
 if(internal.kind==='promise')return 'promise'
 if(internal.kind==='error')return 'error'
 return 'object'
}
function isAnyArrayBuffer(value:JsValue):boolean {
 if(value.kind!=='object')return false
 const internal=value.value.internal
 return internal.kind==='byte_buffer'
}
function isNativeError(value:JsValue):boolean {return kind(value)==='error'}
// internal/util isError: isNativeError(e) || FunctionPrototypeSymbolHasInstance(Error, e).
function isError(value:JsValue):boolean {return isNativeError(value)||ordinaryInstanceOf(value,jsErrorClass())}
// internal/url isURL.
function isURL(value:JsValue):boolean {
 return jsTruthy(jsGet(value,'href'))&&jsTruthy(jsGet(value,'protocol'))&&jsGet(value,'auth').kind==='undefined'&&jsGet(value,'path').kind==='undefined'
}
function toStringTag(value:JsValue):JsValue {return jsGetKey(value,jsWellKnownSymbol('toStringTag'))}
function objectTag(value:JsValue):string {return jsToString(jsPrimordialObjectToString(value))}
function hasUnequalTag(val1:JsValue,val2:JsValue):boolean {return !jsStrictEqual(toStringTag(val1),toStringTag(val2))}
function slowHasUnequalTag(val1Tag:string,val1:JsValue,val2:JsValue):boolean {
 if(toStringTag(val1).kind!=='undefined'&&toStringTag(val2).kind!=='undefined')return !jsStrictEqual(toStringTag(val1),toStringTag(val2))
 return val1Tag!==objectTag(val2)
}
function objectKeys(value:JsValue):JsValue[] {const names=ownKeys(value),keys:JsValue[]=[];for(let i=0;i<names.length;i++)keys.push(jsString(names[i]));return keys}
function ownSymbols(value:JsValue):JsValue[] {const all=jsPrimordialOwnPropertyKeys(value),keys:JsValue[]=[];for(let i=0;i<all.length;i++)if(all[i].kind==='symbol')keys.push(all[i]);return keys}
// internalBinding('util').getOwnNonIndexProperties(value, ONLY_ENUMERABLE).
function ownNonIndexEnumerable(value:JsValue):JsValue[] {
 const all=jsPrimordialOwnPropertyKeys(value),keys:JsValue[]=[]
 for(let i=0;i<all.length;i++){const key=all[i];if(key.kind==='string'&&arrayIndex(key.value)>=0)continue;if(jsPrimordialPropertyIsEnumerable(value,key))keys.push(key)}
 return keys
}
function indexKey(i:number):JsValue {return jsString(jsToString(jsNumber(i)))}
function unsupported(what:string):boolean {jsFault('t2p: util.isDeepStrictEqual of '+what+' needs its original comparison');return false}

function innerDeepEqual(val1:JsValue,val2:JsValue,mode:number,memos:Memos):boolean {
 if(jsStrictEqual(val1,val2))return !(val1.kind==='number'&&val1.value===0)||jsSameValue(val1,val2)
 if(val1.kind==='number')return val1.value!==val1.value&&val2.kind==='number'&&val2.value!==val2.value
 if(jsTypeof(val2)!=='object'||jsTypeof(val1)!=='object'||val1.kind==='null'||val2.kind==='null')return false
 return objectComparisonStart(val1,val2,mode,memos)
}

function objectComparisonStart(val1:JsValue,val2:JsValue,mode:number,memos:Memos):boolean {
 if(mode===kStrict){
  let byConstructor=isWellKnownConstructor(jsGet(val1,'constructor'))
  if(!byConstructor)byConstructor=jsGet(val1,'constructor').kind!=='undefined'&&!jsHasOwnPropertyKey(val1,jsString('constructor'))
  if(byConstructor){if(!jsStrictEqual(jsGet(val1,'constructor'),jsGet(val2,'constructor')))return false}
  else if(!jsStrictEqual(jsPrimordialGetPrototypeOf(val1),jsPrimordialGetPrototypeOf(val2)))return false
 }
 if(jsIsArray(val1)){
  if(!jsIsArray(val2)||!jsStrictEqual(jsGet(val1,'length'),jsGet(val2,'length'))||hasUnequalTag(val1,val2))return false
  const keys2=ownNonIndexEnumerable(val2)
  if(keys2.length!==ownNonIndexEnumerable(val1).length)return false
  return keyCheck(val1,val2,mode,memos,kIsArray,keys2,true)
 }
 let val1Tag='',tagged=false
 if(toStringTag(val1).kind==='undefined'){
  val1Tag=objectTag(val1);tagged=true
  if(val1Tag==='[object Object]'){
   if(slowHasUnequalTag(val1Tag,val1,val2))return false
   return keyCheck(val1,val2,mode,memos,kNoIterator,[],false)
  }
 }
 const kind1=kind(val1),kind2=kind(val2)
 if(kind1==='set'||kind1==='map')return unsupported('a Set or Map')
 if(jsNodeIsByteView(val1))return unsupported('an ArrayBuffer view')
 if(kind1==='date')return unsupported('a Date')
 if(kind1==='regexp')return unsupported('a RegExp')
 if(isAnyArrayBuffer(val1))return unsupported('an ArrayBuffer')
 if(slowHasUnequalTag(tagged?val1Tag:objectTag(val1),val1,val2)||jsIsArray(val2)||jsNodeIsByteView(val2)||kind2==='set'||kind2==='map'||
    kind2==='date'||kind2==='regexp'||isAnyArrayBuffer(val2))return false
 if(isError(val1)){
  // The stack is not compared: it may differ for otherwise identical errors.
  if(!isError(val2)||!isEnumerableOrIdentical(val1,val2,'message',mode,memos)||!isEnumerableOrIdentical(val1,val2,'name',mode,memos)||
     !isEnumerableOrIdentical(val1,val2,'cause',mode,memos)||!isEnumerableOrIdentical(val1,val2,'errors',mode,memos))return false
  if(jsHasOwnPropertyKey(val2,jsString('cause'))!==jsHasOwnPropertyKey(val1,jsString('cause')))return false
 }else if(kind1==='boxed')return unsupported('a boxed primitive')
 else if(isURL(val1)){
  if(!isURL(val2)||!jsStrictEqual(jsGet(val1,'href'),jsGet(val2,'href')))return false
 }else if(kind2==='boxed'||isNativeError(val2)||jsInstanceOf(val2,jsErrorClass())||kind1==='weakmap'||kind1==='weakset'||kind1==='promise')return false
 // This runtime provides no KeyObject or CryptoKey values.
 return keyCheck(val1,val2,mode,memos,kNoIterator,[],false)
}

function isEnumerableOrIdentical(val1:JsValue,val2:JsValue,prop:string,mode:number,memos:Memos):boolean {
 return jsPrimordialPropertyIsEnumerable(val2,jsString(prop))||innerDeepEqual(jsGet(val1,prop),jsGet(val2,prop),mode,memos)
}

// arrayKeys of null is hasArrayKeys false; keys1 of null is hasKeys1 false.
function keyCheck(val1:JsValue,val2:JsValue,mode:number,memos:Memos,iterationType:number,arrayKeys:JsValue[],hasArrayKeys:boolean):boolean {
 const keys2=hasArrayKeys?arrayKeys:objectKeys(val2)
 let keys1:JsValue[]=[]
 let hasKeys1=false
 if(!hasArrayKeys){
  const own1=objectKeys(val1)
  if(keys2.length!==own1.length)return false
  const symbols1=ownSymbols(val1)
  for(let i=0;i<symbols1.length;i++)if(jsPrimordialPropertyIsEnumerable(val1,symbols1[i]))own1.push(symbols1[i])
  keys1=own1;hasKeys1=true
  const symbols2=ownSymbols(val2)
  for(let i=0;i<symbols2.length;i++)if(jsPrimordialPropertyIsEnumerable(val2,symbols2[i]))keys2.push(symbols2[i])
  if(own1.length!==keys2.length)return false
 }
 if(keys2.length===0&&(iterationType===kNoIterator||(iterationType===kIsArray&&jsStrictEqual(jsGet(val2,'length'),jsNumber(0)))||
    jsStrictEqual(jsGet(val2,'size'),jsNumber(0))))return true
 return handleCycles(val1,val2,mode,keys1,hasKeys1,keys2,memos,iterationType)
}

function handleCycles(val1:JsValue,val2:JsValue,mode:number,keys1:JsValue[],hasKeys1:boolean,keys2:JsValue[],memos:Memos,iterationType:number):boolean {
 if(!memos.active){
  const fresh:Memos={active:true,set:[],hasSet:false,a:val1,b:val2,c:jsUndefined(),d:jsUndefined(),deep:false}
  return objEquiv(val1,val2,mode,keys1,hasKeys1,keys2,fresh,iterationType)
 }
 if(!memos.hasSet){
  if(!memos.deep){
   if(jsStrictEqual(memos.a,val1))return jsStrictEqual(memos.b,val2)
   if(jsStrictEqual(memos.b,val2))return false
   memos.c=val1;memos.d=val2;memos.deep=true
   const result=objEquiv(val1,val2,mode,keys1,hasKeys1,keys2,memos,iterationType)
   memos.deep=false
   if(memos.hasSet){setDelete(memos.set,memos.c);setDelete(memos.set,memos.d)}
   return result
  }
  memos.hasSet=true
  setAdd(memos.set,memos.a);setAdd(memos.set,memos.b);setAdd(memos.set,memos.c);setAdd(memos.set,memos.d)
 }
 const originalSize=memos.set.length
 setAdd(memos.set,val1);setAdd(memos.set,val2)
 if(originalSize!==memos.set.length-2)return originalSize===memos.set.length
 const areEq=objEquiv(val1,val2,mode,keys1,hasKeys1,keys2,memos,iterationType)
 setDelete(memos.set,val1);setDelete(memos.set,val2)
 return areEq
}

function objEquiv(a:JsValue,b:JsValue,mode:number,keys1:JsValue[],hasKeys1:boolean,keys2:JsValue[],memos:Memos,iterationType:number):boolean {
 if(keys2.length>0){
  let i=0
  if(hasKeys1){
   for(;i<keys2.length;i++){
    const key=keys2[i]
    if(!jsStrictEqual(keys1[i],key))break
    if(!innerDeepEqual(jsGetKey(a,key),jsGetKey(b,key),mode,memos))return false
   }
  }
  for(;i<keys2.length;i++){
   const key=keys2[i],descriptor=jsPrimordialGetOwnPropertyDescriptor(a,key)
   if(descriptor.kind==='undefined'||!jsStrictEqual(jsGet(descriptor,'enumerable'),jsBoolean(true)))return false
   const value=jsGet(descriptor,'writable').kind!=='undefined'?jsGet(descriptor,'value'):jsGetKey(a,key)
   if(!innerDeepEqual(value,jsGetKey(b,key),mode,memos))return false
  }
 }
 if(iterationType===kIsArray){
  for(let i=0;jsRelational(jsNumber(i),jsGet(a,'length'),'Lt');i++){
   const key=indexKey(i)
   if(jsGetKey(b,key).kind==='undefined'){
    if(!jsHasOwnPropertyKey(b,key))return sparseArrayEquiv(a,b,mode,memos,i)
    if(jsGetKey(a,key).kind!=='undefined'||!jsHasOwnPropertyKey(a,key))return false
   }else if(jsGetKey(a,key).kind==='undefined'||!innerDeepEqual(jsGetKey(a,key),jsGetKey(b,key),mode,memos))return false
  }
 }
 return true
}

function sparseArrayEquiv(a:JsValue,b:JsValue,mode:number,memos:Memos,start:number):boolean {
 const keysA=objectKeys(a),keysB=objectKeys(b)
 if(keysA.length!==keysB.length)return false
 for(let i=start;i<keysB.length;i++){
  const key=keysB[i]
  if((jsGetKey(a,key).kind==='undefined'&&!jsHasOwnPropertyKey(a,key))||!innerDeepEqual(jsGetKey(a,key),jsGetKey(b,key),mode,memos))return false
 }
 return true
}

// comparisons.js first compares without cycle bookkeeping and repeats with it
// once that throws (a cyclic input overflows the stack), using bookkeeping for
// every later call. Comparing with bookkeeping from the start gives the same
// result; only a getter or proxy trap reached before such a throw runs one
// time fewer here.
function isDeepStrictEqual(args:JsValue[]):JsValue {
 return jsBoolean(innerDeepEqual(jsArg(args,0),jsArg(args,1),jsTruthy(jsArg(args,2))?kStrictWithoutPrototypes:kStrict,inactiveMemos()))
}

// util.js: validateNumber(err, 'err') and a negative safe integer.
function systemError(args:JsValue[]):number {
 const err=jsArg(args,0)
 if(err.kind!=='number'){jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "err" argument must be of type number. Received '+jsNodeReceived(err)));return 0}
 const value=err.value
 if(value>=0||value%1!==0||value<-9007199254740991)
  jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE','The value of "err" is out of range. It must be a negative integer. Received '+jsNodeRangeReceived(value)))
 return value
}
function uvError(errno:number):number {const rows=nodeUvErrors();for(let i=0;i<rows.length;i++)if(rows[i].errno===errno)return i;return -1}
// internal/util getSystemErrorName: the uv error map's name.
function getSystemErrorName(args:JsValue[]):JsValue {
 const errno=systemError(args),at=uvError(errno)
 return jsString(at>=0?nodeUvErrors()[at].name:'Unknown system error '+jsToString(jsNumber(errno)))
}
// internal/util getSystemErrorMessage: uv_strerror of the binding's int
// argument; a number below INT32_MIN converts to INT32_MIN on this platform.
function getSystemErrorMessage(args:JsValue[]):JsValue {
 const value=systemError(args),errno=value<-2147483648?-2147483648:value,at=uvError(errno)
 return jsString(at>=0?nodeUvErrors()[at].message:'Unknown system error '+jsToString(jsNumber(errno)))
}

let isPromiseValue:JsValue=jsUndefined()
/** util.types.isPromise is V8's IsPromise over the value's own brand: subclass
 * instances answer true, and a thenable, an object that only inherits
 * Promise.prototype, or a Proxy of a Promise answers false. require and import
 * share this one function. */
export function jsNodeUtilIsPromise():JsValue {
 if(isPromiseValue.kind==='undefined')isPromiseValue=jsSourceCallable('',0,'function () { [native code] }',false,true,
  (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsBoolean(kind(jsArg(args,0))==='promise'))
 return isPromiseValue
}
export function jsElectronNodeUtilTypesBinding(name:string):JsValue {
 if(name==='isPromise')return jsNodeUtilIsPromise()
 return jsFault('t2p: node:util/types.'+name+' is not translated yet')
}

let deepStrictValue:JsValue=jsUndefined(),errorNameValue:JsValue=jsUndefined(),errorMessageValue:JsValue=jsUndefined()
let promisifyValue:JsValue=jsUndefined()
function validateFunction(value:JsValue,name:string):void {
 if(jsTypeof(value)!=='function')jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "${name}" argument must be of type function. Received `+jsNodeReceived(value)))
}
/** promisify(original). The multiple-value names of fs.read and others are private to
 * Node and belong to functions this runtime does not provide. */
function promisify(original:JsValue):JsValue {
 const custom=jsRegisteredSymbol('nodejs.util.promisify.custom')
 validateFunction(original,'original')
 if(jsTruthy(jsGetKey(original,custom))){
  const fn=jsGetKey(original,custom)
  validateFunction(fn,'util.promisify.custom')
  if(fn.kind==='object')defineDataKey(fn.value,custom,fn,false,false,true)
  return fn
 }
 const fn=jsSourceCallable('fn',0,nodeUtilPromisifiedText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
  const result=jsPromiseCapability()
  try{
   const all:JsValue[]=[]
   for(let i=0;i<args.length;i++)all.push(args[i])
   all.push(jsFunctionWithArity('',1,(receiver:JsValue,values:JsValue[]):JsValue=>{
    const error=jsArg(values,0)
    if(jsTruthy(error))return jsCall(result.reject,jsUndefined(),[error])
    jsCall(result.resolve,jsUndefined(),[jsArg(values,1)])
    return jsUndefined()
   }))
   if(kind(jsCall(original,self,all))==='promise')return jsFault('t2p: promisify of a function returning a Promise needs process.emitWarning')
  }catch(error){jsCall(result.reject,jsUndefined(),[error as JsValue])}
  return result.promise
 })
 if(fn.kind!=='object')return jsFault('t2p: promisified function storage unavailable')
 const parent=jsPrimordialGetPrototypeOf(original)
 if(parent.kind!=='object')return jsFault('t2p: promisify of a function without a prototype is not translated yet')
 fn.value.proto=parent
 defineDataKey(fn.value,custom,fn,false,false,true)
 const keys=jsPrimordialOwnPropertyKeys(original)
 for(let i=0;i<keys.length;i++)objectDefineProperty(jsUndefined(),[fn,keys[i],jsPrimordialGetOwnPropertyDescriptor(original,keys[i])])
 return fn
}
function promisifyBinding():JsValue {
 if(promisifyValue.kind==='undefined'){
  promisifyValue=jsSourceCallable('promisify',1,nodeUtilPromisifyText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>promisify(jsArg(args,0)))
  if(promisifyValue.kind==='object')defineData(promisifyValue.value,'custom',jsRegisteredSymbol('nodejs.util.promisify.custom'),true,true,true)
 }
 return promisifyValue
}
export function jsElectronNodeUtilBinding(name:string):JsValue {
 if(name==='promisify')return promisifyBinding()
 if(name==='isDeepStrictEqual'){
  if(deepStrictValue.kind==='undefined')deepStrictValue=jsSourceCallable('isDeepStrictEqual',3,nodeUtilIsDeepStrictEqualText,false,true,
   (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>isDeepStrictEqual(args))
  return deepStrictValue
 }
 if(name==='getSystemErrorName'){
  if(errorNameValue.kind==='undefined')errorNameValue=jsSourceCallable('getSystemErrorName',1,nodeUtilGetSystemErrorNameText,true,true,
   (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>getSystemErrorName(args))
  return errorNameValue
 }
 if(name==='getSystemErrorMessage'){
  if(errorMessageValue.kind==='undefined')errorMessageValue=jsSourceCallable('getSystemErrorMessage',1,nodeUtilGetSystemErrorMessageText,true,true,
   (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>getSystemErrorMessage(args))
  return errorMessageValue
 }
 return jsFault('t2p: node:util.'+name+' is not translated yet')
}
