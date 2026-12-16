'use t2 static'
// node:http createServer and Server for Electron 44.7.0 run as Node 24.21.0, following
// lib/_http_server.js and the parser callbacks of _http_common.js: connections with
// pipelining, keep-alive and its timeouts, request bodies, Expect, upgrades, parse
// errors with 400, 408, 413 and 431 answers, and idle or forced connection closing.
// The parser takes a connection's bytes from its native stream, as parser.consume()
// does, until a 'data' or 'readable' listener takes the Socket back.
// Options other than the timeouts, requireHostHeader, joinDuplicateHeaders, noDelay
// and the message classes keep named boundaries, as do maxRequestsPerSocket and
// Symbol.asyncDispose. The http.* diagnostics channels have no publisher here.
import {type JsValue,type JsObject,jsUndefined,jsNull,jsString,jsNumber,jsBoolean,jsFault,jsThrow,jsGet,jsSet,jsTypeof,jsTruthy,jsObjectNew,jsFunctionWithArity,jsSourceCallable,
 jsHostObject,jsCallSource,jsConstruct,jsInstanceOf,jsErrorNew,jsErrorClass,jsTypeErrorClass,jsArg,defineData,jsArrayNew,jsToString} from './core.ts'
import {jsNodeError,jsNodeReceived,jsNodeValidateInteger} from './node_errors.ts'
import {jsNodeNextTick} from './node_ticks.ts'
import {utf8Encode} from './utf8.ts'
import {hostElapsedMilliseconds} from './host_clock.ts'
import {jsNodeReadableState} from './node_readable.ts'
import {jsNodeFileBuffer} from './node_buffer_boundary.ts'
import {jsNodeChunkBytes} from './node_web_crypto.ts'
import {jsNodeGlobalTimer} from './node_global_timers.ts'
import {jsNodeSocketConsume,jsNodeSocketUnconsume,jsNodeSocketReading,jsNodeSocketPrototype,jsNodeSocketHasHandle,jsNodeWritableNeedDrain} from './node_net_socket.ts'
import {type JsHttpHead,type JsHttpParser,type JsHttpResult,jsHttpParser,jsHttpExecute,jsHttpFinish} from './node_http_parser.ts'
import {jsHttpCall,jsHttpClass,jsHttpInstall,jsHttpMessageClass,jsHttpListeners,jsHttpStatusText,jsHttpReadStart,jsHttpEmitClose,jsHttpHasWord,jsHttpOut} from './node_http_message.ts'
import {jsNetServerClass,jsNetServerConstruct,jsNetServerClose} from './node_net_server.ts'
import {nodeHttpServerCallable,nodeHttpCreateServerCallable,nodeHttpServerMembers} from './node_http_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V

// One connection: its HTTPParser and the state object of connectionListenerInternal.
// started is last_message_start_, zero between messages (an idle connection).
interface Connection {
 server:JsValue;socket:JsValue;parser:JsHttpParser[];object:JsValue;consumed:boolean;freed:boolean;incoming:JsValue;onIncoming:boolean;maxPairs:number
 started:number;headersDone:boolean;requests:JsValue[];responses:JsValue[];outgoingData:number;keepAliveSet:boolean
 onData:JsValue;onEnd:JsValue;onClose:JsValue;onDrain:JsValue
}
interface ServerState {connections:Connection[];timer:JsValue;incoming:JsValue;response:JsValue;joinHeaders:boolean}
interface ServerRealm {server:JsValue;onError:JsValue;onTimeout:JsValue;onResume:JsValue;onPause:JsValue;clearIncoming:JsValue;noop:JsValue;encoding:JsValue}
const servers=weakMapNewIntrinsic<JsObject,ServerState>()
const parsers=weakMapNewIntrinsic<JsObject,Connection>()
const realms:ServerRealm[]=[]
function boundary(message:string):JsValue {return jsFault('t2p: node:http '+message+' is not translated yet')}
function call(target:JsValue,key:string,args:JsValue[]):JsValue {return jsHttpCall(target,key,args)}
function truthy(target:JsValue,key:string):boolean {return jsTruthy(jsGet(target,key))}
function nullish(value:JsValue):boolean {return value.kind==='undefined'||value.kind==='null'}
function numberOf(value:JsValue):number {return value.kind==='number'?value.value:0/0}
function same(left:JsValue,right:JsValue):boolean {return left.kind==='object'&&right.kind==='object'&&left.value===right.value}
function emit(target:JsValue,name:string,args:JsValue[]):boolean {
 const all:JsValue[]=[jsString(name)]
 for(let i=0;i<args.length;i++)all.push(args[i])
 return jsTruthy(call(target,'emit',all))
}
function on(target:JsValue,name:string,listener:JsValue):void {call(target,'on',[jsString(name),listener])}
function off(target:JsValue,name:string,listener:JsValue):void {call(target,'removeListener',[jsString(name),listener])}
function stateOf(server:JsValue):ServerState {
 const none:ServerState={connections:[],timer:jsUndefined(),incoming:jsUndefined(),response:jsUndefined(),joinHeaders:false}
 if(server.kind!=='object'||!weakMapHasIntrinsic(servers,server.value)){boundary('Server state');return none}
 return weakMapGetIntrinsic(servers,server.value,none)
}
/** The connection behind socket.parser, or none once the parser was freed. */
function connectionOf(socket:JsValue):Connection[] {
 const parser=jsGet(socket,'parser')
 if(parser.kind!=='object'||!weakMapHasIntrinsic(parsers,parser.value))return []
 const found:Connection[]=[]
 const all=stateOf(jsGet(socket,'server')).connections
 for(let i=0;i<all.length;i++)if(same(all[i].object,parser))found.push(all[i])
 return found
}
function setTimer(name:string,args:JsValue[]):JsValue {return jsCallSource(jsNodeGlobalTimer(name),jsUndefined(),args,name,true)}

