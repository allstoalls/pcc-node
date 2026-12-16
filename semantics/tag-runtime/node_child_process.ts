'use t2 static'
// node:child_process spawn and ChildProcess, as Node 24.21's lib/child_process.js,
// internal/child_process.js and internal/child_process/serialization.js define them
// under Electron 44.7.0 run as Node. spawn normalizes its arguments into a
// null-prototype options object (the inherited environment is the execution's
// logical process environment), then ChildProcess.prototype.spawn starts the
// owned native child: stdio ['ignore', 'pipe', 'pipe'] with an optional 'ipc'
// entry at fd 3 (libuv's socketpair, NODE_CHANNEL_FD=3) and an absolute file.
// Native events reach the caller thread as libuv callbacks do: pipe bytes and
// EOF through net.Socket's onStreamRead (node_net_socket.ts), exit through the
// Process handle's onexit, channel bytes through setupChannel's JSON-line
// onread, and queued channel writes through their completion. 'close' counts
// the stdio sockets and the channel as maybeClose does, so a parent
// disconnect() leaves 'close' unemitted as in Node. Spawn failures that Node
// reports asynchronously (EACCES, EAGAIN, EMFILE, ENFILE, ENOENT) emit 'error'
// on the next tick; the pipes and channel libuv opened for that child read EOF
// in the next turn. kill() signals SIGTERM or SIGKILL; a child that has exited
// but whose exit has not been delivered is a zombie, which accepts the signal.
// Other stdio shapes, PATH lookup, shell, argv0, detached, uid/gid, timeout,
// AbortSignal, advanced serialization, handle passing, other signals, unref and
// the parent Control's ref counting keep named boundaries. A process started with
// NODE_CHANNEL_FD adopts that descriptor as its own channel (jsNodeForkChild).
import {type JsValue,type JsObject,jsUndefined,jsNull,jsString,jsNumber,jsBoolean,jsFault,jsThrow,jsGet,jsSet,jsGetKey,jsSetKey,jsTypeof,jsTruthy,
 jsObjectNew,jsSourceCallable,jsFunctionWithArity,jsHostObject,newObject,jsObjectValue,defineData,defineDataKey,defineAccessorKey,jsCallSource,
 jsWellKnownSymbol,jsSymbolDescribed,jsErrorNew,jsErrorClass,jsTypeErrorClass,jsArg,jsIsArray,jsArrayNew,jsArrayLength,jsRegisteredSymbol,jsGetIndex,jsToString,
 jsForInStart,jsForInNext,jsForInValue,jsCopyDataProperties,jsHasOwnProperty,jsAdmitSymbolKeys} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {jsNodeNextTick} from './node_ticks.ts'
import {jsJsonStringify,jsJsonParse} from './json.ts'
import {type Utf8Decoder,utf8Decoder,utf8Decode,utf8Encode} from './utf8.ts'
import {type JsNode24Emitter} from './node24_events.ts'
import {jsElectronNodeEmitter} from './electron_node_events.ts'
import {type HostChildEvent,type HostChildStart,hostChildStart,hostChildStartChannel,hostChildChannelWrite,hostChildChannelClose} from './host_child.ts'
import {type JsOwnedChild,jsOwnNativeChild,jsOwnedChildSignal} from './node_child_tasks.ts'
import {jsNodeTaskSource,jsNodeTaskStart,jsNodeTaskPost,jsNodeTaskRef,jsNodeTaskClose} from './node_tasks.ts'
import {jsNodeChildPipeSocket,jsNodeChildPipeData,jsNodeChildPipeEnd} from './node_net_socket.ts'
import {type JsTcpHandle,jsOwnNativeTcp,jsTcpReadStart,jsTcpReceive,jsTcpWrite,jsTcpRef,jsTcpClose} from './node_tcp_tasks.ts'
import {hostTcpAdopt} from './host_tcp.ts'
import {hostProcessEnvironment,hostProcessEnvironmentNames,hostProcessWorkingDirectory,hostProcessPlatform} from './host_process.ts'
import {type NodeChildMember,nodeSpawnCallable,nodeChildProcessCallable,nodeChildControlCallable,nodeChildProcessMembers,nodeChildControlMembers,nodeChildChannelTexts,nodeChildProcessFunctions} from './node_child_process_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V
declare function utf16UnitsIntrinsic(text:string):number[]
declare function utf16StringIntrinsic(units:number[],low:number,high:number):string

// The IPC Pipe handle: setupChannel's JSON decoder, the writes queued behind the
// kernel (writeQueueSize) and their completion callbacks, in order.
interface ChannelState {owned:JsOwnedChild[];open:boolean;buffering:boolean;json:string;decoder:Utf8Decoder;sizes:number[];callbacks:JsValue[];queueSize:number;pending:JsValue[];target:JsValue;control:JsValue;
 // The child's own end of the channel: an adopted descriptor, the messages behind
 // its pending write, and the Control's reference count.
 stream:JsTcpHandle[];outbox:number[][];refs:number;explicitRef:boolean}
// The Process handle: its owned native child, until onexit closes it.
interface ProcessState {owned:JsOwnedChild[];open:boolean;stdout:JsValue;stderr:JsValue;channel:ChannelState[]}
const processes=weakMapNewIntrinsic<JsObject,ProcessState>()
const channels=weakMapNewIntrinsic<JsObject,ChannelState>()
const controls=weakMapNewIntrinsic<JsObject,ChannelState>()
const noProcess:ProcessState={owned:[],open:false,stdout:jsUndefined(),stderr:jsUndefined(),channel:[]}
const noChannel:ChannelState={owned:[],open:false,buffering:false,json:'',decoder:utf8Decoder(),sizes:[],callbacks:[],queueSize:0,pending:[],target:jsUndefined(),control:jsUndefined(),stream:[],outbox:[],refs:0,explicitRef:false}
interface ChildRealm {emitter:JsNode24Emitter;childProcess:JsValue;prototype:JsValue;control:JsValue;controlPrototype:JsValue;spawn:JsValue
 kChannelHandle:JsValue;kPendingMessages:JsValue;errnoPrototype:JsValue;spawnMember:JsValue}
const realms:ChildRealm[]=[]

function boundary(message:string):JsValue {return jsFault('t2p: node:child_process '+message+' is not translated yet')}
function emit(target:JsValue,args:JsValue[]):JsValue {return jsCallSource(jsGet(target,'emit'),target,args,'emit',true)}
function call(target:JsValue,key:string,args:JsValue[]):JsValue {return jsCallSource(jsGet(target,key),target,args,key,true)}

