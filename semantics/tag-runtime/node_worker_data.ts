'use t2 static'
// A worker environment belongs to the current execution realm. Values retain
// identity within that realm. Starting another worker requires a fresh cloned
// environment; this binding performs no thread creation or implicit copying.
import {type JsValue,jsUndefined,jsArg,jsCall,jsGet,jsConstruct,jsMapClass,jsSourceCallable} from './core.ts'
const table=jsConstruct(jsMapClass(),[])
const get=jsGet(table,'get'),set=jsGet(table,'set'),remove=jsGet(table,'delete')
let getter=jsUndefined(),setter=jsUndefined()
export function jsNodeGetEnvironmentData(text:string):JsValue{
 if(getter.kind==='undefined')getter=jsSourceCallable('getEnvironmentData',1,text,true,true,
  (c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsCall(get,table,[jsArg(args,0)]))
 return getter
}
export function jsNodeSetEnvironmentData(text:string):JsValue{
 if(setter.kind==='undefined')setter=jsSourceCallable('setEnvironmentData',2,text,true,true,
  (c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
   const key=jsArg(args,0),value=jsArg(args,1)
   if(value.kind==='undefined')jsCall(remove,table,[key]);else jsCall(set,table,[key,value])
   return jsUndefined()
  })
 return setter
}
