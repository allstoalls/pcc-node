'use t2 static'
// The formatter uses a non-flowing byte Transform with a synchronous transform
// callback. Readable owns its prototype/length. Writable completions run nextTick.
import {type JsValue, type JsObject, jsUndefined, jsNull, jsNumber, jsBoolean, jsString, jsArg,
 jsGet, jsSet, jsSetKey, jsCall, jsCallMethod, jsConstruct, jsInstanceOf, jsIsCallable, jsTruthy,
 jsSameValue, jsSourceCallable, jsObjectNew, jsObjectValue, objectPrototype, jsHostObject, jsSymbolDescribed,
 defineData, defineAccessor, jsThrow, jsErrorClass, jsTypeErrorClass, jsFault, jsFunctionWithArity} from './core.ts'
import {jsNodeError, jsNodeReceived} from './node_errors.ts'
import {jsInitTransformReadable, jsTransformReadableLength} from './node_readable.ts'
import {jsElectronNodeBuffer, jsNodeFileBuffer} from './node_buffer_boundary.ts'
import {jsNodeChunkBytes} from './node_web_crypto.ts'
import {jsElectronNodeEmitter} from './electron_node_events.ts'
import {jsInstallNodeSession} from './node_session.ts'
import {jsNodeNextTick} from './node_ticks.ts'
import {utf8Encode} from './utf8.ts'
import {type StreamFunction, type StreamProperty, transformFunction, duplexFunction,
 callbackFunction, prefinishFunction, members, duplexMembers, duplexStatics} from './node_transform_metadata.ts'
import {jsNodeWritable} from './node_net_socket.ts'

interface ByteState { chunks:JsValue[]; length:number; writing:boolean; writeLength:number }
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V
const states=weakMapNewIntrinsic<JsObject,ByteState>()
const absent:ByteState={chunks:[],length:0,writing:false,writeLength:0}
const kCallback=jsSymbolDescribed('kCallback')
function boundary(reason:string):JsValue {return jsFault('t2p: node:stream Transform needs its '+reason+' protocol')}
function state(self:JsValue):ByteState {
 if(self.kind==='object'){
  const s=weakMapGetIntrinsic(states,self.value,absent)
  if(s!==absent)return s
 }
 boundary('native receiver');return absent
}

function buffer(chunk:JsValue,encoding:JsValue):JsValue {
 if(chunk.kind==='string'){
  if(encoding.kind!=='undefined'&&encoding.kind!=='null'&&!(encoding.kind==='string'&&(encoding.value==='utf8'||encoding.value==='utf-8')))return boundary('selected byte encoding')
  return jsNodeFileBuffer(utf8Encode(chunk.value))
 }
 if(chunk.kind==='object'&&jsInstanceOf(chunk,jsElectronNodeBuffer()))return chunk
 if(chunk.kind==='null')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_STREAM_NULL_VALUES','May not write null values to stream'))
 if(chunk.kind==='object')return boundary('typed-array and DataView byte views')
 return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "chunk" argument must be of type string or an instance of Buffer, TypedArray, or DataView. Received '+jsNodeReceived(chunk)))
}

export function jsTransformPush(self:JsValue,chunk:JsValue):boolean {
 if(chunk.kind==='null'){boundary('EOF and stream finish');return false}
 const s=state(self),bytes=buffer(chunk,jsUndefined()),size=jsGet(bytes,'length')
 if(size.kind!=='number'){boundary('Buffer length');return false}
 if(size.value>0){s.chunks.push(bytes);s.length+=size.value;jsTransformReadableLength(self,s.length,false)}
 return s.length<65536
}