// --- platform tables: uv error numbers and os.constants.signals ---
interface Errno {code:string;darwin:number;linux:number}
const errnos:Errno[]=[{code:'EPERM',darwin:1,linux:1},{code:'ENOENT',darwin:2,linux:2},{code:'ESRCH',darwin:3,linux:3},{code:'EINTR',darwin:4,linux:4},
 {code:'EIO',darwin:5,linux:5},{code:'E2BIG',darwin:7,linux:7},{code:'ENOEXEC',darwin:8,linux:8},{code:'EBADF',darwin:9,linux:9},{code:'ENOMEM',darwin:12,linux:12},
 {code:'EACCES',darwin:13,linux:13},{code:'EFAULT',darwin:14,linux:14},{code:'ENOTDIR',darwin:20,linux:20},{code:'EISDIR',darwin:21,linux:21},
 {code:'EINVAL',darwin:22,linux:22},{code:'ENFILE',darwin:23,linux:23},{code:'EMFILE',darwin:24,linux:24},{code:'ETXTBSY',darwin:26,linux:26},
 {code:'EPIPE',darwin:32,linux:32},{code:'EAGAIN',darwin:35,linux:11},{code:'EADDRINUSE',darwin:48,linux:98},{code:'EADDRNOTAVAIL',darwin:49,linux:99},{code:'ETIMEDOUT',darwin:60,linux:110},{code:'ENOTSUP',darwin:45,linux:95},{code:'ECONNRESET',darwin:54,linux:104},
 {code:'ENOTCONN',darwin:57,linux:107},{code:'ELOOP',darwin:62,linux:40},{code:'ENAMETOOLONG',darwin:63,linux:36},{code:'ENOSYS',darwin:78,linux:38},
 {code:'ECANCELED',darwin:89,linux:125}]
interface Signal {name:string;number:number}
const darwinSignals:Signal[]=[{name:'SIGHUP',number:1},{name:'SIGINT',number:2},{name:'SIGQUIT',number:3},{name:'SIGILL',number:4},{name:'SIGTRAP',number:5},
 {name:'SIGABRT',number:6},{name:'SIGIOT',number:6},{name:'SIGBUS',number:10},{name:'SIGFPE',number:8},{name:'SIGKILL',number:9},{name:'SIGUSR1',number:30},
 {name:'SIGSEGV',number:11},{name:'SIGUSR2',number:31},{name:'SIGPIPE',number:13},{name:'SIGALRM',number:14},{name:'SIGTERM',number:15},{name:'SIGCHLD',number:20},
 {name:'SIGCONT',number:19},{name:'SIGSTOP',number:17},{name:'SIGTSTP',number:18},{name:'SIGTTIN',number:21},{name:'SIGTTOU',number:22},{name:'SIGURG',number:16},
 {name:'SIGXCPU',number:24},{name:'SIGXFSZ',number:25},{name:'SIGVTALRM',number:26},{name:'SIGPROF',number:27},{name:'SIGWINCH',number:28},{name:'SIGIO',number:23},
 {name:'SIGINFO',number:29},{name:'SIGSYS',number:12}]
const linuxSignals:Signal[]=[{name:'SIGHUP',number:1},{name:'SIGINT',number:2},{name:'SIGQUIT',number:3},{name:'SIGILL',number:4},{name:'SIGTRAP',number:5},
 {name:'SIGABRT',number:6},{name:'SIGIOT',number:6},{name:'SIGBUS',number:7},{name:'SIGFPE',number:8},{name:'SIGKILL',number:9},{name:'SIGUSR1',number:10},
 {name:'SIGSEGV',number:11},{name:'SIGUSR2',number:12},{name:'SIGPIPE',number:13},{name:'SIGALRM',number:14},{name:'SIGTERM',number:15},{name:'SIGCHLD',number:17},
 {name:'SIGSTKFLT',number:16},{name:'SIGCONT',number:18},{name:'SIGSTOP',number:19},{name:'SIGTSTP',number:20},{name:'SIGTTIN',number:21},{name:'SIGTTOU',number:22},
 {name:'SIGURG',number:23},{name:'SIGXCPU',number:24},{name:'SIGXFSZ',number:25},{name:'SIGVTALRM',number:26},{name:'SIGPROF',number:27},{name:'SIGWINCH',number:28},
 {name:'SIGIO',number:29},{name:'SIGPOLL',number:29},{name:'SIGPWR',number:30},{name:'SIGSYS',number:31}]
function linux():boolean {
 const platform=hostProcessPlatform()
 if(platform==='linux')return true
 if(platform!=='macos')jsFault('t2p: node:child_process needs the executing platform\'s signal and error numbers')
 return false
}
function signals():Signal[] {return linux()?linuxSignals:darwinSignals}
function uvErrno(code:string):number {
 for(let i=0;i<errnos.length;i++)if(errnos[i].code===code)return linux()?-errnos[i].linux:-errnos[i].darwin
 jsFault('t2p: native child error '+code+' is outside the selected Node error map')
 return 0
}
/** signo_string: the first name the switch lists for a signal number. */
function signalName(signo:number):string {
 const order=['SIGHUP','SIGINT','SIGQUIT','SIGILL','SIGTRAP','SIGABRT','SIGBUS','SIGFPE','SIGKILL','SIGUSR1','SIGSEGV','SIGUSR2','SIGPIPE','SIGALRM','SIGTERM',
  'SIGCHLD','SIGSTKFLT','SIGCONT','SIGSTOP','SIGTSTP','SIGTTIN','SIGTTOU','SIGURG','SIGXCPU','SIGXFSZ','SIGVTALRM','SIGPROF','SIGWINCH','SIGIO','SIGPWR','SIGINFO','SIGSYS']
 const table=signals()
 for(let i=0;i<order.length;i++)for(let j=0;j<table.length;j++)if(table[j].name===order[i]&&table[j].number===signo)return order[i]
 return ''
}
function upper(text:string):string {
 const units=utf16UnitsIntrinsic(text),out:number[]=[]
 for(let i=0;i<units.length;i++)out.push(units[i]>=97&&units[i]<=122?units[i]-32:units[i])
 return utf16StringIntrinsic(out,0,out.length)
}
/** convertToValidSignal: a known number, or a name looked up after toUpperCase. */
function validSignal(signal:JsValue):number {
 const table=signals()
 if(signal.kind==='number')for(let i=0;i<table.length;i++)if(table[i].number===signal.value)return signal.value
 if(signal.kind==='string'){const name=upper(signal.value);for(let i=0;i<table.length;i++)if(table[i].name===name)return table[i].number}
 jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_UNKNOWN_SIGNAL','Unknown signal: '+jsToString(signal)))
 return 0
}

