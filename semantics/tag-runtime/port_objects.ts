'use t2 static'
// MessagePort objects consume the common transport. Original Node bindings
// install the standalone session; static components may supply their own owner.
import {type JsValue,type JsObject,type JsCall,jsUndefined,jsNull,jsString,jsNumber,
  jsBoolean,jsArg,jsGet,jsGetProperty,jsGetIndex,jsSetPropertyMode,jsIsArray,
  jsIsCallable,jsTruthy,jsSameValue,jsCall,jsConstruct,jsObjectValue,jsObjectNew,
  newObject,objectPrototype,defineData,defineDataKey,defineAccessor,jsDefine,
  jsNativeFunctionNew,jsTypeErrorClass,jsThrow,jsThrowTypeError,jsFault,
  jsWellKnownSymbol,jsArrayLength,jsInstallEntryCheck} from './core.ts'
import {jsNodeNativeError,jsNodeError} from './node_errors.ts'
import {jsDataCloneError} from './dom_exception.ts'
import {type JsPortEndpoint,jsPortFirst,jsPortEntangle,jsPortPost,jsPortReceive,
  jsPortClose,jsPortStart,jsPortStop,jsPortRef,jsPortHasRef} from './message_port.ts'
import {type JsNodeTarget,jsNodeGetHandler,jsNodeHandlerWrapper,
  jsNodeStoreHandler,jsNodeAdjustHandlerCount} from './node_events.ts'
import {jsEventTargetClass,jsNodeEventTargetClass,jsEventTargetInitialize,
  jsEventTargetState,jsEventTargetRegistryState} from './event_target.ts'
import {jsEventClass,jsEventPrivateKey,jsEventNativeKey,jsEventNativeCallable,
  jsEventNativeConstructor,jsEventInstallInventory,jsEventInitializeBase,
  jsPortMessageEventWithPorts} from './event_values.ts'
import {eventNativeProperties,eventNativeSlot,eventNativeFunctionLength} from './event_metadata.ts'
import {jsInstallNodeSession,jsNodeSessionOwnsTasks} from './node_session.ts'

declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V
const ports=weakMapNewIntrinsic<JsObject,JsPortEndpoint[]>()
const noPorts:JsPortEndpoint[]=[]
const originalCreateEvent=jsGetProperty(jsGet(jsEventTargetClass(),'prototype'),jsEventPrivateKey('target_create'))
const portPrototype=newObject(jsGet(jsNodeEventTargetClass(),'prototype'),{kind:'ordinary'})
const channelPrototype=newObject(jsObjectValue(objectPrototype),{kind:'ordinary'})
const closePrototype=newObject(jsGet(jsEventClass(),'prototype'),{kind:'ordinary'})
let portConstructor:JsValue=jsUndefined()
let channelConstructor:JsValue=jsUndefined()
let closeConstructor:JsValue=jsUndefined()
let outstanding=0
let installed=false

function key(role:string):JsValue { return jsEventPrivateKey(role) }
function field(self:JsValue,role:string):JsValue { return jsGetProperty(self,key(role)) }
function put(self:JsValue,role:string,value:JsValue):void { jsSetPropertyMode(self,key(role),value,true) }
function nativeError(code:string,message:string):JsValue { return jsThrow(jsNodeNativeError(jsTypeErrorClass(),code,message)) }
function backing(self:JsValue):JsPortEndpoint[] {
  if(self.kind==='object'&&weakMapHasIntrinsic(ports,self.value))return weakMapGetIntrinsic(ports,self.value,noPorts)
  jsThrowTypeError('Illegal invocation');return noPorts
}
function invoke(self:JsValue,name:string,args:JsValue[],receiverName:string):JsValue {
  const method=jsGet(self,name)
  if(!jsIsCallable(method))return jsThrowTypeError(receiverName+'.'+name+' is not a function')
  return jsCall(method,self,args)
}
function callSelected(method:JsValue,self:JsValue,args:JsValue[],message:string):JsValue {
  if(!jsIsCallable(method))return jsThrowTypeError(message)
  return jsCall(method,self,args)
}

