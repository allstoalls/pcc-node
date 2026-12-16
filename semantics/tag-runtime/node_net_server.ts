'use t2 static'
// net.Server for Electron 44.7.0 run as Node 24.21.0, following lib/net.js over a native
// listener: listen(port[, host][, backlog][, cb]) and listen(options[, cb]) on a numeric
// address, address(), connection counting, close(), ref/unref and getConnections().
// Each accepted connection becomes a net.Socket. Host names other than a numeric
// address, pipes, descriptors, handles, cluster workers, block lists, AbortSignal,
// pauseOnConnect, server-wide keep-alive and Symbol.asyncDispose keep named boundaries.
import {type JsValue,type JsObject,jsUndefined,jsNull,jsString,jsNumber,jsBoolean,jsFault,jsThrow,jsGet,jsSet,jsTypeof,jsTruthy,jsObjectNew,jsFunctionWithArity,jsSourceCallable,
 jsHostObject,jsCallSource,jsConstruct,jsInstanceOf,jsErrorNew,jsErrorClass,jsTypeErrorClass,jsRangeErrorClass,jsArg,defineData,jsArrayNew,jsToString,jsToNumber} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {jsNodeNextTick} from './node_ticks.ts'
import {jsInstallNodeSession} from './node_session.ts'
import {utf8Encode} from './utf8.ts'
import {hostTcpListen,hostTcpAccept} from './host_tcp.ts'
import {type JsTcpHandle,jsOwnNativeTcp,jsTcpReadStart,jsTcpClose,jsTcpRef} from './node_tcp_tasks.ts'
import {jsNodeErrnoException,jsNodeUvErrno} from './node_child_process.ts'
import {jsNodeTcpSocket,jsNodeSocketNoDelay,jsNodeSocketAddress} from './node_net_socket.ts'
import {jsElectronNodeEmitter} from './electron_node_events.ts'
import {jsHttpCall,jsHttpClass,jsHttpInstall} from './node_http_message.ts'
import {nodeNetServerCallable,nodeNetCreateServerCallable,nodeNetServerMembers} from './node_http_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V
declare function utf16UnitsIntrinsic(text:string):number[]

