'use t2 static'
// Node24 event storage and ordering. Node22's branded process profile is separate.
import { jsReplaceProperties,jsCallMethod,jsIsArray,jsFunctionWithArity,jsSourceAsyncFunction,type JsValue,type Property,jsUndefined,jsNull,jsString,jsNumber,jsBoolean,jsObjectNew,jsObjectValue,objectPrototype,newObject,jsGet,jsGetKey,jsGetIndex,jsSet,jsSetKey,jsDefine,defineData,defineDataKey,jsDeleteKeyMode,jsArg,jsTypeof,jsTruthy,jsStrictEqual,jsSameValue,jsToNumber,jsRelational,jsCall,jsCallSource,jsSourceCallable,jsArrayNew,jsArrayGlobal,jsObjectGlobal,jsReflectGlobal,jsSymbolGlobal,jsThrow,jsTypeErrorClass,jsRangeErrorClass,jsFault,jsForOfStart,jsForOfNext,jsForOfAt,jsForOfClose} from './core.ts'
import {jsNodeError,jsNodeReceived,jsNodeRangeReceived} from './node_errors.ts'
import {type JsEmitterMethod,type JsEmitterProperty,jsEmitterMethods,jsEmitterProperties} from './node24_event_metadata.ts'
import {jsPromiseCapability} from './promise.ts'
import {nodeEventsOnceText} from './node24_export_metadata.ts'

