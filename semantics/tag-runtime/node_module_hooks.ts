'use t2 static'
// Node's synchronous customization records live in the source realm. The
// public object is frozen after the original resolve/load registration.
import {JsValue,jsNull,jsObjectValue,newObject,jsTypeof,jsCall,objectAssign,jsUndefined,jsArg,jsGet,jsGetKey,jsSet,jsSetKey,jsString,jsStrictEqual,
 jsToString,jsSymbolDescribed,jsSourceCallable,jsConstruct,jsTruthy,jsIsCallable,jsThrow,jsThrowTypeError,
 jsTypeErrorClass,jsFault,jsFreezeIntrinsic,defineData} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {moduleHooksClassText,deregisterText,nextResolveText} from './node_module_hooks_metadata.ts'

const hookId=jsSymbolDescribed('kModuleHooksIdKey')
let nextId=0
let binding:JsValue=jsUndefined()
let constructor:JsValue=jsUndefined()
const resolveHooks:JsValue[]=[]
const loadHooks:JsValue[]=[]

function removeRecord(hooks:JsValue[],id:JsValue):void {
 for(let i=0;i<hooks.length;i++){
  if(jsStrictEqual(jsGetKey(hooks[i],hookId),id)){
   for(let j=i+1;j<hooks.length;j++)hooks[j-1]=hooks[j]
   hooks.pop()
   return
  }
 }
}
function deregister(callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue {
 const id=jsGetKey(self,hookId)
 removeRecord(resolveHooks,id)
 removeRecord(loadHooks,id)
 return jsUndefined()
}
function initialize(callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue {
 if(target.kind==='undefined')return jsThrowTypeError("Class constructor ModuleHooks cannot be invoked without 'new'")
 const resolve=jsArg(args,0),load=jsArg(args,1)
 const id=jsSymbolDescribed('module-hook-'+nextId)
 nextId++
 jsSetKey(self,hookId,id)
 jsSet(self,'resolve',resolve)
 jsSet(self,'load',load)
 if(jsTruthy(resolve))resolveHooks.push(self)
 if(jsTruthy(load))loadHooks.push(self)
 jsFreezeIntrinsic(self)
 return self
}
function hooksClass():JsValue {
 if(constructor.kind==='undefined'){
  constructor=jsSourceCallable('ModuleHooks',2,moduleHooksClassText,true,true,initialize)
  const proto=jsGet(constructor,'prototype')
  if(constructor.kind==='object')defineData(constructor.value,'prototype',proto,false,false,false)
  if(proto.kind==='object')defineData(proto.value,'deregister',jsSourceCallable('deregister',0,deregisterText,false,true,deregister),false,true,true)
 }
 return constructor
}
function register(callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue {
 const hooks=jsArg(args,0)
 if(hooks.kind==='undefined'||hooks.kind==='null')return jsThrowTypeError("Cannot destructure property 'resolve' of 'hooks' as it is "+jsToString(hooks)+".")
 const resolve=jsGet(hooks,'resolve'),load=jsGet(hooks,'load')
 if(jsTruthy(resolve)&&!jsIsCallable(resolve))return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "hooks.resolve" property must be of type function. Received '+jsNodeReceived(resolve)))
 if(jsTruthy(load)&&!jsIsCallable(load))return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "hooks.load" property must be of type function. Received '+jsNodeReceived(load)))
 return jsConstruct(hooksClass(),[resolve,load])
}
export function jsNodeRegisterHooks(source:string):JsValue {
 if(binding.kind==='undefined')binding=jsSourceCallable('registerHooks',1,source,true,true,register)
 return binding
}
// The existing default-loader paths must never silently skip active user hooks.
export function requireDefaultNodeHooks():void {
 if(resolveHooks.length!==0||loadHooks.length!==0)jsFault('t2p: loading a translated module with active Node customization hooks requires linked resolve/load dispatch')
}


interface ResolveChain {last:number; context:JsValue}
export function hasNodeResolveHooks():boolean {return resolveHooks.length!==0}

function returnProperty(expected:string,key:string,value:JsValue):JsValue {
 return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_RETURN_PROPERTY_VALUE',
  'Expected '+expected+' to be returned for the "'+key+'" from the "resolve" hook but got '+jsNodeReceived(value)+'.'))
}
function validateResult(result:JsValue):JsValue {
 const url=jsGet(result,'url'),format=jsGet(result,'format'),attrs=jsGet(result,'importAttributes')
 if(url.kind!=='string')return returnProperty('a URL string','url',url)
 if(jsTruthy(format)&&format.kind!=='string')return returnProperty('a string','format',format)
 if(jsTruthy(attrs)&&jsTypeof(attrs)!=='object')return returnProperty('an object','importAttributes',attrs)
 const out=jsObjectValue(newObject(jsNull(),{kind:'ordinary'}))
 jsSet(out,'url',url);jsSet(out,'format',format);jsSet(out,'importAttributes',attrs)
 return out
}
function wrapResolve(chain:ResolveChain,index:number,hook:JsValue,next:JsValue):JsValue {
 return jsSourceCallable('nextStep',2,nextResolveText,true,true,
  (callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
   chain.last=index
   const spec=jsArg(args,0),ctx=jsArg(args,1)
   if(jsTruthy(ctx)&&!jsStrictEqual(ctx,chain.context))objectAssign(jsUndefined(),[chain.context,ctx])
   const result=jsCall(hook,jsUndefined(),[spec,chain.context,next])
   if(chain.last>0&&chain.last===index&&!jsTruthy(jsGet(result,'shortCircuit')))
    return returnProperty('true','shortCircuit',jsGet(result,'shortCircuit'))
   return validateResult(result)
  })
}
// Capture the installed functions in registration order before the first
// callback. nextResolve and the merged context belong to this invocation.
export function nodeResolveWithHooks(specifier:JsValue,context:JsValue,defaultStep:JsValue):JsValue {
 if(resolveHooks.length===0)return jsCall(defaultStep,jsUndefined(),[specifier,context])
 const chain:ResolveChain={last:resolveHooks.length,context}
 let step=wrapResolve(chain,0,defaultStep,jsUndefined())
 for(let i=0;i<resolveHooks.length;i++)step=wrapResolve(chain,i+1,jsGet(resolveHooks[i],'resolve'),step)
 return jsCall(step,jsUndefined(),[specifier,context])
}
