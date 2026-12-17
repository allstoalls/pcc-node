'use t2 static'
// Install and lazily materialize the selected Node global in this execution.
import {type JsValue,type Property,jsUndefined,jsNumber,jsString,jsSameValue,jsFault,
 jsObjectValue,newObject,objectPrototype,defineData,jsObjectGlobal,jsWellKnownSymbol,jsSourceCallable,jsArg} from './core.ts'
import {type GlobalNativeProperty,globalNativeProperties} from './global_metadata.ts'
import {electronNodeGlobalProperties} from './electron_node_global_metadata.ts'
import {jsElectronNodeBuffer} from './node_buffer_boundary.ts'
import {jsStandardGlobal} from './standard_globals.ts'
import {jsNodeUint8Array,jsNodeWideArray,jsNodeBufferClass,jsNodeWebCrypto,jsNodeCryptoGlobalGet} from './node_web_crypto.ts'
import {jsNodeAbortClass} from './node_abort.ts'
import {jsNodeFetchBinding} from './node_fetch.ts'
import {jsNodeStructuredClone} from './node_structured_clone.ts'
import {jsDomExceptionClass} from './dom_exception.ts'
import {jsNodeWebStreamClass} from './node_web_stream.ts'
import {jsNodeURLGlobal} from './node_file_url.ts'
import {jsNodeNavigator} from './node_navigator.ts'
import {jsNodeGlobalTimer,jsNodeQueueMicrotask} from './node_global_timers.ts'
import {jsNodeConsole} from './console.ts'
import {jsElectronNodeConsole} from './node_console.ts'
import {jsNodeProcess,jsElectronNodeProcess} from './node_process.ts'
import {jsNodeMessageChannelClass,jsNodeMessagePortClass} from './port_objects.ts'
import {jsEventClass,jsCustomEventClass,jsMessageEventClass} from './event_values.ts'
import {jsEventTargetClass} from './event_target.ts'
import {jsNodePerformance,jsNodePerformanceClass} from './node_performance.ts'

function nativeValue(name:string):JsValue {
  if(electronMainProfile&&(name==="process"||name==="setTimeout"||name==="setInterval"||name==="setImmediate"))return electronMainValue(name)
  const common=jsStandardGlobal(name)
  if(common.kind!=='undefined')return common
  if(electronNodeProfile && (name==="AbortSignal"||name==="AbortController"))return jsNodeAbortClass(name==="AbortController")
  if(electronNodeProfile && (name==="fetch"||name==="Request"||name==="Headers"||name==="Response"))return jsNodeFetchBinding(name)
  if(electronNodeProfile && name==="Uint8Array")return jsNodeUint8Array()
  if(electronNodeProfile && (name==="Int32Array"||name==="Uint32Array"||name==="Float64Array"))return jsNodeWideArray(name)
  if(electronNodeProfile && (name==="ArrayBuffer"||name==="SharedArrayBuffer"))return jsNodeBufferClass(name==="SharedArrayBuffer")
  if(electronNodeProfile && name==="Crypto")return jsNodeWebCrypto(true)
  if(electronNodeProfile && name==="structuredClone")return jsNodeStructuredClone()
  if(electronNodeProfile && name==="DOMException")return jsDomExceptionClass()
  if(electronNodeProfile && name==="Buffer")return jsElectronNodeBuffer()
  if(electronNodeProfile&&(name==="TextDecoderStream"||name==="TransformStream"||name==="TransformStreamDefaultController"||name==="ReadableStream"||name==="WritableStream"||name==="ReadableStreamDefaultReader"||name==="WritableStreamDefaultWriter"))return jsNodeWebStreamClass(name)
  if(electronNodeProfile && name==="URL")return jsNodeURLGlobal()
  if(electronNodeProfile && (name==="navigator" || name==="Navigator"))return jsNodeNavigator(name==="Navigator")
  if(name==="console")return electronNodeProfile?jsElectronNodeConsole():jsNodeConsole()
  if(name==="process")return electronNodeProfile?jsElectronNodeProcess():jsNodeProcess()
  if(name==="MessageChannel")return jsNodeMessageChannelClass()
  if(name==="MessagePort")return jsNodeMessagePortClass()
  if(name==="Event")return jsEventClass()
  if(name==="CustomEvent")return jsCustomEventClass()
  if(name==="MessageEvent")return jsMessageEventClass()
  if(name==="EventTarget")return jsEventTargetClass()
  if(name==="performance")return jsNodePerformance()
  if(name==="Performance")return jsNodePerformanceClass()
  if(electronNodeProfile && name==="queueMicrotask")return jsNodeQueueMicrotask()
  if(name==="setTimeout"||name==="clearTimeout"||name==="setInterval"||name==="clearInterval")return jsNodeGlobalTimer(name)
  return jsFault('t2p: Node global.'+name+' needs its original builtin value protocol')
}