// --- parser callbacks ---
function freeParser(c:Connection):void {
 if(c.freed)return
 c.freed=true
 if(c.consumed){jsNodeSocketUnconsume(c.socket);c.consumed=false}
 const state=stateOf(c.server),kept:Connection[]=[]
 for(let i=0;i<state.connections.length;i++)if(state.connections[i]!==c)kept.push(state.connections[i])
 state.connections=kept
 c.onIncoming=false
 jsSet(c.socket,'parser',jsNull())
}
function strings(values:string[],limit:number):JsValue {
 const out:JsValue[]=[]
 for(let i=0;i<values.length&&i<limit;i++)out.push(jsString(values[i]))
 return jsArrayNew(out)
}
/** parserOnHeadersComplete. Over 32 headers arrive in batches, which are cut at the limit. */
function onHead(c:Connection,head:JsHttpHead):number {
 const state=stateOf(c.server),count=head.headers.length
 c.headersDone=true
 const request=jsConstruct(state.incoming,[c.socket])
 c.incoming=request
 jsSet(request,'httpVersionMajor',jsNumber(head.major));jsSet(request,'httpVersionMinor',jsNumber(head.minor))
 jsSet(request,'httpVersion',jsString(jsToString(jsNumber(head.major))+'.'+jsToString(jsNumber(head.minor))))
 jsSet(request,'joinDuplicateHeaders',state.joinHeaders?jsBoolean(true):jsNull())
 jsSet(request,'url',jsString(head.url))
 jsSet(request,'upgrade',jsBoolean(head.upgrade))
 const limit=c.maxPairs>0?c.maxPairs:count
 call(request,'_addHeaderLines',[strings(head.headers,count>64?limit:count),jsNumber(count<limit?count:limit)])
 jsSet(request,'method',jsString(head.method))
 return onIncoming(c,request,head.keepAlive)
}
/** parserOnBody. */
function onBody(c:Connection,bytes:number[]):void {
 const request=c.incoming
 if(request.kind==='null'||truthy(request,'_dumped'))return
 if(!jsTruthy(call(request,'push',[jsNodeFileBuffer(bytes)]))&&jsTruthy(c.socket))call(c.socket,'pause',[])
}
/** parserOnMessageComplete: the request ends even while the user still reads it. */
function onComplete(c:Connection,trailers:string[]):void {
 c.started=0
 const request=c.incoming
 if(request.kind!=='null'){
  jsSet(request,'complete',jsBoolean(true))
  if(trailers.length>0)call(request,'_addHeaderLines',[strings(trailers,trailers.length),jsNumber(trailers.length)])
  call(request,'push',[jsNull()])
 }
 jsHttpReadStart(c.socket)
}

