'use t2 static'
// The Web Streams exposed by Node 24 in the original Host. All callbacks and
// chunks remain in the linked JavaScript realm.
import {type JsObject,type JsValue,jsUndefined,jsBoolean,jsNumber,jsString,jsArg,jsGet,jsSet,jsObjectNew,jsSameValue,jsFunctionWithArity,jsEnqueueJob,jsCall,jsCallMethod,jsConstruct,jsTruthy,jsIsCallable,
 jsToString,jsObjectValue,objectPrototype,newObject,jsPartialHostObject,jsSourceHostFunction,jsSourceCallable,jsFunctionPropertyBoundary,
 jsWellKnownSymbol,jsAdmitSymbolKeys,defineData,defineDataKey,defineAccessor,jsThrow,jsFault,jsThrowTypeError,
 jsTypeErrorClass,jsRangeErrorClass} from './core.ts'
import {type PromiseCapability,jsPromiseCapability,jsPromiseAwait,jsPromiseThenIntrinsic,jsPromiseObserve,jsPromiseMarkHandled} from './promise.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {jsAsyncIteratorPrototype} from './async_generator.ts'
import {jsNodeChunkBytes} from './node_web_crypto.ts'
import {utf8Decoder,utf8Decode} from './utf8.ts'
import {streamNextText,streamReturnText,streamSelfText,streamClasses} from './node_web_stream_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void

