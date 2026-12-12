'use t2 static'
// node:fs watch and its FSWatcher, as Node 24.21's lib/fs.js and
// internal/fs/watchers define them under Electron 44.7.0 run as Node: an
// EventEmitter whose FSEvent handle is a native path watch (uv_fs_event's
// kernel notification for the opened object, hostWatch*). Events reach
// 'change' listeners on the caller thread in a task turn; close() emits
// 'close' on the next tick; persistent selects whether the watch keeps the
// session alive. Recursive watches (FSEvents), Buffer and non-UTF8 filename
// encodings, the ignore option, AbortSignal and Buffer/URL paths keep named
// boundaries.
import {type JsValue,type JsObject,jsUndefined,jsNull,jsString,jsNumber,jsFault,jsThrow,jsGet,jsSet,jsTypeof,jsTruthy,jsObjectNew,jsSourceCallable,jsHostObject,newObject,jsObjectValue,defineData,defineDataKey,jsCallSource,jsErrorNew,jsErrorClass,jsTypeErrorClass,jsForInStart,jsForInNext,jsForInValue,jsSymbolDescribed,jsHasProperty,defineAccessor,jsFunctionWithArity} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {nodeFilesystemNamedPath} from './node_filesystem_common.ts'
import {nodeFilesystemErrors} from './node_filesystem_metadata.ts'
import {validEncoding} from './node_fs_options.ts'
import {jsNodeNextTick} from './node_ticks.ts'
import {type JsNode24Emitter} from './node24_events.ts'
import {jsElectronNodeEmitter} from './electron_node_events.ts'
import {type HostWatchEvent,hostWatchStart} from './host_watch.ts'
import {type JsOwnedWatch,jsOwnNativeWatch,jsOwnedWatchRef,jsOwnedWatchClose} from './node_watch_tasks.ts'
import {nodeFsWatcherText,nodeFsWatcherStartText,nodeFsWatcherCloseText,nodeFsWatcherRefText,nodeFsWatcherUnrefText,nodeFsWatchStartText} from './node_fs_watch_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V
declare function utf16UnitsIntrinsic(text:string):number[]

// One FSEvent handle: its native watch once started (uv_fs_event_start succeeded).
interface FsEventState {initialized:boolean;closed:boolean;watch:JsOwnedWatch[];owner:JsValue}
const handles=weakMapNewIntrinsic<JsObject,FsEventState>()
const noState:FsEventState={initialized:false,closed:true,watch:[],owner:{kind:'undefined'}}
interface WatchRealm {emitter:JsNode24Emitter;watcher:JsValue;prototype:JsValue;watch:JsValue;start:JsValue;uvPrototype:JsValue}
const realms:WatchRealm[]=[]

function handleState(handle:JsValue):FsEventState {
 if(handle.kind==='object'&&weakMapHasIntrinsic(handles,handle.value))return weakMapGetIntrinsic(handles,handle.value,noState)
 jsFault("t2p: FSWatcher's _handle is not its FSEvent (assert(this._handle instanceof FSEvent))")
 return noState
}

/** UVException({errno, syscall: 'watch', path, message}) with error.filename. */
function watchException(r:WatchRealm,code:string,path:JsValue):JsValue {
 for(let i=0;i<nodeFilesystemErrors.length;i++){
  const row=nodeFilesystemErrors[i];if(row.code!==code)continue
  const hasPath=path.kind==='string'&&path.value!==''
  const message=code==='ENOSPC'?'System limit for number of file watchers reached':row.message
  const error=jsErrorNew(jsErrorClass(),`${row.code}: ${message}, watch`+(hasPath&&path.kind==='string'?` '${path.value}'`:''))
  if(error.kind!=='object')return jsFault('t2p: watch Error storage unavailable')
  if(r.uvPrototype.kind==='object')error.value.proto=r.uvPrototype
  // ctx keys first (errno, syscall; message and path skipped), then code and path.
  defineData(error.value,'errno',jsNumber(row.errno),true,true,true)
  defineData(error.value,'syscall',jsString('watch'),true,true,true)
  defineData(error.value,'code',jsString(row.code),true,true,true)
  if(hasPath)defineData(error.value,'path',path,true,true,true)
  defineData(error.value,'filename',path,true,true,true)
  return error
 }
 return jsFault('t2p: fs.watch error '+code+' is outside the selected Node provider')
}
function errnoCode(errno:number):string {
 for(let i=0;i<nodeFilesystemErrors.length;i++)if(nodeFilesystemErrors[i].errno=== -errno)return nodeFilesystemErrors[i].code
 return ''
}