// --- errors ---
function errnoException(r:ChildRealm,code:string,syscall:string):JsValue {
 const errno=uvErrno(code)
 const error=jsErrorNew(jsErrorClass(),syscall+' '+code)
 if(error.kind!=='object')return jsFault('t2p: ErrnoException storage unavailable')
 if(r.errnoPrototype.kind==='object')error.value.proto=r.errnoPrototype
 defineData(error.value,'errno',jsNumber(errno),true,true,true)
 defineData(error.value,'code',jsString(code),true,true,true)
 defineData(error.value,'syscall',jsString(syscall),true,true,true)
 return error
}
/** new ErrnoException(err, syscall) for a native stream's failure code. */
export function jsNodeErrnoException(code:string,syscall:string):JsValue {return errnoException(realm(),code,syscall)}
export function jsNodeUvErrno(code:string):number {return uvErrno(code)}
function invalidType(name:string,type:string,value:JsValue):JsValue {
 // A dotted name is a property.
 const units=utf16UnitsIntrinsic(name)
 let where='argument'
 for(let i=0;i<units.length;i++)if(units[i]===46)where='property'
 return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "${name}" ${where} must be ${type}. Received ${jsNodeReceived(value)}`))
}
function validateObject(value:JsValue,name:string):void {
 if(value.kind!=='object'||jsIsArray(value)||jsTypeof(value)==='function')invalidType(name,'of type object',value)
}
function hasNul(text:string):boolean {
 const units=utf16UnitsIntrinsic(text)
 for(let i=0;i<units.length;i++)if(units[i]===0)return true
 return false
}

// --- the Process handle and maybeClose ---
function processOf(handle:JsValue):ProcessState {
 if(handle.kind==='object'&&weakMapHasIntrinsic(processes,handle.value))return weakMapGetIntrinsic(processes,handle.value,noProcess)
 return noProcess
}
function maybeClose(subprocess:JsValue):void {
 const got=jsGet(subprocess,'_closesGot')
 const count=got.kind==='number'?got.value+1:0/0
 jsSet(subprocess,'_closesGot',jsNumber(count))
 const needed=jsGet(subprocess,'_closesNeeded')
 if(needed.kind==='number'&&count===needed.value)emit(subprocess,[jsString('close'),jsGet(subprocess,'exitCode'),jsGet(subprocess,'signalCode')])
}
/** flushStdio: resume every readable stdio stream nobody consumed. */
function flushStdio(subprocess:JsValue):void {
 const stdio=jsGet(subprocess,'stdio')
 if(stdio.kind==='undefined'||stdio.kind==='null')return
 const n=jsArrayLength(stdio)
 for(let i=0;i<n;i++){
  const stream=jsGetIndex(stdio,i)
  if(!jsTruthy(stream)||!jsTruthy(jsGet(stream,'readable')))continue
  call(stream,'resume',[])
 }
}
/** this._handle.onexit(exitCode, signalCode). */
function onexit(r:ChildRealm,self:JsValue,exitCode:number,signalCode:string,errorCode:string):void {
 if(signalCode!=='')jsSet(self,'signalCode',jsString(signalCode))
 else jsSet(self,'exitCode',jsNumber(exitCode))
 const stdin=jsGet(self,'stdin')
 if(jsTruthy(stdin))call(stdin,'destroy',[])
 const state=processOf(jsGet(self,'_handle'))
 state.open=false
 jsSet(self,'_handle',jsNull())
 if(exitCode<0){
  const file=jsGet(self,'spawnfile')
  const syscall=jsTruthy(file)?'spawn '+jsToString(file):'spawn'
  const err=errnoException(r,errorCode,syscall)
  if(jsTruthy(file))jsSet(err,'path',file)
  const args=jsGet(self,'spawnargs'),rest:JsValue[]=[]
  for(let i=1;i<jsArrayLength(args);i++)rest.push(jsGetIndex(args,i))
  jsSet(err,'spawnargs',jsArrayNew(rest))
  emit(self,[jsString('error'),err])
 }else emit(self,[jsString('exit'),jsGet(self,'exitCode'),jsGet(self,'signalCode')])
 jsNodeNextTick(():void=>flushStdio(self))
 maybeClose(self)
}

// --- setupChannel (JSON serialization) ---
function channelOf(handle:JsValue):ChannelState {
 if(handle.kind==='object'&&weakMapHasIntrinsic(channels,handle.value))return weakMapGetIntrinsic(channels,handle.value,noChannel)
 return noChannel
}
function channelClose(channel:ChannelState):void {
 if(!channel.open)return
 channel.open=false
 if(channel.owned.length>0&&channel.owned[0].key!==0)hostChildChannelClose(channel.owned[0].key)
 if(channel.stream.length>0){
  const behind=channel.outbox.length
  channel.outbox=[]
  jsTcpClose(channel.stream[0],():void=>{for(let i=0;i<behind;i++)channelWritten(channel)})
 }
}
interface ChannelWrite {code:string;queued:number}
/** pipe.writeUtf8String: an error code, or how many bytes stay behind the kernel. */
function channelWrite(channel:ChannelState,bytes:number[]):ChannelWrite {
 if(!channel.open)return {code:'EBADF',queued:0}
 if(channel.stream.length>0){
  const stream=channel.stream[0]
  if(stream.writing){channel.outbox.push(bytes);return {code:'',queued:bytes.length}}
  const sent=jsTcpWrite(stream,bytes,(code:string):void=>channelFlush(channel))
  return {code:sent.code,queued:sent.code===''&&sent.async?bytes.length:0}
 }
 if(channel.owned.length>0&&channel.owned[0].key!==0){
  const written=hostChildChannelWrite(channel.owned[0].key,bytes)
  return {code:written.code,queued:written.queued}
 }
 return {code:'EBADF',queued:0}
}
/** One queued write completed: complete its request, then start the next. */
function channelFlush(channel:ChannelState):void {
 channelWritten(channel)
 while(channel.open&&channel.outbox.length>0){
  const bytes=channel.outbox[0],rest:number[][]=[]
  for(let i=1;i<channel.outbox.length;i++)rest.push(channel.outbox[i])
  channel.outbox=rest
  const sent=jsTcpWrite(channel.stream[0],bytes,(code:string):void=>channelFlush(channel))
  if(sent.code===''&&sent.async)return
  channelWritten(channel)
 }
}
function isInternal(message:JsValue):boolean {
 if(message.kind!=='object'||jsTypeof(message)==='function')return false
 const cmd=jsGet(message,'cmd')
 if(cmd.kind!=='string')return false
 const units=utf16UnitsIntrinsic(cmd.value)
 const prefix=[78,79,68,69,95]
 if(units.length<=prefix.length)return false
 for(let i=0;i<prefix.length;i++)if(units[i]!==prefix[i])return false
 return true
}
function pendingSnapshot(channel:ChannelState):void {
 jsSetKey(channel.control,realm().kPendingMessages,jsArrayNew(channel.pending))
}
function channelEmit(channel:ChannelState,event:string,message:JsValue):void {
 const target=channel.target
 const count=call(target,'listenerCount',[jsString('message')])
 if(event==='internalMessage'||(count.kind==='number'&&count.value>0)){emit(target,[jsString(event),message,jsUndefined()]);return}
 channel.pending.push(jsArrayNew([jsString(event),message,jsUndefined()]))
 pendingSnapshot(channel)
}
function handleMessage(channel:ChannelState,message:JsValue,internal:boolean):void {
 if(!jsTruthy(jsGet(channel.target,'channel')))return
 const event=internal?'internalMessage':'message'
 jsNodeNextTick(():void=>channelEmit(channel,event,message))
}
/** channel.onread(arrayBuffer): parseChannelMessages over StringDecoder('utf8') lines. */
function channelRead(channel:ChannelState,bytes:number[]):void {
 if(!channel.open||bytes.length===0)return
 const units=utf16UnitsIntrinsic(utf8Decode(channel.decoder,bytes,false))
 let start=0
 const lines:string[]=[]
 for(let i=0;i<units.length;i++)if(units[i]===10){lines.push(utf16StringIntrinsic(units,start,i));start=i+1}
 const incomplete=utf16StringIntrinsic(units,start,units.length)
 if(lines.length===0)channel.json+=incomplete
 else{
  lines[0]=channel.json+lines[0]
  channel.json=incomplete
  for(let i=0;i<lines.length;i++){
   const message=jsJsonParse(lines[i],jsUndefined())
   handleMessage(channel,message,isInternal(message))
  }
 }
 channel.buffering=channel.json.length!==0
}
function channelEnd(channel:ChannelState):void {
 if(!channel.open)return
 const target=channel.target
 channel.buffering=false
 call(target,'disconnect',[])
 channelClose(channel)
 jsSet(target,'channel',jsNull())
 // maybeClose counts a ChildProcess's handles; process has none to count.
 if(channel.stream.length===0)maybeClose(target)
}
function channelWritten(channel:ChannelState):void {
 if(channel.sizes.length===0)return
 const size=channel.sizes[0],callback=channel.callbacks[0]
 const sizes:number[]=[],callbacks:JsValue[]=[]
 for(let i=1;i<channel.sizes.length;i++){sizes.push(channel.sizes[i]);callbacks.push(channel.callbacks[i])}
 channel.sizes=sizes;channel.callbacks=callbacks;channel.queueSize-=size
 // req.oncomplete ignores the write status.
 if(jsTypeof(callback)==='function')jsCallSource(callback,jsUndefined(),[jsNull()],'callback',true)
}
function send(r:ChildRealm,self:JsValue,args:JsValue[]):JsValue {
 let handle=jsArg(args,1),options=jsArg(args,2),callback=jsArg(args,3)
 if(jsTypeof(handle)==='function'){callback=handle;handle=jsUndefined();options=jsUndefined()}
 else if(jsTypeof(options)==='function'){callback=options;options=jsUndefined()}
 else if(options.kind!=='undefined')validateObject(options,'options')
 const merged=jsObjectNew()
 jsSet(merged,'swallowErrors',jsBoolean(false))
 if(options.kind!=='undefined'&&options.kind!=='null')jsCopyDataProperties(merged,options)
 if(jsTruthy(jsGet(self,'connected')))return call(self,'_send',[jsArg(args,0),handle,merged,callback])
 const ex=jsNodeError(jsErrorClass(),'ERR_IPC_CHANNEL_CLOSED','Channel closed')
 if(jsTypeof(callback)==='function'){const cb=callback;jsNodeNextTick(():void=>{jsCallSource(cb,jsUndefined(),[ex],'callback',true)})}
 else jsNodeNextTick(():void=>{emit(self,[jsString('error'),ex])})
 return jsBoolean(false)
}
function sendNow(r:ChildRealm,channel:ChannelState,self:JsValue,args:JsValue[]):JsValue {
 if(!jsTruthy(jsGet(self,'connected'))&&!jsTruthy(jsGet(self,'channel')))return boundary('_send without a channel (assert)')
 const message=jsArg(args,0),handle=jsArg(args,1),callback=jsArg(args,3)
 let options=jsArg(args,2)
 if(message.kind==='undefined')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_MISSING_ARGS','The "message" argument must be specified'))
 const type=jsTypeof(message)
 if(type!=='string'&&type!=='object'&&type!=='number'&&type!=='boolean')
  return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "message" argument must be one of type string, object, number, or boolean. Received '+jsNodeReceived(message)))
 if(options.kind==='boolean'){const o=jsObjectNew();jsSet(o,'swallowErrors',options);options=o}
 if(jsTruthy(handle))return boundary('send with a handle')
 if(jsTruthy(jsGet(self,'_handleQueue')))return boundary('send behind queued handles')
 // writeChannelMessage: JSONStringify(message) + '\n' through writeUtf8String.
 const text=jsToString(jsJsonStringify(message,jsUndefined(),jsUndefined()))+'\n'
 const written=channelWrite(channel,utf8Encode(text)),code=written.code,queued=written.queued
 if(code===''){
  if(queued>0){channel.sizes.push(queued);channel.callbacks.push(callback);channel.queueSize+=queued}
  else if(jsTypeof(callback)==='function'){const cb=callback;jsNodeNextTick(():void=>{jsCallSource(cb,jsUndefined(),[jsNull()],'callback',true)})}
 }else if(!jsTruthy(jsGet(options,'swallowErrors'))){
  const ex=errnoException(r,code,'write')
  if(jsTypeof(callback)==='function'){const cb=callback;jsNodeNextTick(():void=>{jsCallSource(cb,jsUndefined(),[ex],'callback',true)})}
  else jsNodeNextTick(():void=>{emit(self,[jsString('error'),ex])})
 }
 // If the primary is > 2 read() calls behind, please stop sending.
 return jsBoolean(channel.queueSize<65536*2)
}
function disconnect(self:JsValue):JsValue {
 if(!jsTruthy(jsGet(self,'connected'))){
  emit(self,[jsString('error'),jsNodeError(jsErrorClass(),'ERR_IPC_DISCONNECTED','IPC channel is already disconnected')])
  return jsUndefined()
 }
 jsSet(self,'connected',jsBoolean(false))
 if(!jsTruthy(jsGet(self,'_handleQueue')))call(self,'_disconnect',[])
 return jsUndefined()
}
function disconnectNow(r:ChildRealm,channel:ChannelState,self:JsValue):JsValue {
 if(!jsTruthy(jsGet(self,'channel')))return boundary('_disconnect without a channel (assert)')
 jsSet(self,'channel',jsNull())
 jsSetKey(self,r.kChannelHandle,jsNull())
 if(jsTruthy(jsGet(self,'_pendingMessage')))return boundary('_disconnect with a pending handle')
 let fired=false
 const finish=jsFunctionWithArity('finish',0,(s:JsValue,args:JsValue[]):JsValue=>{
  if(fired)return jsUndefined()
  fired=true
  channelClose(channel)
  emit(channel.target,[jsString('disconnect')])
  return jsUndefined()
 })
 // If a message is being read, then wait for it to complete.
 if(channel.buffering){
  call(self,'once',[jsString('message'),finish])
  call(self,'once',[jsString('internalMessage'),finish])
  return jsUndefined()
 }
 jsNodeNextTick(():void=>{jsCallSource(finish,jsUndefined(),[],'finish',true)})
 return jsUndefined()
}
function newControl(r:ChildRealm):JsValue {
 const control=jsObjectValue(newObject(r.controlPrototype,{kind:'ordinary'}))
 jsCallSource(r.emitter.value,control,[],'EventEmitter',true)
 jsSetKey(control,r.kPendingMessages,jsArrayNew([]))
 return control
}
function setupChannel(r:ChildRealm,target:JsValue,owned:JsOwnedChild[]):ChannelState {
 const texts=nodeChildChannelTexts()
 const control=newControl(r)
 const handle=jsHostObject(jsNull(),'Pipe',[],false)
 const channel:ChannelState={owned:owned,open:true,buffering:false,json:'',decoder:utf8Decoder(),sizes:[],callbacks:[],queueSize:0,pending:[],target:target,control:control,stream:[],outbox:[],refs:0,explicitRef:false}
 if(handle.kind==='object')weakMapSetIntrinsic(channels,handle.value,channel)
 if(control.kind==='object')weakMapSetIntrinsic(controls,control.value,channel)
 jsSet(target,'channel',control)
 jsSetKey(target,r.kChannelHandle,handle)
 if(target.kind==='object'){
  const get=jsSourceCallable('deprecated',0,texts.channelGetText,false,true,(c:JsValue,n:JsValue,s:JsValue,a:JsValue[]):JsValue=>boundary('_channel (DEP0129 deprecation warning)'))
  const set=jsSourceCallable('deprecated',0,texts.channelSetText,false,true,(c:JsValue,n:JsValue,s:JsValue,a:JsValue[]):JsValue=>boundary('_channel (DEP0129 deprecation warning)'))
  defineAccessorKey(target.value,jsString('_channel'),get,set,false)
 }
 jsSet(target,'_handleQueue',jsNull())
 jsSet(target,'_pendingMessage',jsNull())
 call(target,'on',[jsString('internalMessage'),jsFunctionWithArity('',2,(s:JsValue,args:JsValue[]):JsValue=>{
  const message=jsArg(args,0),cmd=jsGet(message,'cmd')
  if(cmd.kind==='string'&&(cmd.value==='NODE_HANDLE_ACK'||cmd.value==='NODE_HANDLE_NACK'||cmd.value==='NODE_HANDLE'))return boundary('handle passing ('+cmd.value+')')
  return jsUndefined()
 })])
 call(target,'on',[jsString('newListener'),jsFunctionWithArity('',0,(s:JsValue,args:JsValue[]):JsValue=>{
  jsNodeNextTick(():void=>{
   if(!jsTruthy(jsGet(target,'channel')))return
   const count=call(target,'listenerCount',[jsString('message')])
   if(!(count.kind==='number'&&count.value>0))return
   const messages=channel.pending
   if(messages.length===0)return
   for(let i=0;i<messages.length;i++){
    const row=messages[i]
    emit(target,[jsGetIndex(row,0),jsGetIndex(row,1),jsGetIndex(row,2)])
   }
   channel.pending=[]
   pendingSnapshot(channel)
  })
  return jsUndefined()
 })])
 jsSet(target,'send',jsSourceCallable(texts.send.name,texts.send.length,texts.send.text,false,true,(c:JsValue,n:JsValue,self:JsValue,args:JsValue[]):JsValue=>send(r,self,args)))
 jsSet(target,'_send',jsSourceCallable(texts._send.name,texts._send.length,texts._send.text,false,true,(c:JsValue,n:JsValue,self:JsValue,args:JsValue[]):JsValue=>sendNow(r,channel,self,args)))
 jsSet(target,'connected',jsBoolean(true))
 jsSet(target,'disconnect',jsSourceCallable(texts.disconnect.name,texts.disconnect.length,texts.disconnect.text,false,true,(c:JsValue,n:JsValue,self:JsValue,args:JsValue[]):JsValue=>disconnect(self)))
 jsSet(target,'_disconnect',jsSourceCallable(texts._disconnect.name,texts._disconnect.length,texts._disconnect.text,false,true,(c:JsValue,n:JsValue,self:JsValue,args:JsValue[]):JsValue=>disconnectNow(r,channel,self)))
 return channel
}

/** Control: reference counting for the child's own channel (its Pipe starts unreferenced). */
function controlCall(self:JsValue,key:string):JsValue {
 if(self.kind!=='object'||!weakMapHasIntrinsic(controls,self.value))return boundary('Control.prototype.'+key+' on another receiver')
 const channel=weakMapGetIntrinsic(controls,self.value,noChannel)
 if(channel.stream.length===0)return boundary('Control.prototype.'+key+' (channel ref counting)')
 const stream=channel.stream[0]
 if(key==='ref'||key==='unref'){channel.explicitRef=true;jsTcpRef(stream,key==='ref')}
 else if(key==='refCounted'){channel.refs++;if(channel.refs===1&&!channel.explicitRef)jsTcpRef(stream,true)}
 else if(key==='unrefCounted'){channel.refs--;if(channel.refs===0&&!channel.explicitRef)jsTcpRef(stream,false)}
 else return boundary('Control.prototype.'+key)
 return jsUndefined()
}
/** child_process._forkChild(fd, 'json'): process.send and the parent's messages. */
export function jsNodeForkChild(process:JsValue,fd:number):void {
 const r=realm()
 const opened=hostTcpAdopt(fd)
 if(opened.code!==''||opened.stage==='unsupported'){boundary('an inherited IPC descriptor on this target ('+opened.code+')');return}
 for(let owner=process;owner.kind==='object'&&owner.value.internal.kind==='host_object';owner=owner.value.proto)jsAdmitSymbolKeys(owner,[r.kChannelHandle])
 const channel=setupChannel(r,process,[])
 const stream=jsOwnNativeTcp(opened.count,process,():void=>{
  const chunk=jsTcpReceive(channel.stream[0])
  if(chunk.state==='pending')return
  // channel.onread without an arrayBuffer: the parent closed its end.
  if(chunk.state!=='')channelEnd(channel)
  else channelRead(channel,chunk.bytes)
 })
 channel.stream.push(stream)
 jsTcpRef(stream,false)
 jsTcpReadStart(stream)
 const counted=(name:JsValue):boolean=>name.kind==='string'&&(name.value==='message'||name.value==='disconnect')
 call(process,'on',[jsString('newListener'),jsFunctionWithArity('onNewListener',1,(s:JsValue,args:JsValue[]):JsValue=>{
  if(counted(jsArg(args,0)))controlCall(channel.control,'refCounted')
  return jsUndefined()
 })])
 call(process,'on',[jsString('removeListener'),jsFunctionWithArity('onRemoveListener',1,(s:JsValue,args:JsValue[]):JsValue=>{
  if(counted(jsArg(args,0)))controlCall(channel.control,'unrefCounted')
  return jsUndefined()
 })])
}

// --- ChildProcess ---
function construct(r:ChildRealm,self:JsValue):JsValue {
 if(self.kind!=='object')return boundary('ChildProcess called without new')
 jsCallSource(r.emitter.value,self,[],'EventEmitter',true)
 jsSet(self,'_closesNeeded',jsNumber(1))
 jsSet(self,'_closesGot',jsNumber(0))
 jsSet(self,'connected',jsBoolean(false))
 jsSet(self,'signalCode',jsNull())
 jsSet(self,'exitCode',jsNull())
 jsSet(self,'killed',jsBoolean(false))
 jsSet(self,'spawnfile',jsNull())
 const handle=jsHostObject(jsNull(),'Process',[],false)
 const state:ProcessState={owned:[],open:true,stdout:jsUndefined(),stderr:jsUndefined(),channel:[]}
 if(handle.kind==='object')weakMapSetIntrinsic(processes,handle.value,state)
 jsSet(self,'_handle',handle)
 return jsUndefined()
}
// One stdio entry as getValidStdio admits it here.
interface StdioEntry {kind:string}
function stdioEntries(stdio:JsValue):StdioEntry[] {
 const entries:StdioEntry[]=[]
 if(stdio.kind==='string'){entries.push({kind:'string:'+stdio.value});return entries}
 if(!jsIsArray(stdio)){entries.push({kind:'invalid'});return entries}
 const n=jsArrayLength(stdio)
 for(let i=0;i<n||i<3;i++){
  const value=i<n?jsGetIndex(stdio,i):jsUndefined()
  if(value.kind==='undefined'||value.kind==='null')entries.push({kind:i<3?'pipe':'ignore'})
  else if(value.kind==='string')entries.push({kind:value.value})
  else entries.push({kind:'other'})
 }
 return entries
}
/** ChildProcess.prototype.spawn(options) with normalized options. */
function spawnInto(r:ChildRealm,self:JsValue,options:JsValue):JsValue {
 validateObject(options,'options')
 const stdio=jsTruthy(jsGet(options,'stdio'))?jsGet(options,'stdio'):jsString('pipe')
 const entries=stdioEntries(stdio)
 let ipc=false
 for(let i=0;i<entries.length;i++){
  const kind=entries[i].kind
  if(i===0&&kind==='ignore')continue
  if((i===1||i===2)&&kind==='pipe')continue
  if(i===3&&kind==='ipc'){ipc=true;continue}
  if(kind==='ipc')return boundary('an ipc stdio entry other than fd 3')
  return boundary('stdio entry '+i+' ('+kind+'); stdio [\'ignore\', \'pipe\', \'pipe\'] with an optional fd 3 \'ipc\' is translated')
 }
 const serialization=jsGet(options,'serialization')
 if(!(serialization.kind==='undefined'||(serialization.kind==='string'&&serialization.value==='json')))return boundary('serialization other than json')
 const envPairs=jsGet(options,'envPairs')
 if(!jsIsArray(envPairs))return boundary('ChildProcess.prototype.spawn without envPairs')
 const environment:string[]=[]
 for(let i=0;i<jsArrayLength(envPairs);i++)environment.push(jsToString(jsGetIndex(envPairs,i)))
 if(ipc){environment.push('NODE_CHANNEL_FD=3');environment.push('NODE_CHANNEL_SERIALIZATION_MODE=json')}
 const file=jsGet(options,'file')
 if(file.kind!=='string')return invalidType('options.file','of type string',file)
 jsSet(self,'spawnfile',file)
 const argsValue=jsGet(options,'args')
 const argv:string[]=[]
 if(argsValue.kind==='undefined')jsSet(self,'spawnargs',jsArrayNew([]))
 else{
  if(!jsIsArray(argsValue))return invalidType('options.args','an instance of Array',argsValue)
  jsSet(self,'spawnargs',argsValue)
  for(let i=1;i<jsArrayLength(argsValue);i++){
   const arg=jsGetIndex(argsValue,i)
   if(arg.kind!=='string')return boundary('a non-string argument')
   argv.push(arg.value)
  }
 }
 if(jsTruthy(jsGet(options,'detached')))return boundary('detached')
 const uid=jsGet(options,'uid'),gid=jsGet(options,'gid')
 if(uid.kind!=='undefined'&&uid.kind!=='null')return boundary('uid')
 if(gid.kind!=='undefined'&&gid.kind!=='null')return boundary('gid')
 const units=utf16UnitsIntrinsic(file.value)
 if(units.length===0||units[0]!==47)return boundary('a file without an absolute path (PATH lookup)')
 const cwdValue=jsGet(options,'cwd')
 let cwd=''
 if(cwdValue.kind==='undefined'||cwdValue.kind==='null')cwd=hostProcessWorkingDirectory()
 else if(cwdValue.kind==='string')cwd=cwdValue.value
 else return boundary('a cwd other than a string')
 const cwdUnits=utf16UnitsIntrinsic(cwd)
 if(cwdUnits.length===0||cwdUnits[0]!==47)return boundary('a relative cwd')
 for(let i=0;i<environment.length;i++)for(let j=i+1;j<environment.length;j++){
  const a=utf16UnitsIntrinsic(environment[i]),b=utf16UnitsIntrinsic(environment[j])
  let k=0
  while(k<a.length&&k<b.length&&a[k]===b[k]&&a[k]!==61)k++
  if(k<a.length&&k<b.length&&a[k]===61&&b[k]===61)return boundary('a duplicated environment name')
 }
 for(let i=0;i<environment.length;i++){const e=utf16UnitsIntrinsic(environment[i]);if(e.length===0||e[0]===61)return boundary('an empty environment name')}
 const started:HostChildStart=ipc?hostChildStartChannel(file.value,argv,environment,cwd):hostChildStart(file.value,argv,environment,cwd)
 const handleValue=jsGet(self,'_handle')
 const state=processOf(handleValue)
 let err=0
 if(started.code!==''){
  err=uvErrno(started.code)
  const code=started.code
  if(code==='EACCES'||code==='EAGAIN'||code==='EMFILE'||code==='ENFILE'||code==='ENOENT'){
   jsNodeNextTick(():void=>onexit(r,self,err,'',code))
   if(code==='EMFILE'||code==='ENFILE')return jsNumber(err)
  }else{
   state.open=false
   jsSet(self,'_handle',jsNull())
   return jsThrow(errnoException(r,code,'spawn'))
  }
 }else jsNodeNextTick(():void=>{emit(self,[jsString('spawn')])})
 jsSet(self,'pid',started.code===''?jsNumber(started.pid):jsUndefined())
 // stdio sockets: the pid is never 0 here, so each pipe counts toward 'close'.
 const closes=jsGet(self,'_closesNeeded')
 let needed=closes.kind==='number'?closes.value:1
 const out:JsValue[]=[]
 const stdout=jsNodeChildPipeSocket(true),stderr=jsNodeChildPipeSocket(true)
 needed+=2
 if(ipc)needed++
 jsSet(self,'_closesNeeded',jsNumber(needed))
 call(stdout,'on',[jsString('close'),jsFunctionWithArity('',0,(s:JsValue,a:JsValue[]):JsValue=>{maybeClose(self);return jsUndefined()})])
 call(stderr,'on',[jsString('close'),jsFunctionWithArity('',0,(s:JsValue,a:JsValue[]):JsValue=>{maybeClose(self);return jsUndefined()})])
 state.stdout=stdout;state.stderr=stderr
 jsSet(self,'stdin',jsNull())
 jsSet(self,'stdout',stdout)
 jsSet(self,'stderr',stderr)
 out.push(jsNull());out.push(stdout);out.push(stderr)
 if(ipc)out.push(jsNull())
 jsSet(self,'stdio',jsArrayNew(out))
 const owned=state.owned
 const channel:ChannelState[]=[]
 if(ipc){channel.push(setupChannel(r,self,owned));state.channel=channel}
 if(started.code===''){
  owned.push(jsOwnNativeChild(started,self,(event:HostChildEvent):void=>deliver(r,self,state,event)))
 }else{
  // libuv opened the parent ends before the failed exec: each reads EOF next turn.
  const source=jsNodeTaskSource()
  jsNodeTaskRef(source,true)
  jsNodeTaskStart(source)
  jsNodeTaskPost(source,():void=>jsNodeChildPipeEnd(stdout))
  jsNodeTaskPost(source,():void=>jsNodeChildPipeEnd(stderr))
  if(ipc)jsNodeTaskPost(source,():void=>channelEnd(channel[0]))
  jsNodeTaskPost(source,():void=>jsNodeTaskClose(source,():void=>{}))
 }
 return jsNumber(err)
}
function deliver(r:ChildRealm,self:JsValue,state:ProcessState,event:HostChildEvent):void {
 const kind=event.kind
 if(kind===1)jsNodeChildPipeData(state.stdout,event.data)
 else if(kind===2)jsNodeChildPipeData(state.stderr,event.data)
 else if(kind===3)jsNodeChildPipeEnd(state.stdout)
 else if(kind===4)jsNodeChildPipeEnd(state.stderr)
 else if(kind===5){
  if(event.exitKind===1)onexit(r,self,event.value,'','')
  else if(event.exitKind===2){
   const name=signalName(event.value)
   if(name==='')boundary('an exit by a signal without a Node name')
   onexit(r,self,0,name,'')
  }else boundary('an exit status without signal provenance')
 }else if(kind===7)boundary('a native pipe read error')
 else if(kind===8){if(state.channel.length>0)channelRead(state.channel[0],event.data)}
 else if(kind===9){if(state.channel.length>0)channelEnd(state.channel[0])}
 else if(kind===10){if(state.channel.length>0)channelWritten(state.channel[0])}
}
function kill(r:ChildRealm,self:JsValue,sig:JsValue):JsValue {
 if(sig.kind==='number'&&sig.value===0)return boundary('kill(0) (an existence check)')
 const signal=validSignal(sig.kind==='undefined'?jsString('SIGTERM'):sig)
 const handle=jsGet(self,'_handle')
 if(!jsTruthy(handle))return jsBoolean(false)
 const state=processOf(handle)
 if(state.owned.length===0)return boundary('kill before the native child started')
 if(signal!==15&&signal!==9)return boundary('kill with signal '+signal+'; SIGTERM and SIGKILL are translated')
 // A false result is a reaped child whose exit is not yet delivered: Node's
 // handle still sees a zombie, which accepts the signal.
 jsOwnedChildSignal(state.owned[0],signal===9)
 jsSet(self,'killed',jsBoolean(true))
 return jsBoolean(true)
}

// --- spawn and normalizeSpawnArguments ---
function normalize(r:ChildRealm,fileValue:JsValue,argsValue:JsValue,optionsValue:JsValue):JsValue {
 if(fileValue.kind!=='string')return invalidType('file','of type string',fileValue)
 if(hasNul(fileValue.value))return boundary('a file with a null byte (ERR_INVALID_ARG_VALUE)')
 if(fileValue.value==='')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_VALUE',"The argument 'file' cannot be empty. Received ''"))
 let options=optionsValue
 const args:JsValue[]=[]
 if(jsIsArray(argsValue)){for(let i=0;i<jsArrayLength(argsValue);i++)args.push(jsGetIndex(argsValue,i))}
 else if(argsValue.kind==='undefined'||argsValue.kind==='null'){}
 else if(jsTypeof(argsValue)!=='object')return invalidType('args','of type object',argsValue)
 else options=argsValue
 for(let i=0;i<args.length;i++){const a=args[i];if(a.kind==='string'&&hasNul(a.value))return boundary('an argument with a null byte (ERR_INVALID_ARG_VALUE)')}
 if(options.kind!=='undefined')validateObject(options,'options')
 const copy=jsObjectValue(newObject(jsNull(),{kind:'ordinary'}))
 if(options.kind!=='undefined')jsCopyDataProperties(copy,options)
 const cwd=jsGet(copy,'cwd')
 if(cwd.kind!=='undefined'&&cwd.kind!=='null'&&cwd.kind!=='string')return boundary('a cwd Buffer or URL (getValidatedPath)')
 if(cwd.kind==='string'&&hasNul(cwd.value))return boundary('a cwd with a null byte')
 const detached=jsGet(copy,'detached')
 if(detached.kind!=='undefined'&&detached.kind!=='null'&&detached.kind!=='boolean')return invalidType('options.detached','of type boolean',detached)
 const shell=jsGet(copy,'shell'),argv0=jsGet(copy,'argv0')
 if(shell.kind!=='undefined'&&shell.kind!=='null'&&!(shell.kind==='boolean'&&!shell.value))return boundary('the shell option')
 if(argv0.kind!=='undefined'&&argv0.kind!=='null')return boundary('the argv0 option')
 const hide=jsGet(copy,'windowsHide'),verbatim=jsGet(copy,'windowsVerbatimArguments')
 if(hide.kind!=='undefined'&&hide.kind!=='null'&&hide.kind!=='boolean')return invalidType('options.windowsHide','of type boolean',hide)
 if(verbatim.kind!=='undefined'&&verbatim.kind!=='null'&&verbatim.kind!=='boolean')return invalidType('options.windowsVerbatimArguments','of type boolean',verbatim)
 const all:JsValue[]=[fileValue]
 for(let i=0;i<args.length;i++)all.push(args[i])
 // Shallow copy to guarantee changes won't impact process.env.
 const optionEnv=jsGet(copy,'env')
 let env=optionEnv
 if(!jsTruthy(env)){
  env=jsObjectNew()
  const names=hostProcessEnvironmentNames()
  for(let i=0;i<names.length;i++){const entry=hostProcessEnvironment(names[i]);if(entry.present)jsSet(env,names[i],jsString(entry.value))}
 }
 // process.env.NODE_V8_COVERAGE always propagates.
 const coverage=hostProcessEnvironment('NODE_V8_COVERAGE')
 if(coverage.present&&coverage.value!==''&&(!jsTruthy(optionEnv)||!jsHasOwnProperty(optionEnv,'NODE_V8_COVERAGE')))jsSet(env,'NODE_V8_COVERAGE',jsString(coverage.value))
 const envPairs:JsValue[]=[]
 // Prototype values are intentionally included.
 const iterator=jsForInStart(env)
 while(jsForInNext(iterator)){
  const key=jsForInValue(iterator)
  if(key.kind!=='string')return boundary('environment enumeration of a non-string key')
  const value=jsGet(env,key.value)
  if(value.kind==='undefined')continue
  const text=jsToString(value)
  if(hasNul(key.value)||hasNul(text))return boundary('an environment entry with a null byte')
  envPairs.push(jsString(key.value+'='+text))
 }
 jsSet(copy,'args',jsArrayNew(all))
 jsSet(copy,'cwd',cwd)
 jsSet(copy,'detached',jsBoolean(jsTruthy(detached)))
 jsSet(copy,'envPairs',jsArrayNew(envPairs))
 jsSet(copy,'file',fileValue)
 jsSet(copy,'windowsHide',jsBoolean(jsTruthy(hide)))
 jsSet(copy,'windowsVerbatimArguments',jsBoolean(jsTruthy(verbatim)))
 return copy
}
function spawn(r:ChildRealm,args:JsValue[]):JsValue {
 const options=normalize(r,jsArg(args,0),jsArg(args,1),jsArg(args,2))
 const timeout=jsGet(options,'timeout'),signal=jsGet(options,'signal'),killSignal=jsGet(options,'killSignal')
 if(timeout.kind!=='undefined')return boundary('the timeout option')
 if(signal.kind!=='undefined')return boundary('the signal option (AbortSignal)')
 if(killSignal.kind!=='undefined'&&killSignal.kind!=='null')return boundary('the killSignal option')
 const child=jsObjectValue(newObject(r.prototype,{kind:'ordinary'}))
 construct(r,child)
 call(child,'spawn',[options])
 return child
}

function member(row:NodeChildMember,run:(self:JsValue,args:JsValue[])=>JsValue):JsValue {
 return jsSourceCallable(row.name,row.length,row.text,false,true,(c:JsValue,n:JsValue,self:JsValue,args:JsValue[]):JsValue=>run(self,args))
}
function realm():ChildRealm {
 if(realms.length>0)return realms[0]
 const emitter=jsElectronNodeEmitter()
 const r:ChildRealm={emitter:emitter,childProcess:jsUndefined(),prototype:jsUndefined(),control:jsUndefined(),controlPrototype:jsUndefined(),spawn:jsUndefined(),
  kChannelHandle:jsSymbolDescribed('kChannelHandle'),kPendingMessages:jsSymbolDescribed('kPendingMessages'),errnoPrototype:jsUndefined(),spawnMember:jsUndefined()}
 realms.push(r)
 const childProcess=jsSourceCallable(nodeChildProcessCallable.name,nodeChildProcessCallable.length,nodeChildProcessCallable.text,true,true,
  (c:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>construct(r,self))
 const prototype=jsGet(childProcess,'prototype')
 const control=jsSourceCallable(nodeChildControlCallable.name,nodeChildControlCallable.length,nodeChildControlCallable.text,true,true,
  (c:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>boundary('Control construction by application code'))
 const controlPrototype=jsGet(control,'prototype')
 if(childProcess.kind!=='object'||prototype.kind!=='object'||control.kind!=='object'||controlPrototype.kind!=='object'||emitter.value.kind!=='object'||emitter.prototype.kind!=='object'){
  jsFault('t2p: node:child_process realm storage unavailable');return r
 }
 // ObjectSetPrototypeOf(ChildProcess.prototype, EventEmitter.prototype); ObjectSetPrototypeOf(ChildProcess, EventEmitter).
 prototype.value.proto=emitter.prototype;childProcess.value.proto=emitter.value
 // class Control extends EventEmitter.
 controlPrototype.value.proto=emitter.prototype;control.value.proto=emitter.value
 r.childProcess=childProcess;r.prototype=prototype;r.control=control;r.controlPrototype=controlPrototype
 const rows=nodeChildProcessMembers()
 for(let i=0;i<rows.length;i++){
  const row=rows[i],k=row.key
  let run=(self:JsValue,args:JsValue[]):JsValue=>boundary('ChildProcess.prototype.'+k)
  if(k==='spawn')run=(self:JsValue,args:JsValue[]):JsValue=>spawnInto(r,self,jsArg(args,0))
  else if(k==='kill')run=(self:JsValue,args:JsValue[]):JsValue=>kill(r,self,jsArg(args,0))
  else if(k==='ref')run=(self:JsValue,args:JsValue[]):JsValue=>{
   const state=processOf(jsGet(self,'_handle'))
   if(state.owned.length>0)jsNodeTaskRef(state.owned[0].source,true)
   return jsUndefined()
  }
  else if(k==='@@Symbol.dispose')run=(self:JsValue,args:JsValue[]):JsValue=>{if(!jsTruthy(jsGet(self,'killed')))call(self,'kill',[]);return jsUndefined()}
  const key=row.symbol==='Symbol.dispose'?jsWellKnownSymbol('dispose'):jsString(k)
  defineDataKey(prototype.value,key,member(row,run),row.enumerable,row.writable,row.configurable)
 }
 const controlRows=nodeChildControlMembers()
 for(let i=0;i<controlRows.length;i++){
  const row=controlRows[i],k=row.key
  if(row.accessor){
   const get=jsSourceCallable(row.getName,0,row.getText,false,true,(c:JsValue,n:JsValue,self:JsValue,args:JsValue[]):JsValue=>boundary('Control '+k))
   defineAccessorKey(controlPrototype.value,jsString(k),get,jsUndefined(),row.enumerable)
  }else defineDataKey(controlPrototype.value,jsString(k),member(row,(self:JsValue,args:JsValue[]):JsValue=>controlCall(self,k)),row.enumerable,row.writable,row.configurable)
 }
 // ErrnoException.prototype inherits Error.prototype; its constructor accessor returns Error.
 const errorPrototype=jsGet(jsErrorClass(),'prototype')
 if(errorPrototype.kind==='object'){
  const errno=newObject(errorPrototype,{kind:'ordinary'})
  r.errnoPrototype=jsObjectValue(errno)
  defineAccessorKey(errno,jsString('constructor'),jsFunctionWithArity('get constructor',0,(self:JsValue,args:JsValue[]):JsValue=>jsErrorClass()),jsUndefined(),false)
 }
 r.spawn=jsSourceCallable(nodeSpawnCallable.name,nodeSpawnCallable.length,nodeSpawnCallable.text,true,true,(c:JsValue,n:JsValue,self:JsValue,args:JsValue[]):JsValue=>spawn(r,args))
 return r
}

/** The module's other functions have their own identity and source; calling one stops by name. */
const otherFunctions:JsValue[]=[]
function otherFunction(name:string):JsValue {
 const rows=nodeChildProcessFunctions()
 if(otherFunctions.length===0)for(let i=0;i<rows.length;i++){
  const row=rows[i]
  const value=jsSourceCallable(row.name,row.length,row.text,true,true,(c:JsValue,n:JsValue,self:JsValue,args:JsValue[]):JsValue=>
   jsFault('t2p: node:child_process.'+row.key+' is not translated yet'))
  if(value.kind==='object'&&row.promisified!=='')defineDataKey(value.value,jsRegisteredSymbol('nodejs.util.promisify.custom'),jsSourceCallable(row.promisifiedName,0,row.promisified,true,true,
   (c:JsValue,n:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: util.promisify(node:child_process.'+row.key+') is not translated yet')),true,true,true)
  otherFunctions.push(value)
 }
 for(let i=0;i<rows.length;i++)if(rows[i].key===name)return otherFunctions[i]
 return jsFault('t2p: node:child_process.'+name+' is not translated yet')
}
/** The admitted node:child_process exports for Electron 44.7.0 run as Node. */
export function jsElectronNodeChildProcessBinding(name:string):JsValue {
 const r=realm()
 if(name==='spawn')return r.spawn
 if(name==='ChildProcess')return r.childProcess
 return otherFunction(name)
}