export function jsTransformRead(self:JsValue,size:JsValue):JsValue {
 const s=state(self)
 if(size.kind!=='undefined'){
  if(size.kind!=='number'||size.value%1!==0||size.value<0)return boundary('coerced read size')
  if(size.value>65536)return boundary('resizing the readable high-water mark')
  if(size.value===0||size.value>s.length)return jsNull()
  if(size.value!==s.length)return boundary('partial Buffer views')
 }
 if(s.length===0)return jsNull()
 let result=s.chunks[0]
 if(s.chunks.length>1){
  const bytes:number[]=[]
  for(let i=0;i<s.chunks.length;i++){
   const part=jsNodeChunkBytes(s.chunks[i])
   for(let k=0;k<part.length;k++)bytes.push(part[k])
  }
  result=jsNodeFileBuffer(bytes)
 }
 s.chunks=[];s.length=0;jsTransformReadableLength(self,0,true)
 return result
}

function write(self:JsValue,args:JsValue[]):JsValue {
 const s=state(self)
 if(s.writing)return boundary('queued or reentrant writes')
 let encoding=jsArg(args,1),cb=jsArg(args,2)
 if(jsIsCallable(encoding)){cb=encoding;encoding=jsUndefined()}
 const chunk=buffer(jsArg(args,0),encoding),size=jsGet(chunk,'length')
 if(size.kind!=='number')return boundary('Buffer length')
 s.writeLength=size.value;s.writing=true
 const done=jsFunctionWithArity('onwrite',1,(receiver:JsValue,result:JsValue[]):JsValue=>{
  if(jsTruthy(jsArg(result,0)))return boundary('errored writable and destroy events')
  if(!s.writing)return boundary('multiple write callbacks')
  s.writing=false;s.writeLength=0
  if(jsIsCallable(cb))jsNodeNextTick(():void=>{jsCall(cb,jsUndefined(),[jsNull()])})
  return jsUndefined()
 })
 jsCallMethod(self,'_write',[chunk,jsString('buffer'),done])
 if(s.writing)return boundary('asynchronous transforms or writable backpressure')
 return jsBoolean(true)
}

function transforming(self:JsValue,args:JsValue[]):JsValue {
 const s=state(self),before=s.length,complete=jsArg(args,2)
 const cb=jsSourceCallable(callbackFunction.name,callbackFunction.arity,callbackFunction.text,false,true,
  (callee:JsValue,target:JsValue,receiver:JsValue,result:JsValue[]):JsValue=>{
   const err=jsArg(result,0),value=jsArg(result,1)
   if(jsTruthy(err)){jsCall(complete,jsUndefined(),[err]);return jsUndefined()}
   if(value.kind!=='null'&&value.kind!=='undefined')jsCallMethod(self,'push',[value])
   if(s.length===before||s.length<65536)jsCall(complete,jsUndefined(),[])
   else return boundary('readable backpressure')
   return jsUndefined()
  })
 jsCallMethod(self,'_transform',[jsArg(args,0),jsArg(args,1),cb])
 return jsUndefined()
}