// The TCP handle object (_handle) and its native listener.
interface ServerHandle {tcp:JsTcpHandle[]}
const handles=weakMapNewIntrinsic<JsObject,ServerHandle>()
const classes:JsValue[]=[]
function boundary(message:string):JsValue {return jsFault('t2p: node:net Server '+message+' is not translated yet')}
function nullish(value:JsValue):boolean {return value.kind==='undefined'||value.kind==='null'}
function nativeOf(server:JsValue):JsTcpHandle[] {
 const handle=jsGet(server,'_handle')
 if(handle.kind!=='object'||!weakMapHasIntrinsic(handles,handle.value))return []
 return weakMapGetIntrinsic(handles,handle.value,{tcp:[]}).tcp
}
function emit(server:JsValue,args:JsValue[]):void {jsHttpCall(server,'emit',args)}
/** Digits, dots and colons: an address the native listener takes as it is. */
function numeric(host:string):boolean {
 const units=utf16UnitsIntrinsic(host)
 let dots=0,colon=false,word=false
 for(let i=0;i<units.length;i++){
  if(units[i]===46)dots++
  else if(units[i]===58)colon=true
  else if(units[i]<48||units[i]>57)word=true
 }
 return colon||(dots===3&&!word)
}
export function jsNetServerConstruct(self:JsValue,optionsValue:JsValue,listenerValue:JsValue):JsValue {
 // Listening, errors and 'close' are announced by later ticks of the Node loop.
 jsInstallNodeSession()
 let options=optionsValue,listener=listenerValue
 jsCallSource(jsElectronNodeEmitter().value,self,[],'EventEmitter',true)
 if(jsTypeof(options)==='function'){listener=options;options=jsObjectNew()}
 else if(nullish(options))options=jsObjectNew()
 else if(options.kind!=='object')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "options" argument must be of type object. Received '+jsNodeReceived(options)))
 if(jsTypeof(listener)==='function')jsHttpCall(self,'on',[jsString('connection'),listener])
 if(jsTruthy(jsGet(options,'blockList'))||jsTruthy(jsGet(options,'pauseOnConnect'))||jsTruthy(jsGet(options,'keepAlive')))return boundary('option blockList, pauseOnConnect or keepAlive')
 const mark=jsGet(options,'highWaterMark')
 if(!nullish(mark)&&!(mark.kind==='number'&&mark.value===65536))return boundary('option highWaterMark')
 jsSet(self,'_connections',jsNumber(0))
 jsSet(self,'_handle',jsNull());jsSet(self,'_usingWorkers',jsBoolean(false));jsSet(self,'_workers',jsArrayNew([]))
 jsSet(self,'_unref',jsBoolean(false));jsSet(self,'_listeningId',jsNumber(1))
 jsSet(self,'allowHalfOpen',jsBoolean(jsTruthy(jsGet(options,'allowHalfOpen'))))
 jsSet(self,'pauseOnConnect',jsBoolean(false));jsSet(self,'noDelay',jsBoolean(jsTruthy(jsGet(options,'noDelay'))))
 jsSet(self,'keepAlive',jsBoolean(false));jsSet(self,'keepAliveInitialDelay',jsNumber(0))
 jsSet(self,'highWaterMark',jsNumber(65536))
 return jsUndefined()
}
function count(server:JsValue):number {const value=jsGet(server,'_connections');return value.kind==='number'?value.value:0}
/** onconnection for one accepted native stream. */
function accept(server:JsValue):void {
 const native=nativeOf(server)
 if(native.length===0)return
 const reply=hostTcpAccept(native[0].key)
 if(reply.stage==='pending')return
 if(reply.code!==''){emit(server,[jsString('error'),jsNodeErrnoException(reply.code,'accept')]);return}
 const limit=jsGet(server,'maxConnections')
 if(!nullish(limit)&&count(server)>=jsToNumber(limit)){boundary('maxConnections (the drop event)');return}
 const socket=jsNodeTcpSocket(reply.count,jsTruthy(jsGet(server,'allowHalfOpen')))
 // The native accept already set TCP_NODELAY, which only these sockets ask for.
 if(jsTruthy(jsGet(server,'noDelay')))jsNodeSocketNoDelay(socket)
 jsSet(server,'_connections',jsNumber(count(server)+1))
 jsSet(socket,'server',server)
 jsSet(socket,'_server',server)
 emit(server,[jsString('connection'),socket])
}
const addressTexts:string[][]=[['EADDRINUSE','address already in use'],['EADDRNOTAVAIL','address not available'],['EACCES','permission denied'],['EINVAL','invalid argument'],['EMFILE','too many open files']]
/** UVExceptionWithHostPort(err, 'listen', address, port). */
function listenError(code:string,address:string,port:number):JsValue {
 let text=''
 for(let i=0;i<addressTexts.length;i++)if(addressTexts[i][0]===code)text=addressTexts[i][1]
 if(text==='')return boundary('listen failure '+code)
 const error=jsErrorNew(jsErrorClass(),'listen '+code+': '+text+' '+address+(port>0?':'+jsToString(jsNumber(port)):''))
 if(error.kind!=='object')return error
 defineData(error.value,'code',jsString(code),true,true,true)
 defineData(error.value,'errno',jsNumber(jsNodeUvErrno(code)),true,true,true)
 defineData(error.value,'syscall',jsString('listen'),true,true,true)
 defineData(error.value,'address',jsString(address),true,true,true)
 if(port>0)defineData(error.value,'port',jsNumber(port),true,true,true)
 return error
}
/** setupListenHandle. */
function open(server:JsValue,address:string,port:number,any:boolean):void {
 let reply=hostTcpListen(port,utf8Encode(address))
 // Without a host, IPv6's unspecified address comes first and IPv4's is the fallback.
 if(any&&reply.code!=='')reply=hostTcpListen(port,utf8Encode('0.0.0.0'))
 if(reply.stage==='unsupported'){boundary('listen on this target');return}
 if(reply.code!==''){
  const error=listenError(reply.code,any?'0.0.0.0':address,port)
  jsSet(server,'_handle',jsNull())
  jsNodeNextTick(():void=>emit(server,[jsString('error'),error]))
  return
 }
 const handle=jsHostObject(jsNull(),'TCP',[],false),state:ServerHandle={tcp:[]}
 if(handle.kind==='object')weakMapSetIntrinsic(handles,handle.value,state)
 state.tcp.push(jsOwnNativeTcp(reply.count,server,():void=>accept(server)))
 jsSet(server,'_handle',handle)
 jsTcpReadStart(state.tcp[0])
 jsSet(server,'_connectionKey',jsString((any?'6':address.length>0&&numericSix(address)?'6':'4')+':'+(any?'null':address)+':'+jsToString(jsNumber(port))))
 if(jsTruthy(jsGet(server,'_unref')))jsHttpCall(server,'unref',[])
 // emitListeningNT: ensure the handle was not closed meanwhile.
 jsNodeNextTick(():void=>{if(jsTruthy(jsGet(server,'_handle')))emit(server,[jsString('listening')])})
}
function numericSix(address:string):boolean {
 const units=utf16UnitsIntrinsic(address)
 for(let i=0;i<units.length;i++)if(units[i]===58)return true
 return false
}
function listen(server:JsValue,args:JsValue[]):JsValue {
 let options:JsValue=jsObjectNew(),callback:JsValue=jsUndefined()
 const first=jsArg(args,0)
 if(args.length>0&&jsTypeof(args[args.length-1])==='function')callback=args[args.length-1]
 if(first.kind==='object'&&jsTypeof(first)!=='function')options=first
 else if(first.kind==='string'&&jsToNumber(first)!==jsToNumber(first))return boundary('listen on a pipe path')
 else{
  if(jsTypeof(first)!=='function')jsSet(options,'port',first)
  const host=jsArg(args,1)
  if(host.kind==='string')jsSet(options,'host',host)
 }
 if(jsTruthy(jsGet(server,'_handle')))return jsThrow(jsNodeError(jsErrorClass(),'ERR_SERVER_ALREADY_LISTEN','Listen method has been called more than once without closing.'))
 if(jsTruthy(callback))jsHttpCall(server,'once',[jsString('listening'),callback])
 if(jsTruthy(jsGet(options,'_handle'))||jsTruthy(jsGet(options,'handle'))||!nullish(jsGet(options,'fd')))return boundary('listen on a handle or descriptor')
 if(jsTruthy(jsGet(options,'signal')))return boundary('listen with a signal')
 const portValue=jsGet(options,'port')
 if(portValue.kind==='undefined'&&jsTruthy(jsGet(options,'path')))return boundary('listen on a pipe path')
 let port=0
 if(!nullish(portValue)){
  if(portValue.kind!=='number'&&portValue.kind!=='string')return boundary('listen port of this type')
  port=jsToNumber(portValue)
  if(!(port>=0&&port<=65535&&port%1===0))
   return jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_SOCKET_BAD_PORT','options.port should be >= 0 and < 65536. Received '+jsNodeReceived(portValue)+'.'))
 }
 const host=jsGet(options,'host')
 if(!jsTruthy(host)){open(server,'::',port,true);return server}
 const address=jsToString(host)
 if(!numeric(address))return boundary('listen on the host name "'+address+'" (dns.lookup)')
 // lookupAndListen: dns.lookup reports a numeric address on the next tick.
 const id=jsGet(server,'_listeningId')
 jsNodeNextTick(():void=>{
  const now=jsGet(server,'_listeningId')
  if(now.kind==='number'&&id.kind==='number'&&now.value===id.value)open(server,address,port,false)
 })
 return server
}
export function jsNetServerClose(server:JsValue,callback:JsValue):void {
 const id=jsGet(server,'_listeningId'),native=nativeOf(server),open=jsTruthy(jsGet(server,'_handle'))
 jsSet(server,'_listeningId',jsNumber(id.kind==='number'?id.value+1:0/0))
 if(jsTypeof(callback)==='function'){
  if(!open)jsHttpCall(server,'once',[jsString('close'),jsFunctionWithArity('close',0,(self:JsValue,args:JsValue[]):JsValue=>
   jsCallSource(callback,jsUndefined(),[jsNodeError(jsErrorClass(),'ERR_SERVER_NOT_RUNNING','Server is not running.')],'cb',true))])
  else jsHttpCall(server,'once',[jsString('close'),callback])
 }
 if(open){
  if(native.length>0)jsTcpClose(native[0],():void=>{})
  jsSet(server,'_handle',jsNull())
 }
 jsHttpCall(server,'_emitCloseIfDrained',[])
}
function member(key:string,self:JsValue,args:JsValue[]):JsValue {
 if(key==='listen')return listen(self,args)
 if(key==='address'){
  const native=nativeOf(self)
  return native.length===0?jsNull():jsNodeSocketAddress(native[0].key,false)
 }
 if(key==='close'){jsNetServerClose(self,jsArg(args,0));return self}
 if(key==='_emitCloseIfDrained'){
  if(jsTruthy(jsGet(self,'_handle'))||jsTruthy(jsGet(self,'_connections')))return jsUndefined()
  jsNodeNextTick(():void=>emit(self,[jsString('close')]))
  return jsUndefined()
 }
 if(key==='getConnections'){
  const callback=jsArg(args,0),total=jsGet(self,'_connections')
  jsNodeNextTick(():void=>{jsCallSource(callback,jsUndefined(),[jsNull(),total],'cb',true)})
  return self
 }
 if(key==='ref'||key==='unref'){
  jsSet(self,'_unref',jsBoolean(key==='unref'))
  const native=nativeOf(self)
  if(native.length>0)jsTcpRef(native[0],key==='ref')
  return self
 }
 if(key==='@@for nodejs.rejection'){
  // captureRejections: an async 'connection' listener destroys its socket.
  const event=jsArg(args,1)
  if(event.kind==='string'&&event.value==='connection')jsHttpCall(jsArg(args,2),'destroy',[jsArg(args,0)])
  else emit(self,[jsString('error'),jsArg(args,0)])
  return jsUndefined()
 }
 return boundary('.prototype.'+key)
}
export function jsNetServerClass():JsValue {
 if(classes.length>0)return classes[0]
 const made=jsHttpClass(nodeNetServerCallable,jsElectronNodeEmitter().value,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
  if(!jsInstanceOf(self,classes[0]))return jsConstruct(classes[0],[jsArg(args,0),jsArg(args,1)])
  return jsNetServerConstruct(self,jsArg(args,0),jsArg(args,1))
 })
 classes.push(made)
 jsHttpInstall(jsGet(made,'prototype'),nodeNetServerMembers(),member,(key:string,self:JsValue):JsValue=>key==='listening'?jsBoolean(jsTruthy(jsGet(self,'_handle'))):boundary('getter '+key),
  (key:string,self:JsValue,value:JsValue):void=>{boundary('setter '+key)})
 return made
}
export function jsNetCreateServer():JsValue {
 const m=nodeNetCreateServerCallable
 return jsSourceCallable(m.name,m.length,m.text,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsConstruct(jsNetServerClass(),[jsArg(args,0),jsArg(args,1)]))
}
