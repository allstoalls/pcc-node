'use t2 static'
// Node 24 abort controllers and signals in the linked EventTarget realm.
// Unobserved composites refresh from their sources. Observed composites are
// marked before the source event, then notified in registration order.
import {type JsValue,type JsObject,jsUndefined,jsBoolean,jsNumber,jsString,jsArg,jsGet,jsGetKey,jsSetKey,jsSameValue,jsTruthy,jsIsCallable,
 jsWeakRefClass,jsConstruct,jsCall,jsThrow,jsThrowTypeError,jsTypeErrorClass,jsFault,jsObjectValue,newObject,objectPrototype,
 jsSourceHostFunction,jsSourceCallable,jsWellKnownSymbol,jsSymbolDescribed,jsIterationFromMethod,jsForOfNext,jsForOfAt,
 defineData,defineAccessor,defineDataKey} from './core.ts'
import {jsEventTargetClass,jsEventTargetInitialize,jsEventTargetState} from './event_target.ts'
import {jsNodeTrustedEvent,jsEventPrivateKey} from './event_values.ts'
import {jsNodeGetHandler,jsNodeSetHandler} from './node_events.ts'
import {jsDomExceptionClass} from './dom_exception.ts'
import {jsNodeError} from './node_errors.ts'
import {type AbortMember,abortMembers} from './node_abort_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
interface Signal {value:JsValue; sources:JsValue[]; dependents:Signal[]; followed:boolean; listening:boolean; order:number}
const signals:WeakMap<JsObject,Signal[]>=weakMapNewIntrinsic()
const controllers:WeakMap<JsObject,JsValue>=weakMapNewIntrinsic()
const aborted=jsSymbolDescribed('kAborted'),reason=jsSymbolDescribed('kReason'),composite=jsSymbolDescribed('kComposite')
const weakClass=jsWeakRefClass(),deref=jsGet(jsGet(weakClass,'prototype'),'deref')
function source(ref:JsValue):Signal[]{return actual(jsCall(deref,ref,[]))}
function addSource(target:Signal,p:Signal):void{
 for(let i=0;i<target.sources.length;i++){
  const prev=source(target.sources[i])
  if(prev.length!==0&&jsSameValue(prev[0].value,p.value))return
 }
 target.sources.push(jsConstruct(weakClass,[p.value]))
}
let nextOrder=1
let controllerCtor=jsUndefined(),signalCtor=jsUndefined(),signalProto=jsUndefined()
function row(owner:string,key:string,part:string):AbortMember{
 for(let i=0;i<abortMembers.length;i++){const m=abortMembers[i];if(m.owner===owner&&m.key===key&&m.part===part)return m}
 jsFault('t2p: Node abort member lacks its native descriptor');return abortMembers[0]
}
function actual(value:JsValue):Signal[]{
 const empty:Signal[]=[]
 if(value.kind!=='object')return empty
 return weakMapGetIntrinsic(signals,value.value,empty)
}
function marked(s:Signal):boolean{return jsTruthy(jsGetKey(s.value,aborted))}
function detach(s:Signal):void{
 if(!s.listening)return
 s.listening=false
 for(let i=0;i<s.sources.length;i++){
  const entries=source(s.sources[i])
  if(entries.length===0)continue
  const p=entries[0],live:Signal[]=[]
  for(let j=0;j<p.dependents.length;j++)if(!jsSameValue(p.dependents[j].value,s.value))live.push(p.dependents[j])
  p.dependents=live
 }
}
function notify(s:Signal):void{
 const event=jsNodeTrustedEvent('abort')
 jsCall(jsGet(s.value,'dispatchEvent'),s.value,[event])
}
function mark(s:Signal,why:JsValue,order:number):void{
 jsSetKey(s.value,aborted,jsBoolean(true));jsSetKey(s.value,reason,why);s.order=order
}
function abortState(s:Signal,why:JsValue):void{
 if(marked(s))return
 const order=nextOrder;nextOrder++
 mark(s,why,order);detach(s);s.sources=[]
 const deliver:Signal[]=[]
 const deps=s.dependents;s.dependents=[]
 for(let i=0;i<deps.length;i++){
  const child=deps[i]
  if(!marked(child)){mark(child,why,order);detach(child);child.sources=[];deliver.push(child)}
 }
 notify(s)
 for(let i=0;i<deliver.length;i++)notify(deliver[i])
}
function refresh(s:Signal):void{
 if(marked(s))return
 let first=0,why=jsUndefined()
 for(let i=0;i<s.sources.length;i++){
  const entries=source(s.sources[i])
  if(entries.length===0)continue
  const p=entries[0]
  if(marked(p)&&(first===0||p.order<first)){
   first=p.order;why=jsGetKey(p.value,reason)
   if(!s.followed)break
  }
 }
 if(first!==0)abortState(s,why)
}
function observe(s:Signal):void{
 refresh(s)
 if(s.sources.length===0||s.listening||marked(s))return
 s.followed=true;s.listening=true
 for(let i=0;i<s.sources.length;i++){
  const p=source(s.sources[i]);if(p.length!==0)p[0].dependents.push(s)
 }
}
function newSignal(joined:boolean):Signal{
 const value=jsObjectValue(newObject(signalProto,{kind:'ordinary'}))
 const s:Signal={value,sources:[],dependents:[],followed:false,listening:false,order:0}
 jsEventTargetInitialize(value)
 jsSetKey(value,jsEventPrivateKey('target_max'),jsNumber(0))
 jsSetKey(value,aborted,jsBoolean(false));jsSetKey(value,reason,jsUndefined());jsSetKey(value,composite,jsBoolean(joined))
 const records:Signal[]=[s]
 if(value.kind==='object')weakMapSetIntrinsic(signals,value.value,records)
 if(joined){
  const target=jsEventTargetState(value),added=target.added,removed=target.removed
  target.added=(size:number,type:string,l:JsValue,once:boolean,capture:boolean,passive:boolean,weak:JsValue):void=>{
   added(size,type,l,once,capture,passive,weak)
   if(type==='abort'&&size===1)observe(s)
  }
  target.removed=(size:number,type:string,l:JsValue,capture:boolean):void=>{
   removed(size,type,l,capture);if(type==='abort'&&size===0)detach(s)
  }
 }
 return s
}
function defaultReason(why:JsValue):JsValue{
 if(why.kind!=='undefined')return why
 return jsConstruct(jsDomExceptionClass(),[jsString('This operation was aborted'),jsString('AbortError')])
}
function invalidSequence(message:string):JsValue{return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',message))}
function any(input:JsValue):JsValue{
 if(input.kind!=='object')return invalidSequence('signals cannot be converted to sequence.')
 const method=jsGetKey(input,jsWellKnownSymbol('iterator'))
 if(!jsIsCallable(method))return invalidSequence('signals cannot be converted to sequence.')
 const it=jsIterationFromMethod(input,method),items:Signal[]=[]
 let i=jsForOfNext(it,0)
 while(i>=0){
  const slots=actual(jsForOfAt(it,i))
  if(slots.length===0)return invalidSequence('signals['+items.length+'] is not of type AbortSignal.')
  items.push(slots[0]);i=jsForOfNext(it,i+1)
 }
 const result=newSignal(true)
 for(let j=0;j<items.length;j++){
  const s=items[j]
  if(jsTruthy(jsGet(s.value,'aborted'))){abortState(result,jsGet(s.value,'reason'));return result.value}
  if(!jsTruthy(jsGetKey(s.value,composite)))addSource(result,s)
  else for(let k=0;k<s.sources.length;k++){
   const p=source(s.sources[k])
   if(p.length!==0)addSource(result,p[0])
  }
 }
 return result.value
}
function invoke(m:AbortMember,self:JsValue,args:JsValue[]):JsValue{
 if(m.owner==='Signal'){
  if(m.key==='any')return any(jsArg(args,0))
  if(m.key==='abort'){const s=newSignal(false);mark(s,defaultReason(jsArg(args,0)),nextOrder);nextOrder++;return s.value}
  return jsFault('t2p: AbortSignal.timeout requires its unref timer and lifetime protocol')
 }
 if(m.owner==='Controller.prototype'){
  if(self.kind!=='object'||!weakMapHasIntrinsic(controllers,self.value)){
   if(self.kind==='undefined'||self.kind==='null')return jsThrowTypeError("Cannot read properties of "+(self.kind==='null'?'null':'undefined')+" (reading '#signal')")
   return jsThrowTypeError('Cannot read private member #signal from an object whose class did not declare it')
  }
  let sig=weakMapGetIntrinsic(controllers,self.value,jsUndefined())
  if(sig.kind==='undefined'){sig=newSignal(false).value;weakMapSetIntrinsic(controllers,self.value,sig)}
  if(m.key==='signal')return sig
  abortState(actual(sig)[0],defaultReason(jsArg(args,0)));return jsUndefined()
 }
 const owners=actual(self)
 if(owners.length===0)return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_THIS','Value of "this" must be of type AbortSignal'))
 const s=owners[0]
 if(m.key==='onabort'){
  const target=jsEventTargetState(self)
  if(m.part==='get')return jsNodeGetHandler(target,'abort')
  jsNodeSetHandler(target,'abort',jsArg(args,0));return jsUndefined()
 }
 refresh(s)
 if(m.key==='aborted')return jsGetKey(self,aborted)
 if(m.key==='reason')return jsGetKey(self,reason)
 if(marked(s))return jsThrow(jsGetKey(self,reason))
 return jsUndefined()
}
function callable(m:AbortMember):JsValue{
 return jsSourceCallable(m.name,m.length,m.text,false,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>invoke(m,self,args))
}
function install():void{
 if(signalCtor.kind!=='undefined')return
 const target=jsEventTargetClass()
 const controllerProto=jsObjectValue(newObject(jsObjectValue(objectPrototype),{kind:'ordinary'}))
 signalProto=jsObjectValue(newObject(jsGet(target,'prototype'),{kind:'ordinary'}))
 signalCtor=jsSourceHostFunction('AbortSignal',0,(s:JsValue,a:JsValue[]):JsValue=>jsThrowTypeError("Class constructor AbortSignal cannot be invoked without 'new'"),
  (s:JsValue,a:JsValue[]):JsValue=>jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_ILLEGAL_CONSTRUCTOR','Illegal constructor')),row('Signal','constructor','class').text)
 controllerCtor=jsSourceHostFunction('AbortController',0,(s:JsValue,a:JsValue[]):JsValue=>jsThrowTypeError("Class constructor AbortController cannot be invoked without 'new'"),
  (s:JsValue,a:JsValue[]):JsValue=>{if(s.kind==='object')weakMapSetIntrinsic(controllers,s.value,jsUndefined());return s},row('Controller','constructor','class').text)
 if(signalCtor.kind!=='object'||controllerCtor.kind!=='object'||controllerProto.kind!=='object'||signalProto.kind!=='object'){jsFault('t2p: missing abort prototypes');return}
 signalCtor.value.proto=target
 defineData(signalCtor.value,'prototype',signalProto,false,false,false);defineData(signalProto.value,'constructor',signalCtor,false,true,true)
 defineData(controllerCtor.value,'prototype',controllerProto,false,false,false);defineData(controllerProto.value,'constructor',controllerCtor,false,true,true)
 defineDataKey(signalProto.value,jsWellKnownSymbol('toStringTag'),jsString('AbortSignal'),false,false,true)
 defineDataKey(controllerProto.value,jsWellKnownSymbol('toStringTag'),jsString('AbortController'),false,false,true)
 for(let i=0;i<abortMembers.length;i++){
  const m=abortMembers[i]
  if(m.part==='class'||m.part==='set')continue
  const dest=m.owner==='Signal'?signalCtor:m.owner==='Signal.prototype'?signalProto:controllerProto
  if(dest.kind!=='object')continue
  const fn=callable(m)
  if(m.part==='get')defineAccessor(dest.value,m.key,fn,m.key==='onabort'?callable(row(m.owner,m.key,'set')):jsUndefined(),m.enumerable)
  else defineData(dest.value,m.key,fn,m.enumerable,true,true)
 }
}
export function jsNodeAbortClass(controller:boolean):JsValue{
 install();return controller?controllerCtor:signalCtor
}