function member(key:string,self:JsValue,args:JsValue[]):JsValue {
 if(key==='write')return write(self,args)
 if(key==='_write')return transforming(self,args)
 if(key==='_read')return jsUndefined()
 if(key==='_transform')return jsThrow(jsNodeError(jsErrorClass(),'ERR_METHOD_NOT_IMPLEMENTED','The _transform() method is not implemented'))
 const s=state(self)
 if(key==='get writableLength')return jsNumber(s.writeLength)
 if(key==='get writableHighWaterMark')return jsNumber(65536)
 if(key==='get writableCorked')return jsNumber(0)
 if(key==='get writable')return jsBoolean(true)
 if(key==='get destroyed'||key==='get writableObjectMode'||key==='get writableNeedDrain'||key==='get writableEnded'||key==='get writableFinished')return jsBoolean(false)
 return boundary(key)
}
function callable(row:StreamFunction,operation:string):JsValue {
 if(row.text==='')return jsUndefined()
 return jsSourceCallable(row.name,row.arity,row.text,row.constructible,true,
  (callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue=>member(operation,self,args))
}
function install(target:JsValue,rows:StreamProperty[],duplex:boolean):void {
 if(target.kind!=='object')return
 for(let i=0;i<rows.length;i++){
  const r=rows[i]
  if(r.accessor){
   defineAccessor(target.value,r.key,callable(r.get,'get '+r.key),callable(r.set,'set '+r.key),r.enumerable)
   target.value.props[target.value.props.length-1].configurable=r.configurable
  }else{
   const value=r.key==='_writev' ? jsNull() : callable(r.method,duplex&&r.key==='_write'?'Duplex._write':r.key)
   defineData(target.value,r.key,value,r.enumerable,r.writable,r.configurable)
  }
 }
}

function initialize(callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue {
 if(!jsInstanceOf(self,callee))return jsConstruct(callee,args)
 if(self.kind!=='object')return boundary('constructor receiver')
 const options=jsArg(args,0)
 if(options.kind!=='undefined'&&options.kind!=='null'){
  if(options.kind!=='object'||options.value.internal.kind!=='ordinary'||!jsSameValue(options.value.proto,jsObjectValue(objectPrototype)))return boundary('nonordinary options')
  for(let i=0;i<options.value.props.length;i++){
   const p=options.value.props[i]
   if(p.accessor||p.key.kind!=='string'||p.key.value!=='transform')return boundary('custom stream options')
  }
 }
 jsInstallNodeSession()
 const s:ByteState={chunks:[],length:0,writing:false,writeLength:0}
 weakMapSetIntrinsic(states,self.value,s)
 const events=jsObjectNew(),keys=['close','error','prefinish','finish','drain','data','end','readable']
 for(let i=0;i<keys.length;i++)jsSet(events,keys[i],jsUndefined())
 jsSet(self,'_events',events)
 jsInitTransformReadable(self)
 const holder=jsHostObject(jsNull(),'WritableState',['errorEmitted'],false)
 if(holder.kind==='object')defineData(holder.value,'errorEmitted',jsBoolean(false),false,true,true)
 jsSet(self,'_writableState',holder)
 jsSet(self,'allowHalfOpen',jsBoolean(true))
 jsCall(jsElectronNodeEmitter().value,self,[options])
 jsSetKey(self,kCallback,jsNull())
 if(options.kind==='object'){
  const fn=jsGet(options,'transform')
  if(jsIsCallable(fn))jsSet(self,'_transform',fn)
 }
 jsCallMethod(self,'on',[jsString('prefinish'),prefinish])
 return jsUndefined()
}

const prefinish=jsSourceCallable(prefinishFunction.name,prefinishFunction.arity,prefinishFunction.text,prefinishFunction.constructible,true,
 (c:JsValue,t:JsValue,s:JsValue,args:JsValue[]):JsValue=>boundary('prefinish and flush'))

export function jsInstallTransformTypes(stream:JsValue,readable:JsValue):void {
 const duplex=jsSourceCallable('Duplex',duplexFunction.arity,duplexFunction.text,true,true,
  (c:JsValue,t:JsValue,s:JsValue,args:JsValue[]):JsValue=>boundary('independent Duplex construction'))
 const transform=jsSourceCallable('Transform',transformFunction.arity,transformFunction.text,true,true,initialize)
 const dp=jsGet(duplex,'prototype'),tp=jsGet(transform,'prototype')
 if(stream.kind!=='object'||duplex.kind!=='object'||transform.kind!=='object'||dp.kind!=='object'||tp.kind!=='object'){boundary('constructor storage');return}
 duplex.value.proto=readable;dp.value.proto=jsGet(readable,'prototype')
 transform.value.proto=duplex;tp.value.proto=dp
 install(dp,duplexMembers,true);install(duplex,duplexStatics,true);install(tp,members,false)
 defineData(stream.value,'Writable',jsNodeWritable(stream),true,true,true)
 defineData(stream.value,'Duplex',duplex,true,true,true);defineData(stream.value,'Transform',transform,true,true,true)
}