export interface JsNode24Emitter {value:JsValue;prototype:JsValue;shape:JsValue;capture:JsValue;emitting:JsValue;errorMonitor:JsValue;rejection:JsValue;max:JsValue;slice:JsValue;ownKeys:JsValue;getPrototype:JsValue}
export function jsEmitterInvoke(value:JsValue,key:string,args:()=>JsValue[],label:string):JsValue {const callee=jsGet(value,key);return jsCallSource(callee,value,args(),label,true)}
function nil(value:JsValue):boolean{return value.kind==='undefined'||value.kind==='null'}
function object():JsValue{return jsObjectValue(newObject(jsNull(),{kind:'ordinary'}))}
function symbol(name:string):JsValue{return jsCall(jsSymbolGlobal(),jsUndefined(),[jsString(name)])}
function property(names:string[],values:JsValue[]):JsValue {const result=jsObjectNew();for(let i=0;i<names.length;i++)jsDefine(result,names[i],values[i]);return result}
export function jsEmitterCallable(key:string,call:(self:JsValue,args:JsValue[])=>JsValue):JsValue {
 return jsEmitterCallableWithMetadata(jsEmitterMethods(),key,call)
}
export function jsEmitterCallableWithMetadata(methods:JsEmitterMethod[],key:string,call:(self:JsValue,args:JsValue[])=>JsValue):JsValue {
 for(let i=0;i<methods.length;i++){const m=methods[i];if(m.key===key)return jsSourceCallable(m.name,m.length,m.text,m.constructible,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>call(self,args))}
 return jsFault('t2p: Node24 emitter callable metadata is absent: '+key)
}
function invalid(name:string,type:string,value:JsValue):JsValue {return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "'+name+'" argument must be of type '+type+'. Received '+jsNodeReceived(value)))}
function listener(value:JsValue):void {if(jsTypeof(value)!=='function')invalid('listener','function',value)}
function limit(name:string,value:JsValue):void {
 if(value.kind!=='number'){invalid(name,'number',value);return}
 if(value.value<0||value.value!==value.value)jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE','The value of "'+name+'" is out of range. It must be >= 0. Received '+jsNodeRangeReceived(value.value)))
}
function each(value:JsValue,call:(item:JsValue)=>void):void {
 const it=jsForOfStart(value)
 try{let at=jsForOfNext(it,0);while(at>=0){call(jsForOfAt(it,at));at=jsForOfNext(it,at+1)}}catch(error){try{jsForOfClose(it)}catch(ignored){}jsThrow(error as JsValue)}
}
function init(owner:JsNode24Emitter,self:JsValue,options:JsValue):JsValue {
 if(jsGet(self,'_events').kind==='undefined'||jsStrictEqual(jsGet(self,'_events'),jsGet(jsCall(owner.getPrototype,jsUndefined(),[self]),'_events'))){jsSet(self,'_events',object());jsSet(self,'_eventsCount',jsNumber(0));jsSetKey(self,owner.shape,jsBoolean(false))}
 else jsSetKey(self,owner.shape,jsBoolean(true))
 if(!jsTruthy(jsGet(self,'_maxListeners')))jsSet(self,'_maxListeners',jsUndefined())
 if(!nil(options)&&jsTruthy(jsGet(options,'captureRejections'))){const selected=jsGet(options,'captureRejections');if(selected.kind!=='boolean')return invalid('options.captureRejections','boolean',selected);jsSetKey(self,owner.capture,jsBoolean(jsTruthy(jsGet(options,'captureRejections'))))}
 else jsSetKey(self,owner.capture,jsGetKey(owner.prototype,owner.capture))
 return jsUndefined()
}
function cloneArray(owner:JsNode24Emitter,array:JsValue):JsValue {
 const length=jsGet(array,'length')
 if(length.kind==='number'&&(length.value===2||length.value===3||length.value===4||length.value===5||length.value===6)){const values:JsValue[]=[];for(let i=0;i<length.value;i++)values.push(jsGetIndex(array,i));return jsArrayNew(values)}
 return jsCall(owner.slice,array,[])
}
function mutable(owner:JsNode24Emitter,events:JsValue,type:JsValue,array:JsValue):JsValue {
 if(jsRelational(jsGetKey(array,owner.emitting),jsNumber(0),'Gt')){const copy=cloneArray(owner,array);jsSetKey(copy,owner.emitting,jsNumber(0));if(jsTruthy(jsGet(array,'warned')))jsSet(copy,'warned',jsBoolean(true));jsSetKey(events,type,copy);return copy}
 return array
}
function maxListeners(owner:JsNode24Emitter,self:JsValue):JsValue {return jsGet(self,'_maxListeners').kind==='undefined'?jsGet(owner.value,'defaultMaxListeners'):jsGet(self,'_maxListeners')}
function add(owner:JsNode24Emitter,self:JsValue,type:JsValue,callback:JsValue,prepend:boolean):JsValue {
 listener(callback)
 let events=jsGet(self,'_events'),existing=jsUndefined()
 if(events.kind==='undefined'){events=object();jsSet(self,'_events',events);jsSet(self,'_eventsCount',jsNumber(0))}
 else{
  if(jsGet(events,'newListener').kind!=='undefined'){
   jsEmitterInvoke(self,'emit',():JsValue[]=>{const wrapped=jsGet(callback,'listener');return [jsString('newListener'),type,nil(wrapped)?callback:wrapped]},'target.emit')
   events=jsGet(self,'_events')
  }
  existing=jsGetKey(events,type)
 }
 if(existing.kind==='undefined'){jsSetKey(events,type,callback);jsSet(self,'_eventsCount',jsNumber(jsToNumber(jsGet(self,'_eventsCount'))+1))}
 else{
  if(jsTypeof(existing)==='function'){existing=prepend?jsArrayNew([callback,existing]):jsArrayNew([existing,callback]);jsSetKey(existing,owner.emitting,jsNumber(0));jsSetKey(events,type,existing)}
  else{existing=mutable(owner,events,type,existing);jsEmitterInvoke(existing,prepend?'unshift':'push',():JsValue[]=>[callback],prepend?'existing.unshift':'existing.push')}
  const max=maxListeners(owner,self)
  if(jsRelational(max,jsNumber(0),'Gt')&&jsRelational(jsGet(existing,'length'),max,'Gt')&&!jsTruthy(jsGet(existing,'warned')))return jsFault('t2p: Node24 EventEmitter listener-limit warning delivery needs its source warning protocol')
 }
 return self
}
function onceWrap(self:JsValue,type:JsValue,callback:JsValue):JsValue {
 let fired=false,wrapper=jsUndefined()
 wrapper=jsEmitterCallable('onceWrapper',(receiver:JsValue,args:JsValue[]):JsValue=>{if(fired)return jsUndefined();fired=true;jsEmitterInvoke(self,'removeListener',():JsValue[]=>[type,wrapper],'target.removeListener');return jsCall(callback,self,args)})
 jsSet(wrapper,'listener',callback)
 return wrapper
}
function once(owner:JsNode24Emitter,self:JsValue,type:JsValue,callback:JsValue,prepend:boolean):JsValue {
 listener(callback)
 jsEmitterInvoke(self,prepend?'prependListener':'on',():JsValue[]=>[type,onceWrap(self,type,callback)],prepend?'this.prependListener':'this.on')
 return self
}
function captureResult(owner:JsNode24Emitter,self:JsValue,value:JsValue):void {
 if(!nil(value)&&jsTruthy(jsGetKey(self,owner.capture)))jsFault('t2p: Node24 EventEmitter capture-rejection scheduling needs its nextTick/error protocol')
}
function emit(owner:JsNode24Emitter,self:JsValue,args:JsValue[]):JsValue {
 const type=jsArg(args,0),values:JsValue[]=[];for(let i=1;i<args.length;i++)values.push(args[i]);const payload=jsArrayNew(values)
 let doError=jsStrictEqual(type,jsString('error'));const events=jsGet(self,'_events')
 if(events.kind!=='undefined'){
  if(doError&&jsGetKey(events,owner.errorMonitor).kind!=='undefined')jsEmitterInvoke(self,'emit',():JsValue[]=>{const result:JsValue[]=[owner.errorMonitor];each(payload,(value:JsValue):void=>{result.push(value)});return result},'this.emit')
  if(doError)doError=jsGet(events,'error').kind==='undefined'
 }else if(!doError)return jsBoolean(false)
 if(doError)return jsFault('t2p: Node24 EventEmitter unhandled error inspection/stack needs its source error protocol')
 const handler=jsGetKey(events,type);if(handler.kind==='undefined')return jsBoolean(false)
 if(jsTypeof(handler)==='function')captureResult(owner,self,jsEmitterInvoke(handler,'apply',():JsValue[]=>[self,payload],'handler.apply'))
 else{
  jsSetKey(handler,owner.emitting,jsNumber(jsToNumber(jsGetKey(handler,owner.emitting))+1))
  try{for(let i=0;jsRelational(jsNumber(i),jsGet(handler,'length'),'Lt');i++)captureResult(owner,self,jsCall(jsGetIndex(handler,i),self,values))}
  finally{jsSetKey(handler,owner.emitting,jsNumber(jsToNumber(jsGetKey(handler,owner.emitting))-1))}
 }
 return jsBoolean(true)
}
function remove(owner:JsNode24Emitter,self:JsValue,type:JsValue,callback:JsValue):JsValue {
 listener(callback);const events=jsGet(self,'_events');if(events.kind==='undefined')return self
 let list=jsGetKey(events,type);if(list.kind==='undefined')return self
 if(jsStrictEqual(list,callback)||jsStrictEqual(jsGet(list,'listener'),callback)){
  jsSet(self,'_eventsCount',jsNumber(jsToNumber(jsGet(self,'_eventsCount'))-1))
  if(jsTruthy(jsGetKey(self,owner.shape)))jsSetKey(events,type,jsUndefined())
  else if(jsStrictEqual(jsGet(self,'_eventsCount'),jsNumber(0)))jsSet(self,'_events',object())
  else jsDeleteKeyMode(events,type,true)
  if(jsGet(events,'removeListener').kind!=='undefined')jsEmitterInvoke(self,'emit',():JsValue[]=>{const original=jsGet(list,'listener');return [jsString('removeListener'),type,jsTruthy(original)?original:callback]},'this.emit')
 }else if(jsTypeof(list)!=='function'){
  list=mutable(owner,events,type,list);let position=-1
  for(let i=jsToNumber(jsGet(list,'length'))-1;i>=0;i--)if(jsStrictEqual(jsGetIndex(list,i),callback)||jsStrictEqual(jsGet(jsGetIndex(list,i),'listener'),callback)){position=i;break}
  if(position<0)return self
  if(position===0)jsEmitterInvoke(list,'shift',():JsValue[]=>[],'list.shift')
  else{for(let i=position;jsRelational(jsNumber(i+1),jsGet(list,'length'),'Lt');i++)jsSetKey(list,jsString(''+i),jsGetIndex(list,i+1));jsEmitterInvoke(list,'pop',():JsValue[]=>[],'list.pop')}
  if(jsStrictEqual(jsGet(list,'length'),jsNumber(1)))jsSetKey(events,type,jsGetIndex(list,0))
  if(jsGet(events,'removeListener').kind!=='undefined')jsEmitterInvoke(self,'emit',():JsValue[]=>[jsString('removeListener'),type,callback],'this.emit')
 }
 return self
}
function removeAll(owner:JsNode24Emitter,self:JsValue,args:JsValue[]):JsValue {
 const type=jsArg(args,0),events=jsGet(self,'_events');if(events.kind==='undefined')return self
 if(jsGet(events,'removeListener').kind==='undefined'){
  if(args.length===0){jsSet(self,'_events',object());jsSet(self,'_eventsCount',jsNumber(0))}
  else if(jsGetKey(events,type).kind!=='undefined'){const count=jsToNumber(jsGet(self,'_eventsCount'))-1;jsSet(self,'_eventsCount',jsNumber(count));if(count===0)jsSet(self,'_events',object());else jsDeleteKeyMode(events,type,true)}
  jsSetKey(self,owner.shape,jsBoolean(false));return self
 }
 if(args.length===0){
  each(jsCall(owner.ownKeys,jsUndefined(),[events]),(key:JsValue):void=>{if(!jsStrictEqual(key,jsString('removeListener')))jsEmitterInvoke(self,'removeAllListeners',():JsValue[]=>[key],'this.removeAllListeners')})
  jsEmitterInvoke(self,'removeAllListeners',():JsValue[]=>[jsString('removeListener')],'this.removeAllListeners');jsSet(self,'_events',object());jsSet(self,'_eventsCount',jsNumber(0));jsSetKey(self,owner.shape,jsBoolean(false));return self
 }
 const listeners=jsGetKey(events,type)
 if(jsTypeof(listeners)==='function')jsEmitterInvoke(self,'removeListener',():JsValue[]=>[type,listeners],'this.removeListener')
 else if(listeners.kind!=='undefined')for(let i=jsToNumber(jsGet(listeners,'length'))-1;i>=0;i--){const index=i;jsEmitterInvoke(self,'removeListener',():JsValue[]=>[type,jsGetIndex(listeners,index)],'this.removeListener')}
 return self
}
function listeners(owner:JsNode24Emitter,self:JsValue,type:JsValue,unwrap:boolean):JsValue {
 const events=jsGet(self,'_events');if(events.kind==='undefined')return jsArrayNew([])
 const value=jsGetKey(events,type);if(value.kind==='undefined')return jsArrayNew([])
 if(jsTypeof(value)==='function'){if(!unwrap)return jsArrayNew([value]);const original=jsGet(value,'listener');return jsArrayNew([jsTruthy(original)?original:value])}
 const copy=cloneArray(owner,value)
 if(unwrap)for(let i=0;jsRelational(jsNumber(i),jsGet(copy,'length'),'Lt');i++){const original=jsGet(jsGetIndex(copy,i),'listener');if(jsTypeof(original)==='function')jsSetKey(copy,jsString(''+i),original)}
 return copy
}
function listenerCount(self:JsValue,type:JsValue,callback:JsValue):JsValue {
 const events=jsGet(self,'_events');if(events.kind==='undefined')return jsNumber(0)
 const value=jsGetKey(events,type)
 if(jsTypeof(value)==='function'){if(nil(callback))return jsNumber(1);return jsNumber(jsStrictEqual(callback,value)||jsStrictEqual(callback,jsGet(value,'listener'))?1:0)}
 if(value.kind==='undefined')return jsNumber(0)
 if(nil(callback))return jsGet(value,'length')
 let count=0;const length=jsGet(value,'length')
 for(let i=0;jsRelational(jsNumber(i),length,'Lt');i++)if(jsStrictEqual(jsGetIndex(value,i),callback)||jsStrictEqual(jsGet(jsGetIndex(value,i),'listener'),callback))count++
 return jsNumber(count)
}
// Node 24's async function once(emitter, name, options = kEmptyObject): the
// returned promise adopts one built here, which settles with the listener
// arguments or the first 'error'. AbortSignal options and EventTarget
// emitters keep named boundaries.
function staticOnce(args:JsValue[]):JsValue {
 const outer=jsPromiseCapability()
 try {
  const emitter=jsArg(args,0),name=jsArg(args,1),options=jsArg(args,2)
  if(options.kind!=='undefined'){
   // validateObject(options, 'options'), then validateAbortSignal(signal).
   if(options.kind!=='object'||jsTypeof(options)!=='object'||jsIsArray(options))invalid('options','object',options)
   if(jsGet(options,'signal').kind!=='undefined')jsFault('t2p: events.once options.signal needs its AbortSignal listener protocol')
  }
  const inner=jsPromiseCapability()
  try {
   let errorListener:JsValue=jsUndefined()
   const resolver=jsFunctionWithArity('resolver',0,(self:JsValue,values:JsValue[]):JsValue=>{
    if(jsTypeof(jsGet(emitter,'removeListener'))==='function')jsCallMethod(emitter,'removeListener',[jsString('error'),errorListener])
    jsCall(inner.resolve,jsUndefined(),[jsArrayNew(values)])
    return jsUndefined()
   })
   errorListener=jsFunctionWithArity('errorListener',1,(self:JsValue,values:JsValue[]):JsValue=>{
    jsCallMethod(emitter,'removeListener',[name,resolver])
    jsCall(inner.reject,jsUndefined(),[jsArg(values,0)])
    return jsUndefined()
   })
   // eventTargetAgnosticAddListener(emitter, name, resolver, { once: true })
   if(jsTypeof(jsGet(emitter,'on'))==='function')jsCallMethod(emitter,'once',[name,resolver])
   else if(jsTypeof(jsGet(emitter,'addEventListener'))==='function')jsFault('t2p: events.once on an EventTarget needs its kResistStopPropagation listener protocol')
   else jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "emitter" argument must be an instance of EventEmitter. Received '+jsNodeReceived(emitter)))
   if(!jsStrictEqual(name,jsString('error'))&&jsTypeof(jsGet(emitter,'once'))==='function')jsCallMethod(emitter,'once',[jsString('error'),errorListener])
  }catch(error){jsCall(inner.reject,jsUndefined(),[error as JsValue])}
  jsCall(outer.resolve,jsUndefined(),[inner.promise])
 }catch(error){jsCall(outer.reject,jsUndefined(),[error as JsValue])}
 return outer.promise
}
function install(owner:JsNode24Emitter,name:string,call:(self:JsValue,args:JsValue[])=>JsValue):void {jsDefine(owner.prototype,name,jsEmitterCallable('EventEmitter.prototype.'+name,call))}
export function jsNode24Emitter():JsNode24Emitter {
 const owner:JsNode24Emitter={value:jsUndefined(),prototype:jsUndefined(),shape:symbol('shapeMode'),capture:symbol('kCapture'),emitting:symbol('events.emitting'),errorMonitor:symbol('events.errorMonitor'),rejection:jsEmitterInvoke(jsSymbolGlobal(),'for',():JsValue[]=>[jsString('nodejs.rejection')],'Symbol.for'),max:jsNumber(10),slice:jsGet(jsGet(jsArrayGlobal(),'prototype'),'slice'),ownKeys:jsGet(jsReflectGlobal(),'ownKeys'),getPrototype:jsGet(jsObjectGlobal(),'getPrototypeOf')}
 owner.value=jsEmitterCallable('EventEmitter',(self:JsValue,args:JsValue[]):JsValue=>{const method=jsGet(owner.value,'init');jsEmitterInvoke(method,'call',():JsValue[]=>[self,jsArg(args,0)],'EventEmitter.init.call');return jsUndefined()})
 owner.prototype=jsGet(owner.value,'prototype')
 if(owner.prototype.kind==='object')defineDataKey(owner.prototype.value,owner.capture,jsBoolean(false),false,true,false)
 jsDefine(owner.prototype,'_events',jsUndefined());jsDefine(owner.prototype,'_eventsCount',jsNumber(0));jsDefine(owner.prototype,'_maxListeners',jsUndefined())
 install(owner,'setMaxListeners',(self:JsValue,args:JsValue[]):JsValue=>{const n=jsArg(args,0);limit('setMaxListeners',n);jsSet(self,'_maxListeners',n);return self})
 install(owner,'getMaxListeners',(self:JsValue,args:JsValue[]):JsValue=>maxListeners(owner,self))
 install(owner,'emit',(self:JsValue,args:JsValue[]):JsValue=>emit(owner,self,args))
 install(owner,'addListener',(self:JsValue,args:JsValue[]):JsValue=>add(owner,self,jsArg(args,0),jsArg(args,1),false));jsDefine(owner.prototype,'on',jsGet(owner.prototype,'addListener'))
 install(owner,'prependListener',(self:JsValue,args:JsValue[]):JsValue=>add(owner,self,jsArg(args,0),jsArg(args,1),true))
 install(owner,'once',(self:JsValue,args:JsValue[]):JsValue=>once(owner,self,jsArg(args,0),jsArg(args,1),false))
 install(owner,'prependOnceListener',(self:JsValue,args:JsValue[]):JsValue=>once(owner,self,jsArg(args,0),jsArg(args,1),true))
 install(owner,'removeListener',(self:JsValue,args:JsValue[]):JsValue=>remove(owner,self,jsArg(args,0),jsArg(args,1)));jsDefine(owner.prototype,'off',jsGet(owner.prototype,'removeListener'))
 install(owner,'removeAllListeners',(self:JsValue,args:JsValue[]):JsValue=>removeAll(owner,self,args))
 install(owner,'listeners',(self:JsValue,args:JsValue[]):JsValue=>listeners(owner,self,jsArg(args,0),true))
 install(owner,'rawListeners',(self:JsValue,args:JsValue[]):JsValue=>listeners(owner,self,jsArg(args,0),false))
 install(owner,'listenerCount',(self:JsValue,args:JsValue[]):JsValue=>listenerCount(self,jsArg(args,0),jsArg(args,1)))
 install(owner,'eventNames',(self:JsValue,args:JsValue[]):JsValue=>{if(jsStrictEqual(jsGet(self,'_eventsCount'),jsNumber(0)))return jsArrayNew([]);const events=jsGet(self,'_events'),values:JsValue[]=[];each(jsCall(owner.ownKeys,jsUndefined(),[events]),(key:JsValue):void=>{if(jsGetKey(events,key).kind!=='undefined')values.push(key)});return jsArrayNew(values)})
 jsDefine(owner.value,'EventEmitter',owner.value);jsDefine(owner.value,'usingDomains',jsBoolean(false));jsDefine(owner.value,'captureRejectionSymbol',owner.rejection);jsDefine(owner.value,'errorMonitor',owner.errorMonitor)
 jsDefine(owner.value,'once',jsSourceAsyncFunction('once',2,nodeEventsOnceText,(self:JsValue,args:JsValue[]):JsValue=>staticOnce(args)))
 jsDefine(owner.value,'init',jsEmitterCallable('EventEmitter.init',(self:JsValue,args:JsValue[]):JsValue=>init(owner,self,jsArg(args,0))))
 const defaultGet=jsEmitterCallable('EventEmitter.defaultMaxListeners.get',(self:JsValue,args:JsValue[]):JsValue=>owner.max),defaultSet=jsEmitterCallable('EventEmitter.defaultMaxListeners.set',(self:JsValue,args:JsValue[]):JsValue=>{const value=jsArg(args,0);limit('defaultMaxListeners',value);owner.max=value;return jsUndefined()})
 jsEmitterInvoke(jsObjectGlobal(),'defineProperty',():JsValue[]=>[owner.value,jsString('defaultMaxListeners'),property(['get','set','enumerable'],[defaultGet,defaultSet,jsBoolean(true)])],'Object.defineProperty')
 const captureGet=jsEmitterCallable('EventEmitter.captureRejections.get',(self:JsValue,args:JsValue[]):JsValue=>jsGetKey(owner.prototype,owner.capture)),captureSet=jsEmitterCallable('EventEmitter.captureRejections.set',(self:JsValue,args:JsValue[]):JsValue=>{const value=jsArg(args,0);if(value.kind!=='boolean')return invalid('EventEmitter.captureRejections','boolean',value);jsSetKey(owner.prototype,owner.capture,value);return jsUndefined()})
 jsEmitterInvoke(jsObjectGlobal(),'defineProperty',():JsValue[]=>[owner.value,jsString('captureRejections'),property(['get','set','enumerable'],[captureGet,captureSet,jsBoolean(true)])],'Object.defineProperty')
 jsEmitterCompleteProperties(owner,owner.value,'EventEmitter');jsEmitterCompleteProperties(owner,owner.prototype,'EventEmitter.prototype')
 return owner
}
export function jsEmitterCompleteProperties(owner:JsNode24Emitter,value:JsValue,label:string):void {jsEmitterCompleteMetadataProperties(owner,value,label,jsEmitterProperties)}
export function jsEmitterCompleteMetadataProperties(owner:JsNode24Emitter,value:JsValue,label:string,provider:()=>JsEmitterProperty[]):void {
 if(value.kind!=='object'){jsFault('t2p: emitter property owner is not an object');return}
 const metadata=provider(),ordered:Property[]=[]
 for(let i=0;i<metadata.length;i++){
  const row=metadata[i];if(row.owner!==label)continue
  let key:JsValue=jsString(row.key)
  if(row.symbol){if(row.key==='kCapture')key=owner.capture;else{jsFault('t2p: emitter symbol metadata requires admission');return}}
  let found=false
  for(let j=0;j<value.value.props.length;j++){const property=value.value.props[j];if(jsSameValue(property.key,key)){ordered.push(property);found=true;break}}
  if(!found)ordered.push({key,value:jsUndefined(),getter:jsUndefined(),setter:jsUndefined(),accessor:row.accessor,enumerable:row.enumerable,writable:row.writable,configurable:row.configurable,unimplemented:'Node24 '+label+'.'+row.key+' needs its original source protocol'})
 }
 jsReplaceProperties(value.value, ordered)
}
