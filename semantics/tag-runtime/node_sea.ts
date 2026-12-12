'use t2 static'
import {type JsValue,jsBoolean,jsUndefined,jsSourceCallable} from './core.ts'

// This profile represents the ordinary Electron executable running as Node.
let binding=jsUndefined()
export function jsNodeIsSea(source:string):JsValue {
 if(binding.kind==='undefined'){
  binding=jsSourceCallable('isSea',0,source,false,true,
   (callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsBoolean(false))
 }
 return binding
}