// --- connections ---
function parseError(result:JsHttpResult,packet:JsValue):JsValue {
 // socketOnEnd passes the parser's own error on, without the reason in its text.
 const error=jsErrorNew(jsErrorClass(),packet.kind==='undefined'?'Parse Error':'Parse Error: '+result.reason)
 if(error.kind!=='object')return error
 defineData(error.value,'bytesParsed',jsNumber(result.consumed),true,true,true)
 defineData(error.value,'code',jsString(result.code),true,true,true)
 defineData(error.value,'reason',jsString(result.reason),true,true,true)
 if(packet.kind!=='undefined')defineData(error.value,'rawPacket',packet,true,true,true)
 return error
}
function plainAnswer(code:number):JsValue {return jsNodeFileBuffer(utf8Encode('HTTP/1.1 '+jsToString(jsNumber(code))+' '+jsHttpStatusText(code)+'\r\nConnection: close\r\n\r\n'))}
/** socketOnError, called with the Socket as its receiver. */
function socketError(r:ServerRealm,socket:JsValue,error:JsValue):void {
 off(socket,'error',r.onError)
 if(numberOf(call(socket,'listenerCount',[jsString('error'),r.noop]))===0)on(socket,'error',r.noop)
 if(emit(jsGet(socket,'server'),'clientError',[error,socket]))return
 // Answer unless a response already started on this connection.
 const message=jsGet(socket,'_httpMessage')
 if(truthy(socket,'writable')&&(!jsTruthy(message)||!truthy(message,'_headerSent'))){
  const code=jsGet(error,'code'),name=code.kind==='string'?code.value:''
  call(socket,'write',[plainAnswer(name==='HPE_HEADER_OVERFLOW'?431:name==='HPE_CHUNK_EXTENSIONS_OVERFLOW'?413:name==='ERR_HTTP_REQUEST_TIMEOUT'?408:400)])
 }
 call(socket,'destroy',[error])
}
function unconsume(r:ServerRealm,c:Connection):void {
 if(!jsTruthy(jsGet(c.socket,'_handle')))return
 if(c.consumed)jsNodeSocketUnconsume(c.socket)
 c.consumed=false
 off(c.socket,'pause',r.onPause)
 off(c.socket,'resume',r.onResume)
}
/** onParserExecuteCommon over one input. */
function executed(r:ServerRealm,c:Connection,result:JsHttpResult,bytes:number[]):void {
 const socket=c.socket
 if(result.code!==''){socketError(r,socket,parseError(result,jsNodeFileBuffer(bytes)));return}
 const request=c.incoming
 if(jsTruthy(request)&&truthy(request,'upgrade')){
  off(socket,'data',c.onData);off(socket,'end',c.onEnd);off(socket,'close',c.onClose);off(socket,'drain',c.onDrain)
  off(socket,'error',r.onError);off(socket,'timeout',r.onTimeout)
  unconsume(r,c)
  const server=c.server,method=jsGet(request,'method')
  freeParser(c)
  jsSet(request,'parser',jsNull())
  const name=method.kind==='string'&&method.value==='CONNECT'?'connect':'upgrade'
  if(jsHttpListeners(server,name)>0){
   const rest:number[]=[]
   for(let i=result.consumed;i<bytes.length;i++)rest.push(bytes[i])
   // socket.readableFlowing = null: the next consumer starts the flow.
   const readable=jsNodeReadableState(socket)
   readable.hasFlowing=false;readable.flowing=false
   emit(server,name,[request,socket,jsNodeFileBuffer(rest)])
  }else call(socket,'destroy',[])
 }
}
function feed(c:Connection,bytes:number[]):JsHttpResult {return jsHttpExecute(c.parser[0],bytes)}
function drain(c:Connection):void {
 const socket=c.socket,mark=numberOf(jsGet(socket,'writableHighWaterMark'))
 // The parser and socket resume once the pipelined answers are written.
 if(truthy(socket,'_paused')&&!(c.outgoingData>mark)){jsSet(socket,'_paused',jsBoolean(false));call(socket,'resume',[])}
 const message=jsGet(socket,'_httpMessage')
 if(jsTruthy(message)&&!truthy(message,'finished')){
  const out=jsHttpOut(message)
  if(out.needDrain&&numberOf(jsGet(message,'writableLength'))===0){out.needDrain=false;emit(message,'drain',[])}
 }
}
function aborted():JsValue {return jsNodeConnReset('aborted')}
/** ConnResetException(message): an Error with code ECONNRESET. */
function jsNodeConnReset(message:string):JsValue {
 const error=jsErrorNew(jsErrorClass(),message)
 if(error.kind==='object')defineData(error.value,'code',jsString('ECONNRESET'),true,true,true)
 return error
}
function abortAll(messages:JsValue[]):void {for(let i=0;i<messages.length;i++)call(messages[i],'destroy',[aborted()])}
function bound(name:string,length:number,run:(args:JsValue[])=>void):JsValue {
 return jsFunctionWithArity('bound '+name,length,(self:JsValue,args:JsValue[]):JsValue=>{run(args);return jsUndefined()})
}
/** generateSocketListenerWrapper: a data listener takes the bytes from the parser. */
function listenerWrapper(r:ServerRealm,name:string):JsValue {
 return jsFunctionWithArity('socketListenerWrap',2,(self:JsValue,args:JsValue[]):JsValue=>{
  const prototype=jsNodeSocketPrototype(),event=jsArg(args,0)
  const result=jsCallSource(jsGet(prototype,name),self,[event,jsArg(args,1)],name,true)
  const found=connectionOf(self)
  if(found.length===0){
   jsSet(self,'on',jsGet(prototype,'on'));jsSet(self,'addListener',jsGet(prototype,'addListener'));jsSet(self,'prependListener',jsGet(prototype,'prependListener'))
   return result
  }
  if(event.kind==='string'&&(event.value==='data'||event.value==='readable'))unconsume(r,found[0])
  return result
 })
}
/** connectionListenerInternal. */
function connection(r:ServerRealm,server:JsValue,socket:JsValue):void {
 const state=stateOf(server)
 jsSet(socket,'server',server)
 const timeout=jsGet(server,'timeout')
 if(jsTruthy(timeout)&&jsTypeof(jsGet(socket,'setTimeout'))==='function')call(socket,'setTimeout',[timeout])
 on(socket,'timeout',r.onTimeout)
 const c:Connection={server,socket,parser:[],object:jsHostObject(jsNull(),'HTTPParser',[],false),consumed:false,freed:false,incoming:jsNull(),onIncoming:true,maxPairs:2000,
  started:hostElapsedMilliseconds()+1,headersDone:false,requests:[],responses:[],outgoingData:0,keepAliveSet:false,onData:jsUndefined(),onEnd:jsUndefined(),onClose:jsUndefined(),onDrain:jsUndefined()}
 const limit=jsGet(server,'maxHeaderSize'),pairs=jsGet(server,'maxHeadersCount')
 if(pairs.kind==='number')c.maxPairs=pairs.value*2
 c.parser.push(jsHttpParser(jsTruthy(limit)?numberOf(limit):0,{begin:():void=>{c.started=hostElapsedMilliseconds()+1;c.headersDone=false},
  head:(head:JsHttpHead):number=>onHead(c,head),body:(bytes:number[]):void=>onBody(c,bytes),complete:(trailers:string[]):void=>onComplete(c,trailers)}))
 state.connections.push(c)
 if(c.object.kind==='object')weakMapSetIntrinsic(parsers,c.object.value,c)
 jsSet(socket,'parser',c.object)
 c.onData=bound('socketOnData',1,(args:JsValue[]):void=>{const bytes=jsNodeChunkBytes(jsArg(args,0));executed(r,c,feed(c,bytes),bytes)})
 c.onEnd=bound('socketOnEnd',0,(args:JsValue[]):void=>{
  const result=jsHttpFinish(c.parser[0])
  if(result.code!=='')socketError(r,socket,parseError(result,jsUndefined()))
  else if(!truthy(server,'httpAllowHalfOpen'))call(socket,'end',[])
  else if(c.responses.length>0)jsSet(c.responses[c.responses.length-1],'_last',jsBoolean(true))
  else if(truthy(socket,'_httpMessage'))jsSet(jsGet(socket,'_httpMessage'),'_last',jsBoolean(true))
  else call(socket,'end',[])
 })
 c.onClose=bound('socketOnClose',0,(args:JsValue[]):void=>{
  freeParser(c)
  const requests=c.requests,responses=c.responses
  c.requests=[];c.responses=[]
  abortAll(requests);abortAll(responses)
 })
 c.onDrain=bound('socketOnDrain',0,(args:JsValue[]):void=>drain(c))
 on(socket,'data',c.onData);on(socket,'error',r.onError);on(socket,'end',c.onEnd);on(socket,'close',c.onClose);on(socket,'drain',c.onDrain)
 // Only for a consumed handle: pause and resume reach the native stream.
 on(socket,'resume',r.onResume);on(socket,'pause',r.onPause)
 jsSet(socket,'on',listenerWrapper(r,'on'));jsSet(socket,'addListener',listenerWrapper(r,'addListener'));jsSet(socket,'prependListener',listenerWrapper(r,'prependListener'))
 jsSet(socket,'setEncoding',r.encoding)
 c.consumed=jsNodeSocketConsume(socket,(bytes:number[]):void=>{
  // onParserExecute.
  call(socket,'_unrefTimer',[])
  executed(r,c,feed(c,bytes),bytes)
 })
 jsSet(socket,'_paused',jsBoolean(false))
}
/** parserOnIncoming: 2 for an upgrade, which takes the connection over. */
function onIncoming(c:Connection,request:JsValue,keepAlive:boolean):number {
 const r=realm(),server=c.server,socket=c.socket,state=stateOf(server)
 if(c.keepAliveSet){const timeout=jsGet(server,'timeout');call(socket,'setTimeout',[jsTruthy(timeout)?timeout:jsNumber(0)]);c.keepAliveSet=false}
 if(truthy(request,'upgrade')){
  const method=jsGet(request,'method')
  const upgrade=(method.kind==='string'&&method.value==='CONNECT')||jsTruthy(call(server,'shouldUpgradeCallback',[request]))
  jsSet(request,'upgrade',jsBoolean(upgrade))
  if(upgrade)return 2
 }
 c.requests.push(request)
 const mark=numberOf(jsGet(socket,'writableHighWaterMark'))
 if(!truthy(socket,'_paused')&&(jsNodeWritableNeedDrain(socket)||c.outgoingData>=mark)){
  // Pipelined requests wait while the client does not read its answers.
  jsSet(socket,'_paused',jsBoolean(true))
  call(socket,'pause',[])
 }
 const options=jsObjectNew()
 jsSet(options,'highWaterMark',jsNumber(mark));jsSet(options,'rejectNonStandardBodyWrites',jsGet(server,'rejectNonStandardBodyWrites'))
 const response=jsConstruct(state.response,[request,options])
 jsSet(response,'_keepAliveTimeout',jsGet(server,'keepAliveTimeout'))
 jsSet(response,'_maxRequestsPerSocket',jsGet(server,'maxRequestsPerSocket'))
 jsSet(response,'_onPendingData',bound('updateOutgoingData',1,(args:JsValue[]):void=>{c.outgoingData+=numberOf(jsArg(args,0));drain(c)}))
 jsSet(response,'shouldKeepAlive',jsBoolean(keepAlive))
 if(truthy(socket,'_httpMessage'))c.responses.push(response)
 else call(response,'assignSocket',[socket])
 on(response,'finish',bound('resOnFinish',0,(args:JsValue[]):void=>responseFinished(r,c,request,response)))
 if(truthy(server,'maxRequestsPerSocket')){boundary('maxRequestsPerSocket');return 0}
 if(numberOf(jsGet(request,'httpVersionMajor'))===1&&numberOf(jsGet(request,'httpVersionMinor'))===1){
  const headers=jsGet(request,'headers')
  if(truthy(server,'requireHostHeader')&&jsGet(headers,'host').kind==='undefined'){
   call(response,'writeHead',[jsNumber(400),jsArrayNew([jsString('Connection'),jsString('close')])])
   call(response,'end',[])
   return 0
  }
  const expect=jsGet(headers,'expect')
  if(expect.kind!=='undefined'){
   if(jsHttpHasWord(jsToString(expect),'100-continue')){
    jsSet(response,'_expect_continue',jsBoolean(true))
    if(jsHttpListeners(server,'checkContinue')>0)emit(server,'checkContinue',[request,response])
    else{call(response,'writeContinue',[]);emit(server,'request',[request,response])}
   }else if(jsHttpListeners(server,'checkExpectation')>0)emit(server,'checkExpectation',[request,response])
   else{call(response,'writeHead',[jsNumber(417)]);call(response,'end',[])}
   return 0
  }
 }
 emit(server,'request',[request,response])
 return 0
}
/** clearIncoming: the parser lets the request go once its body was read. */
function clearIncoming(r:ServerRealm,request:JsValue):void {
 const socket=jsGet(request,'socket')
 if(!jsTruthy(socket))return
 const found=connectionOf(socket)
 if(found.length===0||!same(found[0].incoming,request))return
 if(truthy(request,'readableEnded'))found[0].incoming=jsNull()
 else on(request,'end',r.clearIncoming)
}
function finite(value:JsValue,otherwise:number):number {
 const n=numberOf(value)
 return n===n&&n!==1/0&&n>=0?n:otherwise
}
/** resOnFinish: release the request and connection, or start the next answer. */
function responseFinished(r:ServerRealm,c:Connection,request:JsValue,response:JsValue):void {
 const socket=c.socket,rest:JsValue[]=[]
 for(let i=1;i<c.requests.length;i++)rest.push(c.requests[i])
 c.requests=rest
 // If the user never read the body, discard it so the next request can be parsed.
 if(!truthy(request,'_consuming')&&!jsNodeReadableState(request).resumeScheduled)call(request,'_dump',[])
 call(response,'detachSocket',[socket])
 clearIncoming(r,request)
 jsNodeNextTick(():void=>jsHttpEmitClose(response))
 if(truthy(response,'_last')){call(socket,jsTypeof(jsGet(socket,'destroySoon'))==='function'?'destroySoon':'end',[]);return}
 if(c.responses.length===0){
  const keep=finite(jsGet(c.server,'keepAliveTimeout'),0),extra=finite(jsGet(c.server,'keepAliveTimeoutBuffer'),1000)
  // A timer fires in advance of the announced time by at most its buffer.
  if(keep>0&&jsTypeof(jsGet(socket,'setTimeout'))==='function'){call(socket,'setTimeout',[jsNumber(keep+extra)]);c.keepAliveSet=true}
  return
 }
 const next=c.responses[0],later:JsValue[]=[]
 for(let i=1;i<c.responses.length;i++)later.push(c.responses[i])
 c.responses=later
 call(next,'assignSocket',[socket])
}