/** The FSEvent handle's onchange, as FSWatcher's constructor installs it. */
function deliver(r:WatchRealm,self:JsValue,handle:JsValue,event:HostWatchEvent):void {
 const state=handleState(handle)
 if(state.closed)return
 const filename:JsValue=event.named!==0?jsString(event.name):jsNull()
 if(event.kind===3){
  // status < 0: close the handle without a close event, then emit 'error'.
  if(jsGet(self,'_handle').kind!=='null'){closeHandle(state);jsSet(self,'_handle',jsNull())}
  const code=errnoCode(event.code)
  if(code==='')jsFault('t2p: a native watch error is outside the selected Node provider')
  jsCallSource(jsGet(self,'emit'),self,[jsString('error'),watchException(r,code,filename)],'emit',true)
  return
 }
 // The ignore matcher is null: ignore keeps a boundary at start.
 jsCallSource(jsGet(self,'emit'),self,[jsString('change'),jsString(event.kind===1?'change':'rename'),filename],'emit',true)
}
function closeHandle(state:FsEventState):void {
 if(state.closed)return
 state.closed=true
 if(state.watch.length>0)jsOwnedWatchClose(state.watch[0])
}

function newHandle(owner:JsValue):JsValue {
 const handle=jsHostObject(jsNull(),'FSEvent',[],false)
 if(handle.kind==='object')weakMapSetIntrinsic(handles,handle.value,{initialized:false,closed:false,watch:[],owner})
 return handle
}

/** FSWatcher(): EventEmitter's constructor on this, a fresh FSEvent, a null ignore matcher. */
function construct(r:WatchRealm,self:JsValue):JsValue {
 if(self.kind!=='object')return jsFault('t2p: FSWatcher called without new needs EventEmitter.call on a primitive receiver')
 jsCallSource(r.emitter.value,self,[],'EventEmitter',true)
 jsSet(self,'_handle',newHandle(self))
 jsSet(self,'_ignoreMatcher',jsNull())
 return jsUndefined()
}

/** FSWatcher.prototype[kFSWatchStart](filename, persistent, recursive, encoding, ignore, throwIfNoEntry = true). */
function startWatch(r:WatchRealm,self:JsValue,args:JsValue[]):JsValue {
 const handle=jsGet(self,'_handle')
 if(handle.kind==='null')return jsUndefined()
 const state=handleState(handle)
 if(state.initialized)return jsUndefined()
 const filename=args.length>0?args[0]:jsUndefined()
 const path=nodeFilesystemNamedPath(filename,'filename')
 const persistent=args.length>1?args[1]:jsUndefined()
 const recursive=args.length>2?args[2]:jsUndefined()
 const encoding=args.length>3?args[3]:jsUndefined()
 const ignore=args.length>4?args[4]:jsUndefined()
 const throwIfNoEntry=args.length>5&&args[5].kind!=='undefined'?args[5]:{kind:'boolean',value:true} as JsValue
 if(ignore.kind!=='undefined')return jsFault('t2p: fs.watch ignore matchers are not translated yet')
 jsSet(self,'_ignoreMatcher',jsNull())
 if(recursive.kind==='boolean'&&recursive.value)return jsFault('t2p: a recursive fs.watch needs the FSEvents stream')
 if(!(encoding.kind==='undefined'||(encoding.kind==='string'&&(encoding.value==='utf8'||encoding.value==='utf-8'))))
  return jsFault('t2p: fs.watch filenames in encoding other than utf8 need Buffer and StringBytes')
 const started=hostWatchStart(path)
 // MarkAsInitialized precedes uv_fs_event_start; initialized reports a started watch.
 if(started.code!==''){
  if(!jsTruthy(throwIfNoEntry)&&started.code==='ENOENT')return jsUndefined()
  return jsThrow(watchException(r,started.code,jsString(path)))
 }
 state.initialized=true
 const referenced=persistent.kind==='boolean'&&persistent.value
 state.watch.push(jsOwnNativeWatch(started.watch,self,referenced,(event:HostWatchEvent):void=>deliver(r,self,handle,event)))
 return jsUndefined()
}

function close(r:WatchRealm,self:JsValue):JsValue {
 const handle=jsGet(self,'_handle')
 if(handle.kind==='null')return jsUndefined()
 const state=handleState(handle)
 if(!state.initialized)return jsUndefined()
 closeHandle(state)
 jsSet(self,'_handle',jsNull())
 jsNodeNextTick(():void=>{jsCallSource(jsGet(self,'emit'),self,[jsString('close')],'emit',true)})
 return jsUndefined()
}
function reference(self:JsValue,referenced:boolean):JsValue {
 const handle=jsGet(self,'_handle')
 if(jsTruthy(handle)){const state=handleState(handle);if(state.watch.length>0)jsOwnedWatchRef(state.watch[0],referenced)}
 return self
}