declare function utf16UnitsIntrinsic(text:string):number[]
declare function utf16StringIntrinsic(u:number[],a:number,b:number):string
const decoderBoms:WeakMap<JsObject,boolean>=weakMapNewIntrinsic()
interface WriteRequest {closing:boolean;cap:PromiseCapability;chunk:JsValue}
interface Stream {
 readable:JsValue; writable:JsValue; controller:JsValue
 transformer:JsValue; transform:JsValue; flush:JsValue; cancel:JsValue
 writableError:boolean;writableReason:JsValue;activeClose:boolean;disturbed:boolean; nativeCancel:(reason:JsValue)=>void; started:boolean; busy:boolean; closing:boolean; finished:boolean; readEnded:boolean
 reader:JsValue; writer:JsValue; reads:PromiseCapability[]; writes:WriteRequest[]
 readerClosed:PromiseCapability; writerClosed:PromiseCapability
 chunks:JsValue[]; failed:boolean; reason:JsValue
}
interface Brand { role:string; stream:Stream; closed:PromiseCapability[] }
interface Binding { name:string; ctor:JsValue; proto:JsValue }
const brands:WeakMap<JsObject,Brand[]>=weakMapNewIntrinsic()
const classes:Binding[]=[]
function attach(value:JsValue,role:string,stream:Stream):void {
 const item:Brand={role,stream,closed:[]}
 const slots:Brand[]=[item]
 if(value.kind==='object')weakMapSetIntrinsic(brands,value.value,slots)
}
function nodeTypeError(code:string,message:string):JsValue{return jsThrow(jsNodeError(jsTypeErrorClass(),code,message))}
function endpoint(role:string,stream:Stream):JsValue {
 const ctor=jsNodeWebStreamClass(role),proto=jsGet(ctor,'prototype')
 const value=jsPartialHostObject(proto,role,[])
 jsAdmitSymbolKeys(value,[jsWellKnownSymbol('toStringTag'),jsWellKnownSymbol('asyncIterator'),jsWellKnownSymbol('toPrimitive')])
 if((role==='ReadableStream'||role==='WritableStream')&&value.kind==='object')defineData(value.value,'constructor',ctor,true,true,true)
 attach(value,role,stream)
 return value
}
function option(value:JsValue,key:string):JsValue {
 if(value.kind==='undefined'||value.kind==='null')return jsUndefined()
 return jsGet(value,key)
}
function validateObject(value:JsValue,label:string,allowNull:boolean):void {
 if(value.kind==='object'||value.kind==='undefined'||(allowNull&&value.kind==='null'))return
 nodeTypeError('ERR_INVALID_ARG_TYPE','The "'+label+'" argument must be of type object. Received '+jsNodeReceived(value))
}
function callback(value:JsValue,key:string):JsValue {
 if(jsTruthy(value)&&!jsIsCallable(value))return nodeTypeError('ERR_INVALID_ARG_TYPE','The "transformer.'+key+'" property must be of type function. Received '+jsNodeReceived(value))
 return value
}
function invalidType(key:string,value:JsValue):JsValue {
 if(value.kind==='object'||value.kind==='symbol')return jsFault('t2p: transformer type requires Node inspection')
 const spelling=value.kind==='string'?"'"+value.value+"'":jsToString(value)
 return jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_INVALID_ARG_VALUE',"The property 'transformer."+key+"' is invalid. Received "+spelling))
}
function construct(name:string,self:JsValue,args:JsValue[]):JsValue {
 if(name==='TextDecoderStream')return decoderClass(self,args)
 if(name==='TransformStreamDefaultController')return nodeTypeError('ERR_ILLEGAL_CONSTRUCTOR','Illegal constructor')
 if(name!=='TransformStream')return jsFault('t2p: Node '+name+' public construction needs its stream algorithm')
 const transformer=jsArg(args,0),write=jsArg(args,1),read=jsArg(args,2)
 validateObject(transformer,'transformer',false);validateObject(write,'writableStrategy',true);validateObject(read,'readableStrategy',true)
 const readType=option(transformer,'readableType'),writeType=option(transformer,'writableType'),start=option(transformer,'start')
 if(readType.kind!=='undefined')return invalidType('readableType',readType)
 if(writeType.kind!=='undefined')return invalidType('writableType',writeType)
 const rh=option(read,'highWaterMark'),rs=option(read,'size'),wh=option(write,'highWaterMark'),ws=option(write,'size')
 if((rh.kind!=='undefined'&&(rh.kind!=='number'||rh.value!==0))||rs.kind!=='undefined'||
   (wh.kind!=='undefined'&&(wh.kind!=='number'||wh.value!==1))||ws.kind!=='undefined')
  return jsFault('t2p: TransformStream needs its nondefault queuing strategy')
 const transform=option(transformer,'transform'),flush=option(transformer,'flush'),cancel=option(transformer,'cancel')
 const stream:Stream={readable:jsUndefined(),writable:jsUndefined(),controller:jsUndefined(),transformer,
  transform:callback(transform,'transform'),flush:callback(flush,'flush'),cancel:callback(cancel,'cancel'),
  writableError:false,writableReason:jsUndefined(),activeClose:false,disturbed:false,nativeCancel:(reason:JsValue):void=>{},started:false,busy:false,closing:false,finished:false,readEnded:false,reader:jsUndefined(),writer:jsUndefined(),
  readerClosed:closedCapability(),writerClosed:closedCapability(),reads:[],writes:[],chunks:[],failed:false,reason:jsUndefined()}
 attach(self,name,stream)
 stream.readable=endpoint('ReadableStream',stream);stream.writable=endpoint('WritableStream',stream)
 stream.controller=endpoint('TransformStreamDefaultController',stream)
 const result=start.kind==='undefined'?jsUndefined():jsCall(start,transformer,[stream.controller])
 jsPromiseAwait(result,jsFunctionWithArity('',1,(self:JsValue,argv:JsValue[]):JsValue=>{
  stream.started=true;pump(stream);return jsUndefined()
 }),jsFunctionWithArity('',1,(self:JsValue,argv:JsValue[]):JsValue=>{
  fail(stream,jsArg(argv,0));return jsUndefined()
 }))
 return self
}
function resolve(cap:PromiseCapability,value:JsValue):void{jsCall(cap.resolve,jsUndefined(),[value])}
function reject(cap:PromiseCapability,reason:JsValue):void{jsCall(cap.reject,jsUndefined(),[reason])}
function settled(value:JsValue,failed:boolean):JsValue{
 const cap=jsPromiseCapability()
 if(failed)reject(cap,value);else resolve(cap,value)
 return cap.promise
}
function stateError(message:string):JsValue{return jsNodeError(jsTypeErrorClass(),'ERR_INVALID_STATE','Invalid state: '+message)}
function readResult(value:JsValue,done:boolean,queued:boolean):JsValue{
 const result=jsObjectNew()
 if(queued){jsSet(result,'done',jsBoolean(done));jsSet(result,'value',value)}
 else{jsSet(result,'value',value);jsSet(result,'done',jsBoolean(done))}
 return result
}
function nextRead(stream:Stream):PromiseCapability{
 const cap=stream.reads[0]
 for(let i=1;i<stream.reads.length;i++)stream.reads[i-1]=stream.reads[i]
 stream.reads.pop();return cap
}
function closeReadable(stream:Stream):void{
 if(stream.chunks.length!==0)return
 stream.readEnded=true
 while(stream.reads.length>0)resolve(nextRead(stream),readResult(jsUndefined(),true,false))
 resolve(stream.readerClosed,jsUndefined())
}
function fail(stream:Stream,reason:JsValue):void{
 if(stream.failed||stream.readEnded)return
 stream.failed=true;stream.reason=reason;stream.chunks=[]
 while(stream.reads.length>0)reject(nextRead(stream),reason)
 for(let i=0;i<stream.writes.length;i++)reject(stream.writes[i].cap,reason)
 stream.writes=[]
 reject(stream.readerClosed,reason);reject(stream.writerClosed,reason)
}
function enqueue(stream:Stream,chunk:JsValue):JsValue{
 if(stream.failed||stream.readEnded||stream.finished)return jsThrow(stateError('Unable to enqueue'))
 if(stream.reads.length>0)resolve(nextRead(stream),readResult(chunk,false,false))
 else stream.chunks.push(chunk)
 return jsUndefined()
}
// At the default readable HWM of zero, the first pending read supplies demand.
// A transform that emits nothing retains that demand for the next write.
function pump(stream:Stream):void{
 if(!stream.started||stream.busy||stream.failed||stream.writes.length===0)return
 const request=stream.writes[0]
 if(!request.closing&&stream.reads.length===0)return
 for(let i=1;i<stream.writes.length;i++)stream.writes[i-1]=stream.writes[i]
 stream.writes.pop();stream.busy=true;stream.activeClose=request.closing
 jsEnqueueJob(():void=>{
  let returned=jsUndefined()
  try{
   if(stream.failed){reject(request.cap,stream.reason);stream.busy=false;return}
   if(request.closing){
    if(jsTruthy(stream.flush))returned=jsCall(stream.flush,stream.transformer,[stream.controller])
   }else if(jsTruthy(stream.transform))returned=jsCall(stream.transform,stream.transformer,[request.chunk,stream.controller])
   else enqueue(stream,request.chunk)
  }catch(error){
   const reason=error as JsValue
   fail(stream,reason);reject(request.cap,reason);stream.busy=false;return
  }
  jsPromiseAwait(returned,jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{
   stream.busy=false
   if(request.closing&&stream.failed){reject(request.cap,stream.reason);return jsUndefined()}
   if(request.closing){stream.finished=true;closeReadable(stream);resolve(stream.writerClosed,jsUndefined())}
   resolve(request.cap,jsUndefined());pump(stream);return jsUndefined()
  }),jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{
   const reason=jsArg(args,0);stream.busy=false;fail(stream,reason);reject(request.cap,reason);return jsUndefined()
  }))
 })
}
function closedCapability():PromiseCapability{
 const cap=jsPromiseCapability()
 jsPromiseMarkHandled(cap.promise)
 return cap
}
function acquire(stream:Stream,reader:boolean):JsValue{
 if(reader?stream.reader.kind!=='undefined':stream.writer.kind!=='undefined')return jsThrow(stateError(reader?'ReadableStream is locked':'WritableStream is locked'))
 const owner=endpoint(reader?'ReadableStreamDefaultReader':'WritableStreamDefaultWriter',stream)
 const closed=closedCapability()
 const empty:Brand[]=[]
 if(owner.kind==='object')weakMapGetIntrinsic(brands,owner.value,empty)[0].closed.push(closed)
 if(reader){stream.reader=owner;stream.readerClosed=closed}
 else{stream.writer=owner;stream.writerClosed=closed}
 if(!reader&&stream.writableError)reject(closed,stream.writableReason)
 else if(stream.failed)reject(closed,stream.reason)
 else if(reader?stream.readEnded:stream.finished)resolve(closed,jsUndefined())
 return owner
}
function release(stream:Stream,reader:boolean):JsValue{
 const reason=stateError(reader?'Reader released':'Writer has been released')
 const owner=reader?stream.reader:stream.writer
 if(owner.kind==='object'&&(stream.failed||(reader?stream.readEnded:stream.finished))){
  const empty:Brand[]=[]
  const slot=weakMapGetIntrinsic(brands,owner.value,empty)[0]
  const closed=closedCapability()
  reject(closed,reason);slot.closed[0]=closed
 }
 if(reader){
  reject(stream.readerClosed,reason);stream.reader=jsUndefined()
  const pending=stateError('Releasing reader')
  while(stream.reads.length>0)reject(nextRead(stream),pending)
 }else{reject(stream.writerClosed,reason);stream.writer=jsUndefined()}
 return jsUndefined()
}
function cancelStream(stream:Stream,why:JsValue):JsValue{
 stream.disturbed=true
 if(stream.failed)return settled(stream.reason,true)
 if(stream.readEnded)return settled(jsUndefined(),false)
 stream.nativeCancel(why)
 stream.chunks=[];closeReadable(stream);stream.finished=true;signalWriterFault(stream,why)
 if(jsTruthy(stream.cancel)){
  const cap=jsPromiseCapability()
  try{resolve(cap,jsCall(stream.cancel,stream.transformer,[why]))}catch(caught){reject(cap,caught as JsValue)}
  return cap.promise
 }
 return settled(jsUndefined(),false)
}
function readerOp(stream:Stream,self:JsValue,key:string,args:JsValue[]):JsValue{
 if(!jsSameValue(self,stream.reader)){
  if(key==='releaseLock')return jsUndefined()
  return settled(stateError('The reader is not attached to a stream'),true)
 }
 if(key==='releaseLock')return release(stream,true)
 if(key==='cancel')return cancelStream(stream,jsArg(args,0))
 if(key!=='read')return jsFault('t2p: Node reader '+key+' needs its cancellation protocol')
 stream.disturbed=true
 if(stream.failed)return settled(stream.reason,true)
 if(stream.chunks.length>0){
  const value=stream.chunks[0]
  for(let i=1;i<stream.chunks.length;i++)stream.chunks[i-1]=stream.chunks[i]
  stream.chunks.pop()
  if(stream.finished)closeReadable(stream)
  return settled(readResult(value,false,true),false)
 }
 if(stream.readEnded)return settled(readResult(jsUndefined(),true,false),false)
 const cap=jsPromiseCapability();stream.reads.push(cap);pump(stream);return cap.promise
}
function writerOp(stream:Stream,self:JsValue,key:string,args:JsValue[]):JsValue{
 if(!jsSameValue(self,stream.writer)){
  if(key==='releaseLock')return jsUndefined()
  if(key==='desiredSize')return jsThrow(stateError('Writer is not bound to a WritableStream'))
  return settled(stateError('Writer is not bound to a WritableStream'),true)
 }
 if(key==='releaseLock')return release(stream,false)
 if(stream.writableError)return settled(stream.writableReason,true)
 if(key!=='write'&&key!=='close')return jsFault('t2p: Node writer '+key+' needs its original stream protocol')
 if(stream.failed)return settled(stream.reason,true)
 if(stream.closing)return settled(stateError(key==='close'?'Failure to close WritableStream':'WritableStream is closed'),true)
 const closing=key==='close',cap=jsPromiseCapability()
 if(closing)stream.closing=true
 stream.writes.push({closing,cap,chunk:jsArg(args,0)})
 pump(stream);return cap.promise
}
function signalWriterFault(stream:Stream,why:JsValue):void{
 stream.writableError=true;stream.writableReason=why
 for(let i=0;i<stream.writes.length;i++)reject(stream.writes[i].cap,why)
 stream.writes=[];reject(stream.writerClosed,why)
}
function decoderClass(self:JsValue,args:JsValue[]):JsValue{
 const encoding=jsArg(args,0),opts=jsArg(args,1)
 const label=encoding.kind==='undefined'?'utf-8':jsToString(encoding)
 const u=utf16UnitsIntrinsic(label)
 let a=0,b=u.length
 while(a<b&&(u[a]===32||u[a]===9||u[a]===10||u[a]===12||u[a]===13))a++
 while(b>a&&(u[b-1]===32||u[b-1]===9||u[b-1]===10||u[b-1]===12||u[b-1]===13))b--
 for(let i=a;i<b;i++)if(u[i]>=65&&u[i]<=90)u[i]+=32
 const normalized=utf16StringIntrinsic(u,a,b)
 if(normalized!=='utf-8'&&normalized!=='utf8'&&normalized!=='unicode-1-1-utf-8'&&normalized!=='unicode11utf8'&&normalized!=='unicode20utf8'&&normalized!=='x-unicode20utf8')return jsFault('t2p: TextDecoderStream requires the selected encoding')
 validateObject(opts,'options',true)
 if(jsTruthy(option(opts,'fatal')))return jsFault('t2p: TextDecoderStream fatal decoding needs the rejecting UTF-8 profile')
 const ignore=jsTruthy(option(opts,'ignoreBOM')),decoder=utf8Decoder()
 let first=true
 const deliver=(bytes:number[],final:boolean,controller:JsValue):void=>{
  let text=utf8Decode(decoder,bytes,final)
  if(first&&text!==''){
   first=false
   const units=utf16UnitsIntrinsic(text)
   if(!ignore&&units[0]===65279)text=utf16StringIntrinsic(units,1,units.length)
  }
  if(text!=='')jsCallMethod(controller,'enqueue',[jsString(text)])
 }
 const transformer=jsObjectNew()
 jsSet(transformer,'transform',jsFunctionWithArity('',2,(s:JsValue,args:JsValue[]):JsValue=>{
  deliver(jsNodeChunkBytes(jsArg(args,0)),false,jsArg(args,1));return jsUndefined()
 }))
 jsSet(transformer,'flush',jsFunctionWithArity('',1,(s:JsValue,args:JsValue[]):JsValue=>{
  const controller=jsArg(args,0);deliver([],true,controller);return jsCallMethod(controller,'terminate',[])
 }))
 const wrapped=jsConstruct(jsNodeWebStreamClass('TransformStream'),[transformer])
 const slot=brand(wrapped,'TransformStream')
 attach(self,'TextDecoderStream',slot.stream)
 if(self.kind==='object')weakMapSetIntrinsic(decoderBoms,self.value,ignore)
 return self
}
function brand(value:JsValue,role:string):Brand{
 const none:Brand[]=[]
 const entries:Brand[]=value.kind==='object'?weakMapGetIntrinsic(brands,value.value,none):none
 if(entries.length!==1||entries[0].role!==role)nodeTypeError('ERR_INVALID_ARG_TYPE','Expected '+role)
 return entries[0]
}
interface Pipe {input:Stream;output:Stream;reader:JsValue;writer:JsValue;stopClose:boolean;stopAbort:boolean;stopCancel:boolean;done:boolean}
function unlockPipe(p:Pipe):void{
 release(p.input,true);release(p.output,false)
}
function stopPipe(p:Pipe,source:boolean,why:JsValue):void{
 if(p.done)return
 p.done=true
 if(source){if(!p.stopAbort)fail(p.output,why)}
 else if(!p.stopCancel){const result=cancelStream(p.input,why);jsPromiseMarkHandled(result)}
 unlockPipe(p)
}
function pipeRead(p:Pipe):void{
 if(p.done)return
 const yes=jsFunctionWithArity('',1,(s:JsValue,args:JsValue[]):JsValue=>{
  if(p.done)return jsUndefined()
  const row=jsArg(args,0),done=jsTruthy(jsGet(row,'done'))
  if(done&&p.stopClose){p.done=true;unlockPipe(p);return jsUndefined()}
  const payload:JsValue[]=[]
  if(!done)payload.push(jsGet(row,'value'))
  const write=writerOp(p.output,p.writer,done?'close':'write',payload)
  jsPromiseAwait(write,jsFunctionWithArity('',0,(s:JsValue,a:JsValue[]):JsValue=>{
   if(!p.done){if(done){p.done=true;unlockPipe(p)}else pipeRead(p)}
   return jsUndefined()
  }),jsFunctionWithArity('',1,(s:JsValue,a:JsValue[]):JsValue=>{stopPipe(p,false,jsArg(a,0));return jsUndefined()}))
  return jsUndefined()
 })
 jsPromiseAwait(readerOp(p.input,p.reader,'read',[]),yes,jsFunctionWithArity('',1,(s:JsValue,a:JsValue[]):JsValue=>{stopPipe(p,true,jsArg(a,0));return jsUndefined()}))
}
function pipeThrough(input:Stream,args:JsValue[]):JsValue{
 const transform=jsArg(args,0),readable=option(transform,'readable')
 brand(readable,'ReadableStream')
 const writable=brand(option(transform,'writable'),'WritableStream').stream,opts=jsArg(args,1)
 validateObject(opts,'options',true)
 const preventAbort=jsTruthy(option(opts,'preventAbort')),preventCancel=jsTruthy(option(opts,'preventCancel')),preventClose=jsTruthy(option(opts,'preventClose'))
 if(option(opts,'signal').kind!=='undefined')return jsFault('t2p: pipeThrough options.signal needs its pipe abort steps')
 if(input.reader.kind!=='undefined')return jsThrow(stateError('The ReadableStream is locked'))
 if(writable.writer.kind!=='undefined')return jsThrow(stateError('The WritableStream is locked'))
 const p:Pipe={input,output:writable,reader:acquire(input,true),writer:acquire(writable,false),stopClose:preventClose,stopAbort:preventAbort,stopCancel:preventCancel,done:false}
 input.disturbed=true
 jsPromiseObserve(writable.writerClosed.promise,jsUndefined(),jsFunctionWithArity('',1,(s:JsValue,a:JsValue[]):JsValue=>{stopPipe(p,false,jsArg(a,0));return jsUndefined()}))
 jsEnqueueJob(():void=>pipeRead(p))
 return readable
}
interface StreamCursor {stream:Stream;reader:JsValue;current:JsValue;done:boolean;preventCancel:boolean}
function cursorStep(c:StreamCursor,returning:boolean,value:JsValue):JsValue{
 if(c.done)return settled(readResult(returning?value:jsUndefined(),true,false),false)
 if(returning){
  c.done=true;const result=c.preventCancel?settled(jsUndefined(),false):cancelStream(c.stream,value)
  release(c.stream,true)
  return jsPromiseThenIntrinsic(result,jsFunctionWithArity('',0,(s:JsValue,a:JsValue[]):JsValue=>readResult(value,true,false)),jsUndefined())
 }
 return jsPromiseThenIntrinsic(readerOp(c.stream,c.reader,'read',[]),jsFunctionWithArity('',1,(s:JsValue,a:JsValue[]):JsValue=>{
  const item=jsArg(a,0);if(jsTruthy(jsGet(item,'done'))){c.done=true;release(c.stream,true)}return item
 }),jsFunctionWithArity('',1,(s:JsValue,a:JsValue[]):JsValue=>{c.done=true;release(c.stream,true);return jsThrow(jsArg(a,0))}))
}
function cursorRequest(c:StreamCursor,returning:boolean,value:JsValue):JsValue{
 const next=jsFunctionWithArity('',0,(s:JsValue,a:JsValue[]):JsValue=>cursorStep(c,returning,value))
 const pending=c.current.kind==='undefined'?cursorStep(c,returning,value):jsPromiseThenIntrinsic(c.current,next,next)
 c.current=pending
 const clear=jsFunctionWithArity('',0,(s:JsValue,a:JsValue[]):JsValue=>{if(jsSameValue(c.current,pending))c.current=jsUndefined();return jsUndefined()})
 jsPromiseObserve(pending,clear,clear)
 return pending
}
function values(stream:Stream,opts:JsValue):JsValue{
 validateObject(opts,'options',true)
 const preventCancel=jsTruthy(option(opts,'preventCancel')),reader=acquire(stream,true)
 const cursor:StreamCursor={stream,reader,current:settled(jsUndefined(),false),done:false,preventCancel}
 const obj=jsObjectValue(newObject(jsAsyncIteratorPrototype(),{kind:'ordinary'}))
 if(obj.kind!=='object')return jsFault('t2p: missing stream iterator object')
 defineData(obj.value,'next',jsSourceCallable('next',0,streamNextText,false,true,(fn:JsValue,t:JsValue,self:JsValue,a:JsValue[]):JsValue=>cursorRequest(cursor,false,jsUndefined())),true,true,true)
 defineData(obj.value,'return',jsSourceCallable('return',1,streamReturnText,false,true,(fn:JsValue,t:JsValue,self:JsValue,a:JsValue[]):JsValue=>cursorRequest(cursor,true,jsArg(a,0))),true,true,true)
 defineDataKey(obj.value,jsWellKnownSymbol('asyncIterator'),jsSourceCallable('[Symbol.asyncIterator]',0,streamSelfText,false,true,(fn:JsValue,t:JsValue,self:JsValue,a:JsValue[]):JsValue=>self),true,true,true)
 return obj
}
function member(role:string,key:string,self:JsValue,args:JsValue[]):JsValue {
 const empty:Brand[]=[]
 const slots:Brand[]=self.kind==='object'?weakMapGetIntrinsic(brands,self.value,empty):empty
 if(slots.length!==1||slots[0].role!==role)return nodeTypeError('ERR_INVALID_THIS','Value of "this" must be of type '+role)
 const slot=slots[0],stream=slot.stream
 if(key==='closed'&&slot.closed.length===1)return slot.closed[0].promise
 if(role==='TextDecoderStream'){
  if(key==='encoding')return jsString('utf-8')
  if(key==='fatal')return jsBoolean(false)
  if(key==='ignoreBOM')return jsBoolean(self.kind==='object'&&weakMapGetIntrinsic(decoderBoms,self.value,false))
  return key==='readable'?stream.readable:stream.writable
 }
 if(role==='TransformStream')return key==='readable'?stream.readable:stream.writable
 if(role==='TransformStreamDefaultController'){
  if(key==='desiredSize')return stream.failed?{kind:'null'}:jsNumber(0-stream.chunks.length)
  if(key==='terminate'){
   stream.finished=true;closeReadable(stream)
   if(!stream.activeClose)signalWriterFault(stream,stateError('TransformStream has been terminated'))
   return jsUndefined()
  }
  if(key==='enqueue')return enqueue(stream,jsArg(args,0))
  if(key==='error'){fail(stream,jsArg(args,0));return jsUndefined()}
 }
 if(role==='ReadableStream'){
  if(key==='pipeThrough')return pipeThrough(stream,args)
  if(key==='values')return values(stream,jsArg(args,0))
  if(key==='cancel'){
   if(stream.reader.kind!=='undefined')return settled(stateError('ReadableStream is locked'),true)
   return cancelStream(stream,jsArg(args,0))
  }
  if(key==='locked')return jsBoolean(stream.reader.kind!=='undefined')
  if(key==='getReader'){
   const raw=jsArg(args,0)
   if(option(raw,'mode').kind!=='undefined')return jsFault('t2p: Node reader requires its BYOB mode protocol')
   return acquire(stream,true)
  }
 }
 if(role==='WritableStream'){
  if(key==='locked')return jsBoolean(stream.writer.kind!=='undefined')
  if(key==='getWriter')return acquire(stream,false)
 }
 if(role==='ReadableStreamDefaultReader')return readerOp(stream,self,key,args)
 if(role==='WritableStreamDefaultWriter')return writerOp(stream,self,key,args)
 return jsFault('t2p: Node '+role+'.'+key+' needs its stream algorithm')
}
export function jsNodeWebStreamClass(name:string):JsValue {
 for(let i=0;i<classes.length;i++)if(classes[i].name===name)return classes[i].ctor
 for(let i=0;i<streamClasses.length;i++){
  const row=streamClasses[i]
  if(row.name!==name)continue
  const ctor=jsSourceHostFunction(name,row.arity,(self:JsValue,args:JsValue[]):JsValue=>jsThrowTypeError("Class constructor "+name+" cannot be invoked without 'new'"),
   (self:JsValue,args:JsValue[]):JsValue=>construct(name,self,args),row.text)
  const proto=jsObjectValue(newObject(jsObjectValue(objectPrototype),{kind:'ordinary'}))
  if(ctor.kind!=='object'||proto.kind!=='object')return jsFault('t2p: stream prototype unavailable')
  defineData(ctor.value,'prototype',proto,false,false,false)
  defineData(proto.value,'constructor',ctor,false,true,true)
  const entries=row.members
  for(let j=0;j<entries.length;j++){
   const m=entries[j],key=m.key
   const fn=jsSourceCallable(m.name,m.arity,m.text,false,true,(c:JsValue,t:JsValue,self:JsValue,args:JsValue[]):JsValue=>member(name,key,self,args))
   if(m.getter)defineAccessor(proto.value,key,fn,jsUndefined(),m.enumerable)
   else defineData(proto.value,key,fn,m.enumerable,true,true)
  }
  if(name!=='TextDecoderStream')defineDataKey(proto.value,jsWellKnownSymbol('toStringTag'),jsString(name),false,false,true)
  if(name==='ReadableStream'){
   defineDataKey(proto.value,jsWellKnownSymbol('asyncIterator'),jsGet(proto,'values'),false,true,true)
   jsFunctionPropertyBoundary(ctor,name,['from'])
   jsAdmitSymbolKeys(ctor,[jsWellKnownSymbol('hasInstance'),jsWellKnownSymbol('toPrimitive'),jsWellKnownSymbol('toStringTag')])
  }
  classes.push({name,ctor,proto});return ctor
 }
 return jsFault('t2p: missing Node Web Streams class '+name)
}

export interface JsNodeBodySource {readable:JsValue; write:(value:JsValue)=>JsValue; close:()=>JsValue; error:(why:JsValue)=>void; disturbed:()=>boolean}
export function jsNodeBodySource(cancel:(why:JsValue)=>void):JsNodeBodySource{
 const transform=jsConstruct(jsNodeWebStreamClass('TransformStream'),[]),empty:Brand[]=[]
 if(transform.kind!=='object')jsFault('t2p: missing response stream')
 const slots:Brand[]=transform.kind==='object'?weakMapGetIntrinsic(brands,transform.value,empty):empty
 const stream=slots[0].stream,writer=acquire(stream,false)
 stream.nativeCancel=cancel
 return {readable:stream.readable,write:(v:JsValue):JsValue=>writerOp(stream,writer,'write',[v]),
  close:():JsValue=>writerOp(stream,writer,'close',[]),error:(why:JsValue):void=>{fail(stream,why)},disturbed:():boolean=>stream.disturbed}
}