// --- Server ---
function timeoutOption(self:JsValue,options:JsValue,name:string,otherwise:number):void {
 const value=jsGet(options,name)
 if(value.kind!=='undefined')jsNodeValidateInteger(value,name,0,9007199254740991)
 jsSet(self,name,value.kind==='undefined'?jsNumber(otherwise):value)
}
function booleanOption(options:JsValue,name:string):JsValue {
 const value=jsGet(options,name)
 if(value.kind!=='undefined'&&value.kind!=='boolean')
  return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "options.'+name+'" property must be of type boolean. Received '+jsNodeReceived(value)))
 return value
}
const absentOptions:string[]=['optimizeEmptyRequests','insecureHTTPParser','httpValidation','uniqueHeaders','rejectNonStandardBodyWrites']
function constructServer(r:ServerRealm,self:JsValue,optionsValue:JsValue,listenerValue:JsValue):JsValue {
 let options=optionsValue,listener=listenerValue
 if(jsTypeof(options)==='function'){listener=options;options=jsObjectNew()}
 else if(nullish(options))options=jsObjectNew()
 else if(options.kind!=='object')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "options" argument must be of type object. Received '+jsNodeReceived(options)))
 for(let i=0;i<absentOptions.length;i++)if(jsTruthy(jsGet(options,absentOptions[i])))return boundary('createServer option '+absentOptions[i])
 const incoming=jsGet(options,'IncomingMessage'),response=jsGet(options,'ServerResponse'),join=booleanOption(options,'joinDuplicateHeaders')
 const state:ServerState={connections:[],timer:jsUndefined(),incoming:jsTruthy(incoming)?incoming:jsHttpMessageClass('IncomingMessage'),response:jsTruthy(response)?response:jsHttpMessageClass('ServerResponse'),joinHeaders:jsTruthy(join)}
 if(self.kind==='object')weakMapSetIntrinsic(servers,self.value,state)
 const size=jsGet(options,'maxHeaderSize')
 if(size.kind!=='undefined')jsNodeValidateInteger(size,'maxHeaderSize',0,9007199254740991)
 jsSet(self,'maxHeaderSize',size)
 jsSet(self,'insecureHTTPParser',jsGet(options,'insecureHTTPParser'));jsSet(self,'httpValidation',jsUndefined())
 timeoutOption(self,options,'requestTimeout',300000)
 const request=numberOf(jsGet(self,'requestTimeout'))
 timeoutOption(self,options,'headersTimeout',request<60000?request:60000)
 if(request>0&&numberOf(jsGet(self,'headersTimeout'))>request)return boundary('headersTimeout over requestTimeout (ERR_OUT_OF_RANGE)')
 timeoutOption(self,options,'keepAliveTimeout',5000)
 timeoutOption(self,options,'keepAliveTimeoutBuffer',1000)
 timeoutOption(self,options,'connectionsCheckingInterval',30000)
 const host=booleanOption(options,'requireHostHeader')
 jsSet(self,'requireHostHeader',host.kind==='undefined'?jsBoolean(true):host)
 jsSet(self,'joinDuplicateHeaders',join)
 jsSet(self,'rejectNonStandardBodyWrites',jsBoolean(false))
 const upgrade=jsGet(options,'shouldUpgradeCallback')
 if(upgrade.kind!=='undefined'&&jsTypeof(upgrade)!=='function')
  return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "options.shouldUpgradeCallback" property must be of type function. Received '+jsNodeReceived(upgrade)))
 jsSet(self,'shouldUpgradeCallback',upgrade.kind==='undefined'?jsFunctionWithArity('',0,(me:JsValue,args:JsValue[]):JsValue=>jsBoolean(jsHttpListeners(me,'upgrade')>0)):upgrade)
 const net=jsObjectNew(),delay=jsGet(options,'noDelay')
 jsSet(net,'allowHalfOpen',jsBoolean(true));jsSet(net,'noDelay',nullish(delay)?jsBoolean(true):delay)
 jsSet(net,'keepAlive',jsGet(options,'keepAlive'));jsSet(net,'keepAliveInitialDelay',jsGet(options,'keepAliveInitialDelay'));jsSet(net,'highWaterMark',jsGet(options,'highWaterMark'))
 jsNetServerConstruct(self,net,jsUndefined())
 if(jsTruthy(listener))on(self,'request',listener)
 jsSet(self,'httpAllowHalfOpen',jsBoolean(false))
 on(self,'connection',jsFunctionWithArity('connectionListener',1,(me:JsValue,args:JsValue[]):JsValue=>{connection(r,me,jsArg(args,0));return jsUndefined()}))
 on(self,'listening',jsFunctionWithArity('setupConnectionsTracking',0,(me:JsValue,args:JsValue[]):JsValue=>{
  const tracked=stateOf(me)
  if(jsTruthy(tracked.timer))setTimer('clearInterval',[tracked.timer])
  tracked.timer=setTimer('setInterval',[bound('checkConnections',0,(values:JsValue[]):void=>checkConnections(r,me)),jsGet(me,'connectionsCheckingInterval')])
  call(tracked.timer,'unref',[])
  return jsUndefined()
 }))
 jsSet(self,'timeout',jsNumber(0));jsSet(self,'maxHeadersCount',jsNull());jsSet(self,'maxRequestsPerSocket',jsNumber(0))
 return jsUndefined()
}
/** Close connections whose headers or whole request take too long (slow clients). */
function checkConnections(r:ServerRealm,server:JsValue):void {
 const headers=finite(jsGet(server,'headersTimeout'),0),request=finite(jsGet(server,'requestTimeout'),0)
 if(headers===0&&request===0)return
 const now=hostElapsedMilliseconds()+1,all=stateOf(server).connections
 for(let i=0;i<all.length;i++){
  const c=all[i]
  if(c.started===0)continue
  if((!c.headersDone&&headers>0&&now-c.started>headers)||(request>0&&now-c.started>request))
   socketError(r,c.socket,jsNodeError(jsErrorClass(),'ERR_HTTP_REQUEST_TIMEOUT','Request timeout'))
 }
}
function closeIdle(server:JsValue):void {
 const all=stateOf(server).connections
 for(let i=0;i<all.length;i++){
  if(all[i].started!==0)continue
  const message=jsGet(all[i].socket,'_httpMessage')
  if(jsTruthy(message)&&!truthy(message,'finished'))continue
  call(all[i].socket,'destroy',[])
 }
}
function member(key:string,self:JsValue,args:JsValue[]):JsValue {
 if(key==='close'){
  // httpServerPreClose.
  call(self,'closeIdleConnections',[])
  const state=stateOf(self)
  if(jsTruthy(state.timer))setTimer('clearInterval',[state.timer])
  jsNetServerClose(self,jsArg(args,0))
  return self
 }
 if(key==='closeAllConnections'){
  const all=stateOf(self).connections
  for(let i=0;i<all.length;i++)call(all[i].socket,'destroy',[])
  return jsUndefined()
 }
 if(key==='closeIdleConnections'){closeIdle(self);return jsUndefined()}
 if(key==='setTimeout'){
  jsSet(self,'timeout',jsArg(args,0))
  if(jsTruthy(jsArg(args,1)))on(self,'timeout',jsArg(args,1))
  return self
 }
 if(key==='@@for nodejs.rejection'){
  const event=jsArg(args,1)
  if(event.kind!=='string'||event.value!=='request')return boundary('captureRejections for this event')
  const response=jsArg(args,3)
  if(truthy(response,'headersSent')||truthy(response,'writableEnded')){call(response,'destroy',[]);return jsUndefined()}
  return boundary('captureRejections 500 response')
 }
 return boundary('Server.prototype.'+key)
}
function realm():ServerRealm {
 if(realms.length>0)return realms[0]
 const r:ServerRealm={server:jsUndefined(),onError:jsUndefined(),onTimeout:jsUndefined(),onResume:jsUndefined(),onPause:jsUndefined(),clearIncoming:jsUndefined(),
  noop:jsFunctionWithArity('noop',0,(self:JsValue,args:JsValue[]):JsValue=>jsUndefined()),
  encoding:jsFunctionWithArity('socketSetEncoding',0,(self:JsValue,args:JsValue[]):JsValue=>jsThrow(jsNodeError(jsErrorClass(),'ERR_HTTP_SOCKET_ENCODING','Changing the socket encoding is not allowed per RFC7230 Section 3.')))}
 realms.push(r)
 r.onError=jsFunctionWithArity('socketOnError',1,(self:JsValue,args:JsValue[]):JsValue=>{socketError(r,self,jsArg(args,0));return jsUndefined()})
 r.onTimeout=jsFunctionWithArity('socketOnTimeout',0,(self:JsValue,args:JsValue[]):JsValue=>{
  const found=connectionOf(self),message=jsGet(self,'_httpMessage')
  let handled=false
  if(found.length>0&&jsTruthy(found[0].incoming)&&!truthy(found[0].incoming,'complete')&&emit(found[0].incoming,'timeout',[self]))handled=true
  if(jsTruthy(message)&&emit(message,'timeout',[self]))handled=true
  if(emit(jsGet(self,'server'),'timeout',[self]))handled=true
  if(!handled)call(self,'destroy',[])
  return jsUndefined()
 })
 r.onResume=jsFunctionWithArity('onSocketResume',0,(self:JsValue,args:JsValue[]):JsValue=>{
  // It may seem that the socket is resumed, but the pipelined answers still wait.
  if(truthy(self,'_paused')){call(self,'pause',[]);return jsUndefined()}
  if(jsNodeSocketHasHandle(self))jsNodeSocketReading(self,true)
  return jsUndefined()
 })
 r.onPause=jsFunctionWithArity('onSocketPause',0,(self:JsValue,args:JsValue[]):JsValue=>{jsNodeSocketReading(self,false);return jsUndefined()})
 r.clearIncoming=jsFunctionWithArity('clearIncoming',1,(self:JsValue,args:JsValue[]):JsValue=>{clearIncoming(r,self);return jsUndefined()})
 r.server=jsHttpClass(nodeHttpServerCallable,jsNetServerClass(),(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
  if(!jsInstanceOf(self,r.server))return jsConstruct(r.server,[jsArg(args,0),jsArg(args,1)])
  return constructServer(r,self,jsArg(args,0),jsArg(args,1))
 })
 jsHttpInstall(jsGet(r.server,'prototype'),nodeHttpServerMembers(),member,(key:string,self:JsValue):JsValue=>boundary('getter '+key),(key:string,self:JsValue,value:JsValue):void=>{boundary('setter '+key)})
 return r
}
export function jsHttpServerClass():JsValue {return realm().server}
export function jsHttpCreateServer():JsValue {
 const m=nodeHttpCreateServerCallable
 return jsSourceCallable(m.name,m.length,m.text,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsConstruct(realm().server,[jsArg(args,0),jsArg(args,1)]))
}