let globalValue: JsValue = jsUndefined()
// Electron 44.7.0 run as Node 24.21.0 (the Harness backend) has its own native
// inventory: the Node 22 globals in its own order plus seven more. Units
// compiled for that runtime reach the global object through the
// jsElectronNodeGlobal* entries, which select it before first use.
let electronNodeProfile=false
export function jsSelectElectronNodeProfile():JsValue {
  if(electronMainProfile)return jsFault('t2p: the Electron main global profile is not the run-as-Node profile')
  if(globalValue.kind!=='undefined'){
    if(!electronNodeProfile)return jsFault('t2p: the Node 22 global object exists before the Electron run-as-Node global profile was selected')
    return globalValue
  }
  electronNodeProfile=true
  return globalValue
}
// The Electron 44.7.0 main process has the run-as-Node inventory, in the same
// order and with the same descriptors, except for two kinds of values. Its
// process is the main process, and setTimeout, setInterval and setImmediate
// are Electron's uv-loop wrappers. The main profile's resolver supplies them.
let electronMainProfile=false
let electronMainValue:(name:string)=>JsValue=(name:string):JsValue=>jsFault('t2p: Electron main global profile is not selected')
export function jsSelectElectronMainProfile(resolve:(name:string)=>JsValue):JsValue {
  if(globalValue.kind!=='undefined'){
    if(!electronMainProfile)return jsFault('t2p: the Node global object exists before the Electron main global profile was selected')
    return globalValue
  }
  electronNodeProfile=true
  electronMainProfile=true
  electronMainValue=resolve
  return globalValue
}

interface AccessorSlot { name:string; assigned:boolean; value:JsValue }
const accessorSlots: AccessorSlot[] = []

function accessorValue(slot:AccessorSlot):JsValue {
  if (!slot.assigned) { slot.value=nativeValue(slot.name); slot.assigned=true }
  return slot.value
}
function accessorFunction(row:GlobalNativeProperty, slot:AccessorSlot, setter:boolean):JsValue {
  const text=setter?row.setText:row.getText
  if(text==='')return jsUndefined()
  const name=setter?row.setName:row.getName
  const length=setter?row.setLength:row.getLength
  const constructible=setter?row.setConstructible:row.getConstructible
  return jsSourceCallable(name,length,text,constructible,true,
    (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
      // These captured closure-backed accessors ignore their receiver. Each
      // value still needs its independently admitted original native protocol.
      if(electronNodeProfile&&slot.name==='crypto'&&!setter)return jsNodeCryptoGlobalGet(self,globalValue)
      if(slot.name!=='process'&&slot.name!=='Buffer'&&slot.name!=='performance'&&!(electronNodeProfile&&slot.name==='navigator'))return jsFault('t2p: Node global.'+slot.name+' needs its original lazy accessor protocol')
      if(setter){slot.value=jsArg(args,0);slot.assigned=true;return jsUndefined()}
      return accessorValue(slot)
    })
}
function materialize(key:JsValue):void {
  const value=globalValue
  if(value.kind!=='object') {jsFault('t2p: missing source global object');return}
  for(let i=0;i<value.value.props.length;i++) {
    const property=value.value.props[i]
    if(jsSameValue(property.key,key)) {
      if(property.unimplemented==='')return
      if(key.kind!=='string'){jsFault('t2p: unknown native global Symbol value');return}
      if(property.accessor){jsFault('t2p: missing native global accessor binding');return}
      property.value=nativeValue(key.value)
      property.unimplemented=''
      return
    }
  }
}

/** typeof of a captured native global whose value is still unimplemented, or ''.
 * A program that only tests for the global never reaches its value boundary. */
export function jsNodePendingGlobalType(name:string):string {
  const value=globalValue
  if(value.kind!=='object')return ''
  let pending=false
  for(let i=0;i<value.value.props.length;i++) {
    const property=value.value.props[i]
    if(property.key.kind==='string'&&property.key.value===name)pending=property.unimplemented!==''&&!property.accessor
  }
  if(!pending)return ''
  const rows=electronNodeProfile?electronNodeGlobalProperties():globalNativeProperties()
  for(let i=0;i<rows.length;i++)if(!rows[i].symbol&&rows[i].name===name)return rows[i].valueKind
  return ''
}

export function jsNodeInstalledGlobal():JsValue {
  if(globalValue.kind!=='undefined')return globalValue
  const prototype=newObject(jsObjectValue(objectPrototype),{kind:'ordinary'})
  defineData(prototype,'constructor',jsObjectGlobal(),false,true,true)
  const object=newObject(jsObjectValue(prototype),{kind:'global_object',materialize})
  globalValue=jsObjectValue(object)
  const properties=electronNodeProfile?electronNodeGlobalProperties():globalNativeProperties()
  for(let i=0;i<properties.length;i++) {
    const row=properties[i]
    const key=row.symbol?jsWellKnownSymbol(row.name):jsString(row.name)
    const property:Property={key,value:jsUndefined(),getter:jsUndefined(),setter:jsUndefined(),
      accessor:row.accessor,enumerable:row.enumerable,writable:row.writable,
      configurable:row.configurable,unimplemented:'Node global.'+row.name}
    if(row.accessor) {
      const slot:AccessorSlot={name:row.name,assigned:false,value:jsUndefined()}
      accessorSlots.push(slot)
      property.getter=accessorFunction(row,slot,false)
      property.setter=accessorFunction(row,slot,true)
      property.unimplemented=''
    } else if(row.symbol&&row.name==='toStringTag') {property.value=jsString('global');property.unimplemented=''}
    else if(row.name==='globalThis'||row.name==='global'){property.value=globalValue;property.unimplemented=''}
    else if(row.name==='undefined'){property.unimplemented=''}
    else if(row.name==='NaN'){property.value=jsNumber(0/0);property.unimplemented=''}
    else if(row.name==='Infinity'){property.value=jsNumber(1/0);property.unimplemented=''}
    object.props.push(property)
  }
  return globalValue
}
