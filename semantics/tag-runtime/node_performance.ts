'use t2 static'
// Original Node descriptors/brands over shared source property and clock APIs.
import { jsReplaceProperties,type JsValue,type JsObject,type JsCall,type Property,jsUndefined,jsNull,
  jsString,jsNumber,jsBoolean,jsGet,jsCall,jsCallMethod,jsSymbolGlobal,
  jsWellKnownSymbol,jsObjectValue,newObject,objectPrototype,jsSameValue,
  jsHasOwnPropertyKey,jsTypeof,jsThrow,jsThrowTypeError,jsTypeErrorClass,
  jsFault,jsSourceCallable,jsSourceHostFunction,defineData,defineDataKey,
  defineAccessorKey} from './core.ts'
import {jsNodeError} from './node_errors.ts'
import {jsEventTargetClass,jsEventTargetInitialize} from './event_target.ts'
import {jsEventPrivateKey} from './event_values.ts'
import {hostElapsedMilliseconds,hostOriginMilliseconds} from './host_clock.ts'
import {performanceNativeSymbols,performanceNativeBrand,performanceNativeFunction,
  performanceNativeProperties} from './performance_metadata.ts'

const symbols:JsValue[]=[]
const definitions=performanceNativeSymbols()
for(let i=0;i<definitions.length;i++){
  const d=definitions[i]
  let value:JsValue=jsUndefined()
  if(d.role!=='')value=jsEventPrivateKey(d.role)
  else if(d.kind==='well-known')value=jsWellKnownSymbol(d.text)
  else if(d.kind==='registry')value=jsCallMethod(jsSymbolGlobal(),'for',[jsString(d.text)])
  else value=jsCall(jsSymbolGlobal(),jsUndefined(),d.hasDescription?[jsString(d.text)]:[])
  symbols.push(value)
}
const brandKey=symbols[performanceNativeBrand()]
const prototype=newObject(jsObjectValue(objectPrototype),{kind:'ordinary'})
let constructor:JsValue=jsUndefined()
let performanceValue:JsValue=jsUndefined()
let installed=false

function brand(self:JsValue):void {
  // Node checks own presence, not the value or prototype identity. Copying the
  // actual public Symbol descriptor therefore has the same native effect.
  if(jsTypeof(self)!=='object'||self.kind==='null'||!jsHasOwnPropertyKey(self,brandKey))
    jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_THIS','Value of "this" must be of type Performance'))
}
function method(label:string,body:JsCall):JsValue {
  const d=performanceNativeFunction(label)
  return jsSourceCallable(d.name,d.length,d.text,d.constructible,true,
    (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>body(self,args))
}
function inventory(object:JsObject,label:string):void {
  const rows=performanceNativeProperties(label)
  const original=object.props
  const ordered:Property[]=[]
  for(let i=0;i<rows.length;i++){
    const d=rows[i]
    const key=d.symbol<0?jsString(d.key):symbols[d.symbol]
    let property:Property={key,value:d.value,getter:jsUndefined(),setter:jsUndefined(),
      accessor:d.accessor,writable:d.writable,enumerable:d.enumerable,configurable:d.configurable,
      unimplemented:d.known?'':label+'.'+(d.symbol<0?d.key:'['+definitions[d.symbol].text+']')}
    for(let j=0;j<original.length;j++)if(jsSameValue(original[j].key,key)){
      property=original[j]
      if(property.accessor!==d.accessor){jsFault('t2p: Performance native descriptor kind changed');return}
      property.writable=d.writable;property.enumerable=d.enumerable;property.configurable=d.configurable
    }
    ordered.push(property)
  }
  jsReplaceProperties(object, ordered)
}
function install():void {
  if(installed)return
  installed=true
  const parent=jsEventTargetClass()
  prototype.proto=jsGet(parent,'prototype')
  const d=performanceNativeFunction('Performance')
  constructor=jsSourceHostFunction(d.name,d.length,
    (self:JsValue,args:JsValue[]):JsValue=>jsThrowTypeError("Class constructor Performance cannot be invoked without 'new'"),
    (self:JsValue,args:JsValue[]):JsValue=>jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_ILLEGAL_CONSTRUCTOR','Illegal constructor')),d.text)
  if(constructor.kind!=='object'){jsFault('t2p: Performance constructor needs its source callable');return}
  constructor.value.proto=parent
  defineData(constructor.value,'prototype',jsObjectValue(prototype),false,false,false)
  defineData(prototype,'constructor',constructor,false,true,true)
  defineData(prototype,'now',method('Performance.prototype.now',(self:JsValue,args:JsValue[]):JsValue=>{brand(self);return jsNumber(hostElapsedMilliseconds())}),true,true,true)
  defineAccessorKey(prototype,jsString('timeOrigin'),method('Performance.prototype.timeOrigin:get',(self:JsValue,args:JsValue[]):JsValue=>{brand(self);return jsNumber(hostOriginMilliseconds())}),jsUndefined(),true)
  inventory(constructor.value,'Performance')
  inventory(prototype,'Performance.prototype')
  const object=newObject(jsObjectValue(prototype),{kind:'ordinary'})
  performanceValue=jsObjectValue(object)
  jsEventTargetInitialize(performanceValue)
  defineDataKey(object,brandKey,jsBoolean(true),true,true,true)
  inventory(object,'Performance.instance')
}
export function jsNodePerformance():JsValue {install();return performanceValue}
export function jsNodePerformanceClass():JsValue {install();return constructor}