interface TransferRead {iterable:boolean;values:JsValue[]}
function readTransfer(value:JsValue):TransferRead {
  if(value.kind!=='object')return {iterable:false,values:[]}
  const values:JsValue[]=[]
  if(jsIsArray(value)) {
    // Native arrays snapshot the internal length and ignore @@iterator.
    const length=jsArrayLength(value)
    for(let i=0;i<length;i++)values.push(jsGetIndex(value,i))
    return {iterable:true,values}
  }
  const method=jsGetProperty(value,jsWellKnownSymbol('iterator'))
  if(!jsIsCallable(method))return {iterable:false,values:[]}
  const iterator=jsCall(method,value,[])
  if(iterator.kind!=='object')return {iterable:false,values:[]}
  const next=jsGet(iterator,'next')
  if(!jsIsCallable(next))return {iterable:false,values:[]}
  for(;;) {
    const step=jsCall(next,iterator,[])
    if(step.kind!=='object')return {iterable:false,values:[]}
    if(jsTruthy(jsGet(step,'done')))return {iterable:true,values}
    values.push(jsGet(step,'value'))
  }
}
function transferList(value:JsValue):JsValue[] {
  if(value.kind==='undefined'||value.kind==='null')return []
  if(value.kind!=='object'){nativeError('ERR_INVALID_ARG_TYPE','Optional transferList argument must be an iterable');return []}
  const direct=readTransfer(value)
  if(direct.iterable)return direct.values
  const transfer=jsGet(value,'transfer')
  if(transfer.kind==='undefined')return []
  const selected=readTransfer(transfer)
  if(!selected.iterable){nativeError('ERR_INVALID_ARG_TYPE','Optional options.transfer argument must be an iterable');return []}
  return selected.values
}
function post(self:JsValue,args:JsValue[]):JsValue {
  const selected=backing(self)
  if(args.length===0)return nativeError('ERR_MISSING_ARGS','Not enough arguments to MessagePort.postMessage')
  const transfer=transferList(jsArg(args,1))
  if(transfer.length!==0)return jsFault('t2p: MessagePort transfers need native ownership and transfer admission')
  const result=jsPortPost(selected[0],jsArg(args,0))
  if(!result.ok)return jsThrow(jsDataCloneError(result.error))
  return result.result
}
function handlerState(self:JsValue):JsNodeTarget {
  let own=false
  let supported=false
  if(self.kind==='object'&&!jsIsCallable(self))for(let i=0;i<self.value.props.length;i++) {
    const property=self.value.props[i]
    if(jsSameValue(property.key,key('target_handlers'))) {
      own=true;supported=property.unimplemented==='EventTarget native handler Map'
    }
  }
  if(!own)jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_THIS','Value of "this" must be of type EventTarget'))
  if(!supported){field(self,'target_handlers');jsFault('t2p: MessagePort handler access needs its native Map protocol')}
  return jsEventTargetRegistryState(self)
}
function wrapper(value:JsValue):JsValue {
  let result:JsValue=jsUndefined()
  result=jsEventNativeCallable('MessagePort.eventHandler',(self:JsValue,args:JsValue[]):JsValue=>{
    if(!jsIsCallable(jsGet(result,'handler')))return jsUndefined()
    const callback=jsGet(result,'handler')
    if(!jsIsCallable(callback))return jsFault('t2p: MessagePort handler ReflectApply diagnostics need native formatting')
    return jsCall(callback,self,args)
  })
  jsDefine(result,'handler',value)
  return result
}
function setHandler(self:JsValue,type:string,value:JsValue):JsValue {
  const target=handlerState(self)
  let selected=jsNodeHandlerWrapper(target,type)
  if(selected.kind!=='undefined') {
    if(jsIsCallable(jsGet(selected,'handler'))) {
      const size=jsNodeAdjustHandlerCount(jsEventTargetState(self),type,false)
      const method=field(self,'target_remove')
      const listener=jsGet(selected,'handler')
      callSelected(method,self,[jsNumber(size),jsString(type),listener,jsBoolean(false)],'this[kRemoveListener] is not a function')
    }
    jsSetPropertyMode(selected,jsString('handler'),value,true)
    if(jsIsCallable(jsGet(selected,'handler'))) {
      const size=jsNodeAdjustHandlerCount(jsEventTargetState(self),type,true)
      const method=field(self,'target_new')
      callSelected(method,self,[jsNumber(size),jsString(type),value,jsBoolean(false),jsBoolean(false),jsBoolean(false),jsBoolean(false)],'this[kNewListener] is not a function')
    }
  } else {
    selected=wrapper(value)
    invoke(self,'addEventListener',[jsString(type),selected],'this')
  }
  handlerState(self)
  jsNodeStoreHandler(target,type,selected)
  return jsUndefined()
}
function startForListener(self:JsValue,size:JsValue):void {
  if(size.kind==='number'&&size.value===0){invoke(self,'ref',[],'port');jsPortStart(backing(self)[0])}
}
function stopForListener(self:JsValue,size:JsValue):void {
  if(size.kind==='number'&&size.value===0){jsPortStop(backing(self)[0]);invoke(self,'unref',[],'port')}
}
function init(self:JsValue,args:JsValue[]):JsValue {
  jsEventTargetInitialize(self)
  invoke(self,'unref',[],'port')
  const newListener=jsEventNativeCallable('MessagePort.compat.newListener',(receiver:JsValue,values:JsValue[]):JsValue=>{
    const name=jsArg(values,0)
    if(name.kind==='string'&&name.value==='message')startForListener(self,invoke(self,'listenerCount',[name],'eventEmitter'))
    return jsUndefined()
  })
  invoke(self,'on',[jsString('newListener'),newListener],'eventEmitter')
  const removeListener=jsEventNativeCallable('MessagePort.compat.removeListener',(receiver:JsValue,values:JsValue[]):JsValue=>{
    const name=jsArg(values,0)
    if(name.kind==='string'&&name.value==='message')stopForListener(self,invoke(self,'listenerCount',[name],'eventEmitter'))
    return jsUndefined()
  })
  invoke(self,'on',[jsString('removeListener'),removeListener],'eventEmitter')
  const originalNew=field(self,'target_new')
  const onNew=jsEventNativeCallable('MessagePort.instance.kNewListener',(receiver:JsValue,values:JsValue[]):JsValue=>{
    const type=jsArg(values,1);const size=jsArg(values,0)
    if(type.kind==='string'&&type.value==='message') {
      if(size.kind!=='number')return jsFault('t2p: MessagePort hook size conversion needs its native numeric protocol')
      startForListener(self,jsNumber(size.value-1))
    }
    return jsCall(originalNew,receiver,values)
  })
  const originalRemove=field(self,'target_remove')
  const onRemove=jsEventNativeCallable('MessagePort.instance.kRemoveListener',(receiver:JsValue,values:JsValue[]):JsValue=>{
    const type=jsArg(values,1)
    if(type.kind==='string'&&type.value==='message')stopForListener(self,jsArg(values,0))
    return jsCall(originalRemove,receiver,values)
  })
  if(self.kind!=='object')return jsFault('t2p: missing MessagePort receiver')
  defineDataKey(self.value,key('target_new'),onNew,true,true,true)
  defineDataKey(self.value,key('target_remove'),onRemove,true,true,true)
  put(self,'port_receiving',jsUndefined())
  return jsUndefined()
}
function emit(self:JsValue,data:JsValue,type:string):void {
  if(jsIsCallable(field(self,'target_hybrid'))) {
    put(self,'port_receiving',jsUndefined())
    try {const method=field(self,'target_hybrid');callSelected(method,self,[data,jsString(type),jsUndefined()],'this[kHybridDispatch] is not a function')}
    finally {put(self,'port_receiving',jsUndefined())}
    return
  }
  // Native per-context fallback is an independent small MessageEvent class,
  // not the public WebIDL class. Never silently substitute a plain object.
  jsFault('t2p: MessagePort fallback delivery needs its per-context MessageEvent profile')
}
function allocate(port:JsPortEndpoint):JsValue {
  const value=jsObjectValue(newObject(jsObjectValue(portPrototype),{kind:'message_port'}))
  if(value.kind!=='object')return jsFault('t2p: missing MessagePort object')
  weakMapSetIntrinsic(ports,value.value,[port]);outstanding++
  port.source.owner=value
  port.release=():void=>{outstanding--}
  port.message=(data:JsValue):void=>emit(value,data,'message')
  port.messageError=(error:JsValue):void=>emit(value,error,'messageerror')
  port.closeEvent=():void=>{
    const onclose=field(value,'port_close')
    callSelected(onclose,value,[],'MessagePort close hook is not a function')
  }
  try {const oninit=field(value,'port_init');callSelected(oninit,value,[],'MessagePort init hook is not a function')}
  catch(error){jsPortClose(port);throw error}
  return value
}
function channel(self:JsValue,args:JsValue[]):JsValue {
  const first=jsPortFirst()
  const value1=allocate(first)
  const second=jsPortFirst()
  let value2:JsValue=jsUndefined()
  try {
    value2=allocate(second)
    jsPortEntangle(first,second)
    jsSetPropertyMode(self,jsString('port1'),value1,false)
    jsSetPropertyMode(self,jsString('port2'),value2,false)
  } catch(error){jsPortClose(first);jsPortClose(second);throw error}
  return self
}
function symbolMethod(role:string,body:JsCall):void {
  const index=eventNativeSlot(role);const props=eventNativeProperties('MessagePort.prototype')
  for(let i=0;i<props.length;i++)if(props[i].symbol===index)defineDataKey(portPrototype,jsEventNativeKey(index),jsEventNativeCallable(props[i].method,body),props[i].enumerable,props[i].writable,props[i].configurable)
}
function method(name:string,body:JsCall):void {defineData(portPrototype,name,jsEventNativeCallable('MessagePort.prototype.'+name,body),true,true,true)}
function install():void {
  if(installed)return
  installed=true
  portConstructor=jsNativeFunctionNew('MessagePort',eventNativeFunctionLength('MessagePort'),(self:JsValue,args:JsValue[]):JsValue=>nativeError('ERR_CONSTRUCT_CALL_INVALID','Constructor cannot be called'),(self:JsValue,args:JsValue[]):JsValue=>nativeError('ERR_CONSTRUCT_CALL_INVALID','Constructor cannot be called'))
  channelConstructor=jsNativeFunctionNew('MessageChannel',eventNativeFunctionLength('MessageChannel'),(self:JsValue,args:JsValue[]):JsValue=>nativeError('ERR_CONSTRUCT_CALL_REQUIRED','Cannot call constructor without `new`'),channel)
  if(portConstructor.kind!=='object'||channelConstructor.kind!=='object'){jsFault('t2p: missing port constructors');return}
  portConstructor.value.proto=jsNodeEventTargetClass()
  defineData(portConstructor.value,'prototype',jsObjectValue(portPrototype),false,false,false)
  defineData(portPrototype,'constructor',portConstructor,false,true,true)
  defineData(channelConstructor.value,'prototype',jsObjectValue(channelPrototype),false,false,false)
  defineData(channelPrototype,'constructor',channelConstructor,false,true,true)
  closeConstructor=jsEventNativeConstructor('MessagePortCloseEvent',closePrototype,jsEventClass(),(self:JsValue,args:JsValue[]):JsValue=>jsEventInitializeBase(self,[jsString('close')]))
  jsEventInstallInventory(closePrototype,'MessagePortCloseEvent.prototype')
  method('postMessage',post)
  method('start',(self:JsValue,args:JsValue[]):JsValue=>{jsPortStart(backing(self)[0]);return jsUndefined()})
  method('ref',(self:JsValue,args:JsValue[]):JsValue=>{jsPortRef(backing(self)[0],true);return jsUndefined()})
  method('unref',(self:JsValue,args:JsValue[]):JsValue=>{jsPortRef(backing(self)[0],false);return jsUndefined()})
  method('hasRef',(self:JsValue,args:JsValue[]):JsValue=>jsBoolean(jsPortHasRef(backing(self)[0])))
  method('close',(self:JsValue,args:JsValue[]):JsValue=>{const cb=jsArg(args,0);if(jsIsCallable(cb))invoke(self,'once',[jsString('close'),cb],'this');jsPortClose(backing(self)[0]);return jsUndefined()})
  for(let i=0;i<2;i++) {
    const type=i===0?'message':'messageerror';const name='on'+type
    defineAccessor(portPrototype,name,jsEventNativeCallable('MessagePort.prototype.'+name+':get',(self:JsValue,args:JsValue[]):JsValue=>jsNodeGetHandler(handlerState(self),type)),jsEventNativeCallable('MessagePort.prototype.'+name+':set',(self:JsValue,args:JsValue[]):JsValue=>setHandler(self,type,jsArg(args,0))),true)
  }
  symbolMethod('port_init',init)
  symbolMethod('port_close',(self:JsValue,args:JsValue[]):JsValue=>{const dispatch=jsGet(self,'dispatchEvent');const event=jsConstruct(closeConstructor,[]);callSelected(dispatch,self,[event],'this.dispatchEvent is not a function');return jsUndefined()})
  symbolMethod('target_create',(self:JsValue,args:JsValue[]):JsValue=>{
    const type=jsArg(args,1)
    if(type.kind!=='string'||(type.value!=='message'&&type.value!=='messageerror'))return jsCall(originalCreateEvent,self,args)
    const selected=field(self,'port_receiving');put(self,'port_receiving',jsUndefined())
    return jsPortMessageEventWithPorts(jsArg(args,0),type.value,selected).value
  })
  jsEventInstallInventory(portConstructor.value,'MessagePort');jsEventInstallInventory(channelConstructor.value,'MessageChannel')
  jsEventInstallInventory(portPrototype,'MessagePort.prototype');jsEventInstallInventory(channelPrototype,'MessageChannel.prototype')
  jsInstallEntryCheck((finishing:boolean):void=>{if(outstanding!==0&&!jsNodeSessionOwnsTasks())jsFault('t2p: MessagePort objects need their native lease and session owner')})
}
export function jsMessageChannelClass():JsValue {install();return channelConstructor}
export function jsMessagePortClass():JsValue {install();return portConstructor}
export function jsNodeMessageChannelClass():JsValue {jsInstallNodeSession();return jsMessageChannelClass()}
export function jsNodeMessagePortClass():JsValue {jsInstallNodeSession();return jsMessagePortClass()}
export function jsPortObjectReceive(value:JsValue):JsValue {
  if(value.kind!=='object'||!weakMapHasIntrinsic(ports,value.value))return nativeError('ERR_INVALID_ARG_TYPE','The "port" argument must be a MessagePort instance')
  const port=backing(value)[0]
  if(port.detached)return jsFault('t2p: fully closed MessagePort receive needs a supported native provider')
  const reply=jsPortReceive(port)
  if(!reply.present)return jsUndefined()
  const result=jsObjectNew();jsDefine(result,'message',reply.value);return result
}