/** lib/fs.js getOptions(options) with its kEmptyObject default, then copyObject. */
function watchOptions(raw:JsValue):JsValue {
 const copied=jsObjectNew()
 if(raw.kind==='undefined'||raw.kind==='null'||jsTypeof(raw)==='function')return copied
 let options:JsValue=raw
 if(raw.kind==='string'){options=jsObjectNew();jsSet(options,'encoding',raw)}
 else if(raw.kind!=='object')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "options" argument must be one of type string or object. Received '+jsNodeReceived(raw)))
 const encoding=jsGet(options,'encoding')
 if(!(encoding.kind==='string'&&encoding.value==='buffer'))validEncoding(jsGet(options,'encoding'))
 const signal=jsGet(options,'signal')
 if(signal.kind!=='undefined'){
  if(signal.kind!=='object'||jsTypeof(signal)==='function'||!jsHasProperty(signal,'aborted'))
   return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "options.signal" property must be an instance of AbortSignal. Received '+jsNodeReceived(signal)))
 }
 // copyObject: for-in assignment of own and inherited enumerable string keys.
 const iterator=jsForInStart(options)
 while(jsForInNext(iterator)){
  const key=jsForInValue(iterator)
  if(key.kind!=='string')return jsFault('t2p: fs.watch option enumeration key unavailable')
  jsSet(copied,key.value,jsGet(options,key.value))
 }
 return copied
}

/** fs.watch(filename[, options][, listener]). */
function watchCall(r:WatchRealm,args:JsValue[]):JsValue {
 const filename=args.length>0?args[0]:jsUndefined()
 let options=args.length>1?args[1]:jsUndefined()
 let listener=args.length>2?args[2]:jsUndefined()
 if(jsTypeof(options)==='function')listener=options
 options=watchOptions(options)
 if(jsGet(options,'persistent').kind==='undefined')jsSet(options,'persistent',{kind:'boolean',value:true})
 if(jsGet(options,'recursive').kind==='undefined')jsSet(options,'recursive',{kind:'boolean',value:false})
 if(jsGet(options,'throwIfNoEntry').kind==='undefined')jsSet(options,'throwIfNoEntry',{kind:'boolean',value:true})
 nodeFilesystemNamedPath(filename,'path')
 // macOS takes the native watcher for recursive watches too (kFSWatchStart refuses it here).
 const watcher=jsObjectValue(newObject(r.prototype,{kind:'ordinary'}))
 construct(r,watcher)
 jsCallSource(r.start,watcher,[filename,jsGet(options,'persistent'),jsGet(options,'recursive'),jsGet(options,'encoding'),jsGet(options,'ignore'),jsGet(options,'throwIfNoEntry')],'[kFSWatchStart]',true)
 if(jsTruthy(listener))jsCallSource(jsGet(watcher,'addListener'),watcher,[jsString('change'),listener],'addListener',true)
 if(jsTruthy(jsGet(options,'signal')))return jsFault('t2p: fs.watch with an AbortSignal is not translated yet')
 return watcher
}

function realm():WatchRealm {
 if(realms.length>0)return realms[0]
 const emitter=jsElectronNodeEmitter()
 const r:WatchRealm={emitter,watcher:jsUndefined(),prototype:jsUndefined(),watch:jsUndefined(),start:jsUndefined(),uvPrototype:jsUndefined()}
 realms.push(r)
 const watcher=jsSourceCallable('FSWatcher',0,nodeFsWatcherText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>construct(r,self))
 r.watcher=watcher
 const prototype=jsGet(watcher,'prototype')
 if(prototype.kind!=='object'||watcher.kind!=='object'||emitter.prototype.kind!=='object'||emitter.value.kind!=='object'){jsFault('t2p: FSWatcher realm storage unavailable');return r}
 // ObjectSetPrototypeOf(FSWatcher.prototype, EventEmitter.prototype); ObjectSetPrototypeOf(FSWatcher, EventEmitter).
 prototype.value.proto=emitter.prototype
 watcher.value.proto=emitter.value
 r.prototype=prototype
 const start=jsSourceCallable('',5,nodeFsWatchStartText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>startWatch(r,self,args))
 r.start=start
 defineDataKey(prototype.value,jsSymbolDescribed('kFSWatchStart'),start,true,true,true)
 defineData(prototype.value,'start',jsSourceCallable('',0,nodeFsWatcherStartText,false,false,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsUndefined()),true,true,true)
 defineData(prototype.value,'close',jsSourceCallable('',0,nodeFsWatcherCloseText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>close(r,self)),true,true,true)
 defineData(prototype.value,'ref',jsSourceCallable('',0,nodeFsWatcherRefText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>reference(self,true)),true,true,true)
 defineData(prototype.value,'unref',jsSourceCallable('',0,nodeFsWatcherUnrefText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>reference(self,false)),true,true,true)
 // UVException.prototype: inherits Error.prototype; its constructor accessor returns Error.
 const errorPrototype=jsGet(jsErrorClass(),'prototype')
 if(errorPrototype.kind==='object'){
  const uv=newObject(errorPrototype,{kind:'ordinary'})
  r.uvPrototype=jsObjectValue(uv)
  defineAccessor(uv,'constructor',jsFunctionWithArity('get constructor',0,(self:JsValue,args:JsValue[]):JsValue=>jsErrorClass()),jsUndefined(),false)
 }
 return r
}

/** The behaviour of node:fs watch, for its bound callable. */
export function jsNodeFsWatchCall(args:JsValue[]):JsValue {return watchCall(realm(),args)}
