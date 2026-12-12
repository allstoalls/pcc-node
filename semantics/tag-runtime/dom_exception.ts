'use t2 static'
// Node's DOMException retains Error storage, its own private message/name and
// a separately captured constructor/prototype profile.
import {type JsValue,type JsObject,jsUndefined,jsString,jsNumber,jsGet,jsArg,
  jsConstruct,jsErrorClass,jsTypeErrorClass,jsThrow,jsThrowTypeError,jsToString,
  jsSymbolText,jsObjectValue,newObject,errorPrototype,defineData,defineAccessor,
  jsSetPropertyMode,jsIn,jsIsCallable,jsSourceCallable,jsFault} from './core.ts'
import {jsEventInstallInventory,jsEventNativeMethod} from './event_values.ts'
import {eventNativeFunctionText,eventNativeFunctionLength,eventNativeDomCode} from './event_metadata.ts'

interface DomState {name:string;message:string}
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V
const states=weakMapNewIntrinsic<JsObject,DomState>()
const empty:DomState={name:'',message:''}
const prototype=newObject(jsObjectValue(errorPrototype),{kind:'ordinary'})
let constructor:JsValue=jsUndefined()

function invalidThis():DomState {
  const error=jsConstruct(jsTypeErrorClass(),[])
  if(error.kind!=='object'){jsFault('t2p: missing DOMException error storage');return empty}
  defineData(error.value,'message',jsString('Value of "this" must be of DOMException'),false,true,true)
  defineData(error.value,'toString',jsEventNativeMethod('DOMException.invalidThis.toString',(self:JsValue,args:JsValue[]):JsValue=>jsString(jsToString(jsGet(self,'name'))+' [ERR_INVALID_THIS]: '+jsToString(jsGet(self,'message')))),false,true,true)
  jsSetPropertyMode(error,jsString('code'),jsString('ERR_INVALID_THIS'),true)
  jsThrow(error);return empty
}
function state(value:JsValue):DomState {
  if(value.kind==='object'&&weakMapHasIntrinsic(states,value.value))return weakMapGetIntrinsic(states,value.value,empty)
  return invalidThis()
}
function construct(newTarget:JsValue,args:JsValue[]):JsValue {
  const self=jsConstruct(jsErrorClass(),[])
  const proto=jsGet(newTarget,'prototype')
  if(proto.kind!=='object'&&proto.kind!=='null')return jsThrowTypeError('Object prototype may only be an Object or null: '+(proto.kind==='symbol'?jsSymbolText(proto.value):jsToString(proto)))
  if(self.kind!=='object')return jsFault('t2p: missing DOMException Error storage')
  self.value.proto=proto
  const rawMessage=jsArg(args,0);const message=rawMessage.kind==='undefined'?jsString(''):rawMessage
  const rawOptions=jsArg(args,1);const options=rawOptions.kind==='undefined'?jsString('Error'):rawOptions
  if(options.kind==='object' && !jsIsCallable(options)) {
    // The native object-options path reads name before converting message.
    const name=jsGet(options,'name')
    const text=jsToString(message);const label=jsToString(name)
    const entry:DomState={name:label,message:text}
    weakMapSetIntrinsic(states,self.value,entry)
    if(jsIn(options,jsString('cause')))defineData(self.value,'cause',jsGet(options,'cause'),false,true,true)
  } else {
    const text=jsToString(message);const label=jsToString(options)
    const entry:DomState={name:label,message:text}
    weakMapSetIntrinsic(states,self.value,entry)
  }
  return self
}
export function jsDomExceptionClass():JsValue {
  if(constructor.kind==='undefined') {
    constructor=jsSourceCallable('DOMException',eventNativeFunctionLength('DOMException'),eventNativeFunctionText('DOMException'),true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
      if(newTarget.kind==='undefined')return jsThrowTypeError("Class constructor DOMException cannot be invoked without 'new'")
      return construct(newTarget,args)
    })
    if(constructor.kind!=='object')return jsFault('t2p: missing DOMException constructor')
    defineData(constructor.value,'prototype',jsObjectValue(prototype),false,false,false)
    defineData(prototype,'constructor',constructor,false,true,true)
    defineAccessor(prototype,'name',jsEventNativeMethod('DOMException.prototype.name:get',(self:JsValue,args:JsValue[]):JsValue=>jsString(state(self).name)),jsUndefined(),true)
    defineAccessor(prototype,'message',jsEventNativeMethod('DOMException.prototype.message:get',(self:JsValue,args:JsValue[]):JsValue=>jsString(state(self).message)),jsUndefined(),true)
    defineAccessor(prototype,'code',jsEventNativeMethod('DOMException.prototype.code:get',(self:JsValue,args:JsValue[]):JsValue=>jsNumber(eventNativeDomCode(state(self).name))),jsUndefined(),true)
    jsEventInstallInventory(constructor.value,'DOMException');jsEventInstallInventory(prototype,'DOMException.prototype')
  }
  return constructor
}
export function jsDataCloneError(message:string):JsValue { return jsConstruct(jsDomExceptionClass(),[jsString(message),jsString('DataCloneError')]) }
