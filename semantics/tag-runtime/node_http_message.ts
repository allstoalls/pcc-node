'use t2 static'
// node:http IncomingMessage, OutgoingMessage and ServerResponse for Electron 44.7.0 run
// as Node 24.21.0, following lib/_http_incoming.js, _http_outgoing.js and the response
// half of _http_server.js. Members call each other through their properties, as the
// original does, so an application's replacement is seen. String-named fields are
// own properties; the fields behind private symbols live in records here and do not
// appear among an object's own symbols, and outputData is a named boundary to read.
// req.signal, unique headers, strictContentLength, header validation modes other than
// the default, multi-byte encodings other than utf8, performance and trace
// observers and the http.* diagnostics channels are absent or keep named boundaries.
import {type JsValue,type JsObject,jsUndefined,jsNull,jsString,jsNumber,jsBoolean,jsFault,jsThrow,jsGet,jsSet,jsTypeof,jsTruthy,jsObjectNew,jsSourceCallable,jsFunctionWithArity,
 jsHostObject,defineDataKey,defineAccessorKey,jsCallSource,jsWellKnownSymbol,jsSymbolDescribed,jsRegisteredSymbol,jsErrorClass,jsTypeErrorClass,jsRangeErrorClass,
 jsArg,jsIsArray,jsArrayNew,jsArrayLength,jsGetIndex,jsToString,jsForInStart,jsForInNext,jsForInValue,jsHasOwnProperty,jsDelete,jsToInt32,jsToNumber} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {jsNodeNextTick} from './node_ticks.ts'
import {utf8Encode} from './utf8.ts'
import {hostWallMilliseconds} from './host_clock.ts'
import {dateFields} from './date_math.ts'
import {floorNumber} from './number_math.ts'
import {jsNodeReadable,jsNodeReadableState,jsNodeStream} from './node_readable.ts'
import {jsNodeFileBuffer} from './node_buffer_boundary.ts'
import {jsNodeIsByteView} from './node_web_crypto.ts'
import {jsNodeWritableSetCorked} from './node_net_socket.ts'
import {jsHttpTokenUnit} from './node_http_parser.ts'
import {type NodeChildCallable,type NodeChildMember} from './node_child_process_metadata.ts'
import {nodeHttpIncomingCallable,nodeHttpOutgoingCallable,nodeHttpResponseCallable,nodeHttpIncomingMembers,nodeHttpOutgoingMembers,nodeHttpResponseMembers,nodeHttpStatuses} from './node_http_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void
declare function weakMapHasIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K):boolean
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V
declare function utf16UnitsIntrinsic(text:string):number[]
declare function utf16StringIntrinsic(units:number[],low:number,high:number):string

interface InState {headers:JsValue;count:number;distinct:JsValue;trailers:JsValue;trailersCount:number;trailersDistinct:JsValue}
interface ChunkEntry {chunk:JsValue;encoding:JsValue;callback:JsValue}
// queue is outputData; headers is kOutHeaders, a null-prototype object or null.
export interface OutState {
 queue:ChunkEntry[];needDrain:boolean;corked:number;chunks:ChunkEntry[];chunksLength:number;socket:JsValue;headers:JsValue;errored:JsValue;finished:boolean
 endCallbacks:JsValue[];flushError:JsValue;hasFlushError:boolean;highWaterMark:number;rejectBody:boolean
}
interface HttpRealm {incoming:JsValue;incomingPrototype:JsValue;outgoing:JsValue;outgoingPrototype:JsValue;response:JsValue;responsePrototype:JsValue;crlf:JsValue;onClose:JsValue;nop:JsValue}
const incomings=weakMapNewIntrinsic<JsObject,InState>()
const outgoings=weakMapNewIntrinsic<JsObject,OutState>()
const realms:HttpRealm[]=[]
function freshIn():InState {return {headers:jsNull(),count:0,distinct:jsUndefined(),trailers:jsNull(),trailersCount:0,trailersDistinct:jsUndefined()}}
function freshOut():OutState {return {queue:[],needDrain:false,corked:0,chunks:[],chunksLength:0,socket:jsNull(),headers:jsNull(),errored:jsNull(),finished:false,endCallbacks:[],flushError:jsNull(),hasFlushError:false,highWaterMark:65536,rejectBody:false}}
function boundary(message:string):JsValue {return jsFault('t2p: node:http '+message+' is not translated yet')}
function inOf(self:JsValue):InState {
 if(self.kind!=='object'||!weakMapHasIntrinsic(incomings,self.value)){boundary('IncomingMessage state');return freshIn()}
 return weakMapGetIntrinsic(incomings,self.value,freshIn())
}
export function jsHttpOut(self:JsValue):OutState {
 if(self.kind!=='object'||!weakMapHasIntrinsic(outgoings,self.value)){boundary('OutgoingMessage state');return freshOut()}
 return weakMapGetIntrinsic(outgoings,self.value,freshOut())
}
export function jsHttpCall(target:JsValue,key:string,args:JsValue[]):JsValue {return jsCallSource(jsGet(target,key),target,args,key,true)}
function call(target:JsValue,key:string,args:JsValue[]):JsValue {return jsCallSource(jsGet(target,key),target,args,key,true)}
function truthy(target:JsValue,key:string):boolean {return jsTruthy(jsGet(target,key))}
export function jsHttpListeners(target:JsValue,name:string):number {
 const count=call(target,'listenerCount',[jsString(name)])
 return count.kind==='number'?count.value:0
}
function nullish(value:JsValue):boolean {return value.kind==='undefined'||value.kind==='null'}
function numberOf(value:JsValue):number {return value.kind==='number'?value.value:0/0}
/** name.toLowerCase() for the ASCII header names this module compares. */
export function jsHttpLower(text:string):string {
 const units=utf16UnitsIntrinsic(text),out:number[]=[]
 let changed=false
 for(let i=0;i<units.length;i++){const upper=units[i]>=65&&units[i]<=90;if(upper)changed=true;out.push(upper?units[i]+32:units[i])}
 return changed?utf16StringIntrinsic(out,0,out.length):text
}
/** (?:^|\W)word(?:$|\W), without case, for the header expressions. */
export function jsHttpHasWord(value:string,word:string):boolean {
 const units=utf16UnitsIntrinsic(jsHttpLower(value)),find=utf16UnitsIntrinsic(word)
 for(let i=0;i+find.length<=units.length;i++){
  let same=i===0||!wordUnit(units[i-1])
  for(let k=0;same&&k<find.length;k++)if(units[i+k]!==find[k])same=false
  if(same&&(i+find.length===units.length||!wordUnit(units[i+find.length])))return true
 }
 return false
}
function wordUnit(c:number):boolean {return (c>=97&&c<=122)||(c>=65&&c<=90)||(c>=48&&c<=57)||c===95}
/** /[^\t\x20-\x7e\x80-\xff]/.test(value). */
function invalidHeaderText(value:string):boolean {
 const units=utf16UnitsIntrinsic(value)
 for(let i=0;i<units.length;i++){const c=units[i];if(!(c===9||(c>=32&&c<=126)||(c>=128&&c<=255)))return true}
 return false
}
function validateHeaderName(name:JsValue,label:string):void {
 let valid=name.kind==='string'&&name.value!==''
 if(name.kind==='string'){const units=utf16UnitsIntrinsic(name.value);for(let i=0;i<units.length;i++)if(!jsHttpTokenUnit(units[i]))valid=false}
 if(!valid)jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_HTTP_TOKEN',label+' must be a valid HTTP token ["'+jsToString(name)+'"]'))
}
function validateHeaderValue(name:JsValue,value:JsValue):void {
 if(value.kind==='undefined')jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_HTTP_INVALID_HEADER_VALUE','Invalid value "undefined" for header "'+jsToString(name)+'"'))
 if(invalidHeaderText(jsToString(value)))jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_CHAR','Invalid character in header content ["'+jsToString(name)+'"]'))
}
function headersSent(action:string):JsValue {return jsThrow(jsNodeError(jsErrorClass(),'ERR_HTTP_HEADERS_SENT','Cannot '+action+' headers after they are sent to the client'))}
function oddHeaders(value:JsValue):JsValue {return boundary('headers array of odd length (ERR_INVALID_ARG_VALUE)')}
export function jsHttpStatusText(code:number):string {
 const rows=nodeHttpStatuses()
 for(let i=0;i<rows.length;i++)if(rows[i].code===code)return rows[i].text
 return ''
}
interface CachedDate {second:number;text:string}
const dates:CachedDate[]=[]
function two(value:number):string {return value<10?'0'+jsToString(jsNumber(value)):jsToString(jsNumber(value))}
const days:string[]=['Sun','Mon','Tue','Wed','Thu','Fri','Sat']
const months:string[]=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
/** internal/http utcDate(): toUTCString, kept for the rest of its second. */
function utcDate():string {
 const now=hostWallMilliseconds(),second=floorNumber(now/1000)
 if(dates.length>0&&dates[0].second===second)return dates[0].text
 const f=dateFields(second*1000)
 const text=days[f.weekday]+', '+two(f.date)+' '+months[f.month]+' '+jsToString(jsNumber(f.year))+' '+two(f.hour)+':'+two(f.minute)+':'+two(f.second)+' GMT'
 if(dates.length>0){dates[0].second=second;dates[0].text=text}
 else dates.push({second,text})
 return text
}

// --- IncomingMessage ---
// Known names whose duplicates are dropped; cookie joins with "; ", set-cookie is
// a list and every other name joins with ", ".
const single:string[]=['age','host','from','etag','server','referer','expires','location','user-agent','retry-after','content-type','max-forwards','authorization','last-modified','content-length','if-modified-since','proxy-authorization','if-unmodified-since']
function addHeaderLine(self:JsValue,name:JsValue,value:JsValue,dest:JsValue):void {
 const field=jsHttpLower(jsToString(name))
 if(field==='set-cookie'){
  const prior=jsGet(dest,'set-cookie')
  if(prior.kind!=='undefined')call(prior,'push',[value])
  else jsSet(dest,'set-cookie',jsArrayNew([value]))
  return
 }
 let once=false
 for(let i=0;i<single.length;i++)if(single[i]===field)once=true
 const prior=jsGet(dest,field)
 if(!once){
  if(prior.kind==='string')jsSet(dest,field,jsString(prior.value+(field==='cookie'?'; ':', ')+jsToString(value)))
  else jsSet(dest,field,value)
 }else if(prior.kind==='undefined')jsSet(dest,field,value)
 else if(truthy(self,'joinDuplicateHeaders'))jsSet(dest,field,jsString(jsToString(prior)+', '+jsToString(value)))
}
function addDistinct(name:JsValue,value:JsValue,dest:JsValue):void {
 const field=jsHttpLower(jsToString(name)),prior=jsGet(dest,field)
 if(!jsTruthy(prior))jsSet(dest,field,jsArrayNew([value]))
 else call(prior,'push',[value])
}
function nullObject():JsValue {
 const value=jsObjectNew()
 if(value.kind==='object')value.value.proto=jsNull()
 return value
}
function headerGetter(self:JsValue,key:string):JsValue {
 const s=inOf(self),trailers=key==='trailers'||key==='trailersDistinct',distinct=key==='headersDistinct'||key==='trailersDistinct'
 const known=key==='headers'?s.headers:key==='trailers'?s.trailers:key==='headersDistinct'?s.distinct:s.trailersDistinct
 if(jsTruthy(known))return known
 const dest=distinct?nullObject():jsObjectNew()
 headerSetter(self,key,dest)
 const source=jsGet(self,trailers?'rawTrailers':'rawHeaders'),count=trailers?s.trailersCount:s.count
 for(let n=0;n<count;n+=2)call(self,distinct?'_addHeaderLineDistinct':'_addHeaderLine',[jsGetIndex(source,n),jsGetIndex(source,n+1),dest])
 return dest
}
function headerSetter(self:JsValue,key:string,value:JsValue):void {
 const s=inOf(self)
 if(key==='headers')s.headers=value
 else if(key==='trailers')s.trailers=value
 else if(key==='headersDistinct')s.distinct=value
 else s.trailersDistinct=value
}
function addHeaderLines(self:JsValue,headers:JsValue,n:number):void {
 if(nullish(headers)||jsArrayLength(headers)===0)return
 const s=inOf(self),complete=truthy(self,'complete')
 jsSet(self,complete?'rawTrailers':'rawHeaders',headers)
 if(complete)s.trailersCount=n
 else s.count=n
 const dest=complete?s.trailers:s.headers
 if(jsTruthy(dest))for(let i=0;i<n;i+=2)call(self,'_addHeaderLine',[jsGetIndex(headers,i),jsGetIndex(headers,i+1),dest])
}
export function jsHttpReadStart(socket:JsValue):void {
 if(jsTruthy(socket)&&!truthy(socket,'_paused')&&truthy(socket,'readable'))call(socket,'resume',[])
}
function constructIncoming(self:JsValue,socket:JsValue):JsValue {
 let options:JsValue=jsUndefined()
 if(jsTruthy(socket)){options=jsObjectNew();jsSet(options,'highWaterMark',jsGet(socket,'readableHighWaterMark'))}
 jsCallSource(jsNodeReadable(),self,[options],'Readable',true)
 if(self.kind==='object')weakMapSetIntrinsic(incomings,self.value,freshIn())
 // Skips the read that Readable would schedule; _read turns it off again.
 jsNodeReadableState(self).readingMore=true
 jsSet(self,'socket',socket)
 jsSet(self,'httpVersionMajor',jsNull());jsSet(self,'httpVersionMinor',jsNull());jsSet(self,'httpVersion',jsNull())
 jsSet(self,'complete',jsBoolean(false))
 jsSet(self,'rawHeaders',jsArrayNew([]));jsSet(self,'rawTrailers',jsArrayNew([]))
 jsSet(self,'joinDuplicateHeaders',jsBoolean(false));jsSet(self,'aborted',jsBoolean(false))
 jsSet(self,'upgrade',jsNull());jsSet(self,'url',jsString(''));jsSet(self,'method',jsNull())
 jsSet(self,'statusCode',jsNull());jsSet(self,'statusMessage',jsNull());jsSet(self,'client',socket)
 jsSet(self,'_consuming',jsBoolean(false));jsSet(self,'_dumped',jsBoolean(false))
 return jsUndefined()
}
function incomingError(self:JsValue,error:JsValue,cb:JsValue):void {
 if(jsHttpListeners(self,'error')===0)jsCallSource(cb,jsUndefined(),[],'cb',true)
 else jsCallSource(cb,jsUndefined(),[error],'cb',true)
}
/** finished(socket, callback) for a socket that is being destroyed: its first
 * 'error' or its 'close', whose premature-close error the caller discards. */
function whenDestroyed(socket:JsValue,done:(error:JsValue)=>void):void {
 const listeners:JsValue[]=[],called:boolean[]=[]
 const settle=(error:JsValue):void=>{
  if(called.length>0)return
  called.push(true)
  call(socket,'removeListener',[jsString('close'),listeners[0]])
  call(socket,'removeListener',[jsString('error'),listeners[1]])
  done(error)
 }
 listeners.push(jsFunctionWithArity('onclose',0,(self:JsValue,args:JsValue[]):JsValue=>{settle(jsUndefined());return jsUndefined()}))
 listeners.push(jsFunctionWithArity('onerror',1,(self:JsValue,args:JsValue[]):JsValue=>{settle(jsArg(args,0));return jsUndefined()}))
 call(socket,'on',[jsString('error'),listeners[1]])
 call(socket,'on',[jsString('close'),listeners[0]])
}
function destroyIncoming(self:JsValue,err:JsValue,cb:JsValue):void {
 if(!truthy(self,'readableEnded')||!truthy(self,'complete')){
  jsSet(self,'aborted',jsBoolean(true))
  call(self,'emit',[jsString('aborted')])
 }
 const socket=jsGet(self,'socket')
 if(jsTruthy(socket)&&!truthy(socket,'destroyed')&&truthy(self,'aborted')){
  call(socket,'destroy',[err])
  whenDestroyed(socket,(e:JsValue):void=>jsNodeNextTick(():void=>incomingError(self,jsTruthy(e)?e:err,cb)))
 }else jsNodeNextTick(():void=>incomingError(self,err,cb))
}
function incomingMember(key:string,self:JsValue,args:JsValue[]):JsValue {
 if(key==='_read'){
  if(!truthy(self,'_consuming')){jsNodeReadableState(self).readingMore=false;jsSet(self,'_consuming',jsBoolean(true))}
  const socket=jsGet(self,'socket')
  // We actually do almost nothing here: the parser pushes; this restarts a paused socket.
  if(truthy(socket,'readable'))jsHttpReadStart(socket)
  return jsUndefined()
 }
 if(key==='_destroy'){destroyIncoming(self,jsArg(args,0),jsArg(args,1));return jsUndefined()}
 if(key==='_addHeaderLines'){addHeaderLines(self,jsArg(args,0),numberOf(jsArg(args,1)));return jsUndefined()}
 if(key==='_addHeaderLine'){addHeaderLine(self,jsArg(args,0),jsArg(args,1),jsArg(args,2));return jsUndefined()}
 if(key==='_addHeaderLineDistinct'){addDistinct(jsArg(args,0),jsArg(args,1),jsArg(args,2));return jsUndefined()}
 if(key==='setTimeout'){
  if(jsTruthy(jsArg(args,1)))call(self,'on',[jsString('timeout'),jsArg(args,1)])
  call(jsGet(self,'socket'),'setTimeout',[jsArg(args,0)])
  return self
 }
 if(key==='_dump'){
  // Not all of the body was read: discard the rest so the next request can come.
  if(!truthy(self,'_dumped')){jsSet(self,'_dumped',jsBoolean(true));call(self,'removeAllListeners',[jsString('data')]);call(self,'resume',[])}
  return jsUndefined()
 }
 if(key==='_dumpAndCloseReadable'){
  const s=jsNodeReadableState(self)
  jsSet(self,'_dumped',jsBoolean(true))
  s.ended=true;s.endEmitted=true;s.destroyed=true;s.closed=true;s.closeEmitted=true
  return jsUndefined()
 }
 return boundary('IncomingMessage.prototype.'+key)
}

// --- OutgoingMessage ---
function constructOutgoing(self:JsValue,options:JsValue):void {
 const r=realm()
 jsCallSource(jsNodeStream(),self,[],'Stream',true)
 const s=freshOut()
 if(self.kind==='object')weakMapSetIntrinsic(outgoings,self.value,s)
 // outputData: Object.keys order is kept, its entries stay in the record.
 jsSet(self,'outputData',jsHostObject(jsNull(),'OutgoingMessage outputData',[],false))
 jsSet(self,'outputSize',jsNumber(0))
 jsSet(self,'writable',jsBoolean(true));jsSet(self,'destroyed',jsBoolean(false))
 jsSet(self,'_last',jsBoolean(false));jsSet(self,'chunkedEncoding',jsBoolean(false));jsSet(self,'shouldKeepAlive',jsBoolean(true))
 jsSet(self,'maxRequestsOnConnectionReached',jsBoolean(false));jsSet(self,'_defaultKeepAlive',jsBoolean(true));jsSet(self,'useChunkedEncodingByDefault',jsBoolean(true))
 jsSet(self,'sendDate',jsBoolean(false))
 jsSet(self,'_removedConnection',jsBoolean(false));jsSet(self,'_removedContLen',jsBoolean(false));jsSet(self,'_removedTE',jsBoolean(false))
 jsSet(self,'strictContentLength',jsBoolean(false))
 jsSet(self,'_contentLength',jsNull());jsSet(self,'_hasBody',jsBoolean(true));jsSet(self,'_trailer',jsString(''))
 jsSet(self,'finished',jsBoolean(false));jsSet(self,'_headerSent',jsBoolean(false));jsSet(self,'_closed',jsBoolean(false))
 jsSet(self,'_header',jsNull());jsSet(self,'_keepAliveTimeout',jsNumber(0));jsSet(self,'_onPendingData',r.nop)
 if(!nullish(options)){
  const mark=jsGet(options,'highWaterMark')
  if(!nullish(mark))s.highWaterMark=numberOf(mark)
  s.rejectBody=jsTruthy(jsGet(options,'rejectNonStandardBodyWrites'))
 }
}
function outputSize(self:JsValue,size:number):void {jsSet(self,'outputSize',jsNumber(size))}
function writableLength(self:JsValue,s:OutState):number {
 return numberOf(jsGet(self,'outputSize'))+s.chunksLength+(jsTruthy(s.socket)?numberOf(jsGet(s.socket,'writableLength')):0)
}
function lengthOf(chunk:JsValue):number {return numberOf(jsGet(chunk,'length'))}
/** Buffer.byteLength(chunk, encoding), or the byteLength of a view. */
function byteLength(chunk:JsValue,encoding:JsValue):number {
 if(chunk.kind!=='string')return numberOf(jsGet(chunk,'byteLength'))
 if(nullish(encoding)||(encoding.kind==='string'&&(encoding.value==='utf8'||encoding.value==='utf-8')))return utf8Encode(chunk.value).length
 if(encoding.kind==='string'&&(encoding.value==='latin1'||encoding.value==='ascii'))return utf16UnitsIntrinsic(chunk.value).length
 return numberOf(boundary('a body string in an encoding other than utf8, latin1 or ascii'))
}
function send(self:JsValue,source:JsValue,encoding:JsValue,callback:JsValue,size:JsValue):JsValue {
 let data=source
 const s=jsHttpOut(self),header=jsGet(self,'_header')
 // The first body bytes carry the header block, which reduces TCP packets.
 if(!truthy(self,'_headerSent')&&header.kind!=='null'){
  const plain=!jsTruthy(encoding)||(encoding.kind==='string'&&(encoding.value==='utf8'||encoding.value==='latin1'))
  if(data.kind==='string'&&plain)data=jsString(jsToString(header)+data.value)
  else{
   const queue:ChunkEntry[]=[{chunk:header,encoding:jsString('latin1'),callback:jsNull()}]
   for(let i=0;i<s.queue.length;i++)queue.push(s.queue[i])
   s.queue=queue
   const length=lengthOf(header)
   outputSize(self,numberOf(jsGet(self,'outputSize'))+length)
   call(self,'_onPendingData',[jsNumber(length)])
  }
  jsSet(self,'_headerSent',jsBoolean(true))
 }
 return call(self,'_writeRaw',[data,encoding,callback,size])
}
function writeRaw(self:JsValue,args:JsValue[]):JsValue {
 const s=jsHttpOut(self),conn=s.socket,data=jsArg(args,0)
 let encoding=jsArg(args,1),callback=jsArg(args,2)
 if(!nullish(conn)&&truthy(conn,'destroyed'))return jsBoolean(false)
 if(jsTypeof(encoding)==='function'){callback=encoding;encoding=jsNull()}
 if(jsTruthy(conn)&&sameObject(jsGet(conn,'_httpMessage'),self)&&truthy(conn,'writable')){
  if(s.queue.length>0)call(self,'_flushOutput',[conn])
  return call(conn,'write',[data,encoding,callback])
 }
 s.queue.push({chunk:data,encoding,callback})
 const length=lengthOf(data)
 outputSize(self,numberOf(jsGet(self,'outputSize'))+length)
 call(self,'_onPendingData',[jsNumber(length)])
 return jsBoolean(numberOf(jsGet(self,'outputSize'))<s.highWaterMark)
}
function sameObject(left:JsValue,right:JsValue):boolean {return left.kind==='object'&&right.kind==='object'&&left.value===right.value}

// The header names _storeHeader reacts to, and the block being built.
interface StoreState {connection:boolean;contLen:boolean;te:boolean;date:boolean;expect:boolean;trailer:boolean;header:string}
function storeOne(self:JsValue,state:StoreState,key:JsValue,value:JsValue,validate:boolean):void {
 if(validate)validateHeaderValue(key,value)
 const text=jsToString(value)
 state.header+=jsToString(key)+': '+text+'\r\n'
 const field=jsHttpLower(jsToString(key))
 if(field==='connection'){
  state.connection=true
  jsSet(self,'_removedConnection',jsBoolean(false))
  if(jsHttpHasWord(text,'close'))jsSet(self,'_last',jsBoolean(true))
  else jsSet(self,'shouldKeepAlive',jsBoolean(true))
 }else if(field==='transfer-encoding'){
  state.te=true
  jsSet(self,'_removedTE',jsBoolean(false))
  if(jsHttpHasWord(text,'chunked'))jsSet(self,'chunkedEncoding',jsBoolean(true))
 }else if(field==='content-length'){
  state.contLen=true
  jsSet(self,'_contentLength',jsNumber(jsToNumber(value)))
  jsSet(self,'_removedContLen',jsBoolean(false))
 }else if(field==='date')state.date=true
 else if(field==='expect')state.expect=true
 else if(field==='trailer')state.trailer=true
 else if(field==='keep-alive')jsSet(self,'_defaultKeepAlive',jsBoolean(false))
}
function processHeader(self:JsValue,state:StoreState,key:JsValue,value:JsValue,validate:boolean):void {
 if(validate)validateHeaderName(key,'Header name')
 const field=jsHttpLower(jsToString(key))
 if(field==='content-disposition'&&truthy(self,'_contentLength')){boundary('a content-disposition header after a known content length');return}
 if(jsIsArray(value)){
  const count=jsArrayLength(value)
  if(count<2||field!=='cookie'){for(let i=0;i<count;i++)storeOne(self,state,key,jsGetIndex(value,i),validate);return}
  // Multiple Cookie values share one line (RFC 6265, 5.4).
  storeOne(self,state,key,call(value,'join',[jsString('; ')]),validate)
  return
 }
 storeOne(self,state,key,value,validate)
}
/** for (const key in value): the enumerable keys, own first. */
function keysIn(value:JsValue,own:boolean):string[] {
 const keys:string[]=[],cursor=jsForInStart(value)
 for(;;){
  if(!jsForInNext(cursor))break
  const key=jsToString(jsForInValue(cursor))
  if(!own||jsHasOwnProperty(value,key))keys.push(key)
 }
 return keys
}
function storeHeader(self:JsValue,firstLine:JsValue,headers:JsValue):JsValue {
 const s=jsHttpOut(self)
 const state:StoreState={connection:false,contLen:false,te:false,date:false,expect:false,trailer:false,header:jsToString(firstLine)}
 if(jsTruthy(headers)){
  if(sameObject(headers,s.headers)){
   const keys=keysIn(headers,false)
   for(let i=0;i<keys.length;i++){const entry=jsGet(headers,keys[i]);processHeader(self,state,jsGetIndex(entry,0),jsGetIndex(entry,1),false)}
  }else if(jsIsArray(headers)){
   const count=jsArrayLength(headers)
   if(count>0&&jsIsArray(jsGetIndex(headers,0))){
    for(let i=0;i<count;i++){const entry=jsGetIndex(headers,i);processHeader(self,state,jsGetIndex(entry,0),jsGetIndex(entry,1),true)}
   }else{
    if(count%2!==0)return oddHeaders(headers)
    for(let n=0;n<count;n+=2)processHeader(self,state,jsGetIndex(headers,n),jsGetIndex(headers,n+1),true)
   }
  }else{
   const keys=keysIn(headers,true)
   for(let i=0;i<keys.length;i++)processHeader(self,state,jsString(keys[i]),jsGet(headers,keys[i]),true)
  }
 }
 if(truthy(self,'sendDate')&&!state.date)state.header+='Date: '+utcDate()+'\r\n'
 const status=jsGet(self,'statusCode')
 if(truthy(self,'chunkedEncoding')&&status.kind==='number'&&(status.value===204||status.value===304)){
  // These responses must not have a body, so the connection cannot be reused.
  jsSet(self,'chunkedEncoding',jsBoolean(false));jsSet(self,'shouldKeepAlive',jsBoolean(false))
 }
 if(truthy(self,'_removedConnection'))jsSet(self,'_last',jsBoolean(!truthy(self,'shouldKeepAlive')))
 else if(!state.connection){
  const keep=truthy(self,'shouldKeepAlive')&&(state.contLen||truthy(self,'useChunkedEncodingByDefault')||truthy(self,'agent'))
  if(keep&&truthy(self,'maxRequestsOnConnectionReached'))state.header+='Connection: close\r\n'
  else if(keep){
   state.header+='Connection: keep-alive\r\n'
   const timeout=jsGet(self,'_keepAliveTimeout')
   if(jsTruthy(timeout)&&truthy(self,'_defaultKeepAlive')){
    const max=jsGet(self,'_maxRequestsPerSocket')
    state.header+='Keep-Alive: timeout='+jsToString(jsNumber(floorNumber(numberOf(timeout)/1000)))+(jsToInt32(max)>0?', max='+jsToString(max):'')+'\r\n'
   }
  }else{jsSet(self,'_last',jsBoolean(true));state.header+='Connection: close\r\n'}
 }
 if(!state.contLen&&!state.te){
  const known=jsGet(self,'_contentLength')
  if(!truthy(self,'_hasBody'))jsSet(self,'chunkedEncoding',jsBoolean(false))
  else if(!truthy(self,'useChunkedEncodingByDefault'))jsSet(self,'_last',jsBoolean(true))
  else if(!state.trailer&&!truthy(self,'_removedContLen')&&known.kind==='number')state.header+='Content-Length: '+jsToString(known)+'\r\n'
  else if(!truthy(self,'_removedTE')){state.header+='Transfer-Encoding: chunked\r\n';jsSet(self,'chunkedEncoding',jsBoolean(true))}
  else jsSet(self,'_last',jsBoolean(true))
 }
 // Trailers need chunked transfer coding.
 if(!truthy(self,'chunkedEncoding')&&state.trailer)return jsThrow(jsNodeError(jsErrorClass(),'ERR_HTTP_TRAILER_INVALID','Trailers are invalid with this transfer encoding'))
 jsSet(self,'_header',jsString(state.header+'\r\n'));jsSet(self,'_headerSent',jsBoolean(false))
 // Headers are sent at once with Expect, so the peer can answer.
 if(state.expect)call(self,'_send',[jsString('')])
 return jsUndefined()
}
function setHeader(self:JsValue,name:JsValue,value:JsValue):JsValue {
 if(truthy(self,'_header'))return headersSent('set')
 validateHeaderName(name,'Header name')
 validateHeaderValue(name,value)
 const s=jsHttpOut(self)
 if(s.headers.kind==='null')s.headers=nullObject()
 jsSet(s.headers,jsHttpLower(jsToString(name)),jsArrayNew([name,value]))
 return self
}
function appendHeader(self:JsValue,name:JsValue,value:JsValue):JsValue {
 if(truthy(self,'_header'))return headersSent('append')
 validateHeaderName(name,'Header name')
 validateHeaderValue(name,value)
 const s=jsHttpOut(self),field=jsHttpLower(jsToString(name))
 const entry=s.headers.kind==='null'?jsUndefined():jsGet(s.headers,field)
 if(!jsTruthy(entry))return call(self,'setHeader',[name,value])
 if(!jsIsArray(jsGetIndex(entry,1)))jsSet(entry,'1',jsArrayNew([jsGetIndex(entry,1)]))
 const existing=jsGetIndex(entry,1)
 if(jsIsArray(value)){const count=jsArrayLength(value);for(let i=0;i<count;i++)call(existing,'push',[jsGetIndex(value,i)])}
 else call(existing,'push',[value])
 return self
}
function headerName(name:JsValue):string {
 if(name.kind!=='string'){jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "name" argument must be of type string. Received '+jsNodeReceived(name)));return ''}
 return jsHttpLower(name.value)
}
function removeHeader(self:JsValue,name:JsValue):JsValue {
 const key=headerName(name),s=jsHttpOut(self)
 if(truthy(self,'_header'))return headersSent('remove')
 if(key==='connection')jsSet(self,'_removedConnection',jsBoolean(true))
 else if(key==='content-length')jsSet(self,'_removedContLen',jsBoolean(true))
 else if(key==='transfer-encoding')jsSet(self,'_removedTE',jsBoolean(true))
 else if(key==='date')jsSet(self,'sendDate',jsBoolean(false))
 if(s.headers.kind!=='null')jsDelete(s.headers,key)
 return jsUndefined()
}
/** getHeaders, getHeaderNames, getRawHeaderNames and _renderHeaders. */
function listHeaders(self:JsValue,key:string):JsValue {
 const s=jsHttpOut(self),names:JsValue[]=[],none:string[]=[],keys=s.headers.kind==='null'?none:keysIn(s.headers,true)
 const out=key==='getHeaders'?nullObject():jsObjectNew()
 for(let i=0;i<keys.length;i++){
  const entry=jsGet(s.headers,keys[i])
  if(key==='getHeaders')jsSet(out,keys[i],jsGetIndex(entry,1))
  else if(key==='_renderHeaders')jsSet(out,jsToString(jsGetIndex(entry,0)),jsGetIndex(entry,1))
  else names.push(key==='getHeaderNames'?jsString(keys[i]):jsGetIndex(entry,0))
 }
 return key==='getHeaders'||key==='_renderHeaders'?out:jsArrayNew(names)
}
function invoke(callback:JsValue,args:JsValue[]):void {jsCallSource(callback,jsUndefined(),args,'callback',true)}
/** onError(): the callback, then 'error' unless the message was destroyed. */
function messageError(self:JsValue,err:JsValue,callback:JsValue):void {
 if(truthy(self,'destroyed'))return
 jsNodeNextTick(():void=>{
  invoke(callback,[err])
  if(jsTypeof(jsGet(self,'emit'))==='function'&&!truthy(self,'destroyed'))call(self,'emit',[jsString('error'),err])
 })
}
function writeAfterEnd():JsValue {return jsNodeError(jsErrorClass(),'ERR_STREAM_WRITE_AFTER_END','write after end')}
/** write_(msg, chunk, encoding, callback, fromEnd). */
function writeBody(self:JsValue,chunk:JsValue,encoding:JsValue,given:JsValue,fromEnd:boolean):JsValue {
 const r=realm(),s=jsHttpOut(self),callback=jsTypeof(given)==='function'?given:r.nop
 if(chunk.kind==='null')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_STREAM_NULL_VALUES','May not write null values to stream'))
 if(chunk.kind!=='string'&&!(chunk.kind==='object'&&jsNodeIsByteView(chunk)))
  return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "chunk" argument must be of type string or an instance of Buffer or Uint8Array. Received '+jsNodeReceived(chunk)))
 if(truthy(self,'finished')||truthy(self,'destroyed')){
  const err=truthy(self,'finished')?writeAfterEnd():jsNodeError(jsErrorClass(),'ERR_STREAM_DESTROYED','Cannot call write after a stream was destroyed')
  if(!truthy(self,'destroyed'))messageError(self,err,callback)
  else jsNodeNextTick(():void=>invoke(callback,[err]))
  return jsBoolean(false)
 }
 if(truthy(self,'strictContentLength'))return boundary('strictContentLength')
 if(!truthy(self,'_header')){
  if(fromEnd)jsSet(self,'_contentLength',jsNumber(byteLength(chunk,encoding)))
  call(self,'_implicitHeader',[])
 }
 if(!truthy(self,'_hasBody')){
  if(s.rejectBody)return jsThrow(jsNodeError(jsErrorClass(),'ERR_HTTP_BODY_NOT_ALLOWED','Adding content for this request method or response status is not allowed.'))
  jsNodeNextTick(():void=>invoke(callback,[]))
  return jsBoolean(true)
 }
 const socket=jsGet(self,'socket')
 if(!fromEnd&&jsTruthy(socket)&&!truthy(socket,'writableCorked')){
  call(socket,'cork',[])
  jsNodeNextTick(():void=>{call(socket,'uncork',[])})
 }
 if(truthy(self,'chunkedEncoding')&&lengthOf(chunk)!==0){
  const len=byteLength(chunk,encoding)
  if(s.corked>0&&truthy(self,'_headerSent')){
   s.chunks.push({chunk,encoding,callback})
   s.chunksLength+=len
   return jsBoolean(s.chunksLength<s.highWaterMark)
  }
  call(self,'_send',[jsString(hex(len)),jsString('latin1'),jsNull()])
  call(self,'_send',[r.crlf,jsNull(),jsNull()])
  call(self,'_send',[chunk,encoding,jsNull(),jsNumber(len)])
  return call(self,'_send',[r.crlf,jsNull(),callback])
 }
 return call(self,'_send',[chunk,encoding,callback])
}
function hex(value:number):string {
 const units:number[]=[]
 let rest=value
 do{const digit=rest%16;units.push(digit<10?48+digit:87+digit);rest=(rest-digit)/16}while(rest>0)
 const out:number[]=[]
 for(let i=units.length-1;i>=0;i--)out.push(units[i])
 return utf16StringIntrinsic(out,0,out.length)
}
function uncork(self:JsValue):void {
 const s=jsHttpOut(self)
 s.corked--
 if(jsTruthy(s.socket))call(s.socket,'uncork',[])
 if(s.corked!==0||s.chunks.length===0)return
 const chunks=s.chunks,callbacks:JsValue[]=[]
 call(self,'_send',[jsString(hex(s.chunksLength)),jsString('latin1'),jsNull()])
 call(self,'_send',[realm().crlf,jsNull(),jsNull()])
 for(let i=0;i<chunks.length;i++){
  call(self,'_send',[chunks[i].chunk,chunks[i].encoding,jsNull()])
  if(jsTruthy(chunks[i].callback))callbacks.push(chunks[i].callback)
 }
 call(self,'_send',[realm().crlf,jsNull(),callbacks.length===0?jsNull():jsFunctionWithArity('',1,(me:JsValue,args:JsValue[]):JsValue=>{
  for(let i=0;i<callbacks.length;i++)invoke(callbacks[i],[jsArg(args,0)])
  return jsUndefined()
 })])
 s.chunks=[];s.chunksLength=0
 if(s.needDrain&&writableLength(self,s)===0){s.needDrain=false;call(self,'emit',[jsString('drain')])}
}
function flushEndCallbacks(s:OutState,err:JsValue):void {
 const callbacks=s.endCallbacks
 s.endCallbacks=[]
 for(let i=0;i<callbacks.length;i++)invoke(callbacks[i],[err])
}
function queueEndCallback(s:OutState,callback:JsValue):void {
 if(s.finished){invoke(callback,[jsNodeError(jsErrorClass(),'ERR_STREAM_ALREADY_FINISHED','Cannot call end after a stream was finished')]);return}
 if(s.hasFlushError){const error=s.flushError;jsNodeNextTick(():void=>invoke(callback,[error]));return}
 s.endCallbacks.push(callback)
}
function onFinish(self:JsValue,err:JsValue):void {
 const s=jsHttpOut(self),socket=s.socket,conn=jsTruthy(socket)
 if(jsTruthy(err)||jsTruthy(s.errored)||(conn&&truthy(socket,'errored'))||(conn&&truthy(socket,'_hadError'))){
  let failure=err
  if(nullish(failure))failure=s.errored
  if(nullish(failure)&&conn)failure=jsGet(socket,'errored')
  if(nullish(failure))failure=jsNodeError(jsErrorClass(),'ERR_STREAM_DESTROYED','Cannot call end after a stream was destroyed')
  s.flushError=failure;s.hasFlushError=true
  flushEndCallbacks(s,failure)
  return
 }
 s.finished=true
 flushEndCallbacks(s,jsNull())
 call(self,'emit',[jsString('finish')])
}
function endMessage(self:JsValue,args:JsValue[]):JsValue {
 const s=jsHttpOut(self)
 let chunk=jsArg(args,0),encoding=jsArg(args,1),callback=jsArg(args,2)
 if(jsTypeof(chunk)==='function'){callback=chunk;chunk=jsNull();encoding=jsNull()}
 else if(jsTypeof(encoding)==='function'){callback=encoding;encoding=jsNull()}
 const finish=jsFunctionWithArity('bound onFinish',1,(me:JsValue,values:JsValue[]):JsValue=>{onFinish(self,jsArg(values,0));return jsUndefined()})
 let attached=false
 if(jsTruthy(chunk)){
  if(truthy(self,'finished')){messageError(self,writeAfterEnd(),jsTypeof(callback)==='function'?callback:realm().nop);return self}
  if(jsTruthy(s.socket))call(s.socket,'cork',[])
  // maybePrepareFinalChunk: a body of known length carries the finish callback.
  if((chunk.kind==='string'||(chunk.kind==='object'&&jsNodeIsByteView(chunk)))&&!truthy(self,'destroyed')&&!truthy(self,'strictContentLength')){
   if(!truthy(self,'_header')){jsSet(self,'_contentLength',jsNumber(byteLength(chunk,encoding)));call(self,'_implicitHeader',[])}
   attached=truthy(self,'_header')&&truthy(self,'_hasBody')&&!truthy(self,'chunkedEncoding')
  }
  if(attached&&jsTypeof(callback)==='function'){queueEndCallback(s,callback);callback=jsUndefined()}
  writeBody(self,chunk,encoding,attached?finish:jsNull(),true)
 }else if(truthy(self,'finished')){
  if(jsTypeof(callback)==='function')queueEndCallback(s,callback)
  return self
 }else if(!truthy(self,'_header')){
  if(jsTruthy(s.socket))call(s.socket,'cork',[])
  jsSet(self,'_contentLength',jsNumber(0))
  call(self,'_implicitHeader',[])
 }
 if(jsTypeof(callback)==='function')queueEndCallback(s,callback)
 if(!attached){
  if(truthy(self,'_hasBody')&&truthy(self,'chunkedEncoding'))call(self,'_send',[jsString('0\r\n'+jsToString(jsGet(self,'_trailer'))+'\r\n'),jsString('latin1'),finish])
  else if(!truthy(self,'_headerSent')||writableLength(self,s)!==0||jsTruthy(chunk))call(self,'_send',[jsString(''),jsString('latin1'),finish])
  else jsNodeNextTick(():void=>{invoke(finish,[])})
 }
 if(jsTruthy(s.socket)){jsNodeWritableSetCorked(s.socket,1);call(s.socket,'uncork',[])}
 s.corked=1
 call(self,'uncork',[])
 jsSet(self,'finished',jsBoolean(true))
 // There is the first message on the outgoing queue, and everything was sent.
 if(s.queue.length===0&&jsTruthy(s.socket)&&sameObject(jsGet(s.socket,'_httpMessage'),self))call(self,'_finish',[])
 return self
}
function flushOutput(self:JsValue,socket:JsValue):JsValue {
 const s=jsHttpOut(self)
 if(s.queue.length===0)return jsUndefined()
 const queue=s.queue
 call(socket,'cork',[])
 let result:JsValue=jsUndefined()
 for(let i=0;i<queue.length;i++)result=call(socket,'write',[queue[i].chunk,queue[i].encoding,queue[i].callback])
 call(socket,'uncork',[])
 s.queue=[]
 call(self,'_onPendingData',[jsNumber(-numberOf(jsGet(self,'outputSize')))])
 outputSize(self,0)
 return result
}
function addTrailers(self:JsValue,headers:JsValue):JsValue {
 const keys=keysIn(headers,true),list=jsIsArray(headers)
 let trailer=''
 jsSet(self,'_trailer',jsString(''))
 for(let i=0;i<keys.length;i++){
  const entry=jsGet(headers,keys[i]),field=list?jsGetIndex(entry,0):jsString(keys[i])
  const value=list?jsGetIndex(entry,1):entry,values:JsValue[]=[]
  validateHeaderName(field,'Trailer name')
  if(jsIsArray(value)){const count=jsArrayLength(value);for(let k=0;k<count;k++)values.push(jsGetIndex(value,k))}
  else values.push(value)
  for(let k=0;k<values.length;k++){
   if(invalidHeaderText(jsToString(values[k])))return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_CHAR','Invalid character in trailer content ["'+jsToString(field)+'"]'))
   trailer+=jsToString(field)+': '+jsToString(values[k])+'\r\n'
  }
  jsSet(self,'_trailer',jsString(trailer))
 }
 return jsUndefined()
}
export function jsHttpEmitClose(self:JsValue):void {
 if(truthy(self,'_closed'))return
 jsSet(self,'destroyed',jsBoolean(true));jsSet(self,'_closed',jsBoolean(true))
 call(self,'emit',[jsString('close')])
}
function setHeadersFrom(self:JsValue,headers:JsValue):JsValue {
 if(truthy(self,'_header'))return headersSent('set')
 if(!jsTruthy(headers)||jsIsArray(headers)||jsTypeof(jsGet(headers,'keys'))!=='function'||jsTypeof(jsGet(headers,'get'))!=='function')
  return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "headers" argument must be an instance of Headers or Map. Received '+jsNodeReceived(headers)))
 const cookies:JsValue[]=[]
 // forEach visits a Headers or Map in its iteration order.
 call(headers,'forEach',[jsFunctionWithArity('',2,(me:JsValue,args:JsValue[]):JsValue=>{
  const value=jsArg(args,0),key=jsArg(args,1)
  if(key.kind==='string'&&key.value==='set-cookie'){
   if(jsIsArray(value)){const count=jsArrayLength(value);for(let i=0;i<count;i++)cookies.push(jsGetIndex(value,i))}
   else cookies.push(value)
  }else call(self,'setHeader',[key,value])
  return jsUndefined()
 })])
 if(cookies.length>0)call(self,'setHeader',[jsString('set-cookie'),jsArrayNew(cookies)])
 return self
}
function outgoingMember(key:string,self:JsValue,args:JsValue[]):JsValue {
 const first=jsArg(args,0)
 if(key==='write'){
  let encoding=jsArg(args,1),callback=jsArg(args,2)
  if(jsTypeof(encoding)==='function'){callback=encoding;encoding=jsNull()}
  const result=writeBody(self,first,encoding,callback,false)
  if(!jsTruthy(result))jsHttpOut(self).needDrain=true
  return result
 }
 if(key==='end')return endMessage(self,args)
 if(key==='_send')return send(self,first,jsArg(args,1),jsArg(args,2),jsArg(args,3))
 if(key==='_writeRaw')return writeRaw(self,args)
 if(key==='_storeHeader')return storeHeader(self,first,jsArg(args,1))
 if(key==='setHeader')return setHeader(self,first,jsArg(args,1))
 if(key==='setHeaders')return setHeadersFrom(self,first)
 if(key==='appendHeader')return appendHeader(self,first,jsArg(args,1))
 if(key==='getHeader'||key==='hasHeader'){
  const field=headerName(first),s=jsHttpOut(self)
  const entry=s.headers.kind==='null'?jsUndefined():jsGet(s.headers,field)
  if(key==='hasHeader')return jsBoolean(jsTruthy(entry))
  return nullish(entry)?jsUndefined():jsGetIndex(entry,1)
 }
 if(key==='_renderHeaders'&&truthy(self,'_header'))return headersSent('render')
 if(key==='getHeaders'||key==='getHeaderNames'||key==='getRawHeaderNames'||key==='_renderHeaders')return listHeaders(self,key)
 if(key==='removeHeader')return removeHeader(self,first)
 if(key==='_implicitHeader')return jsThrow(jsNodeError(jsErrorClass(),'ERR_METHOD_NOT_IMPLEMENTED','The _implicitHeader() method is not implemented'))
 if(key==='cork'){const s=jsHttpOut(self);s.corked++;if(jsTruthy(s.socket))call(s.socket,'cork',[]);return jsUndefined()}
 if(key==='uncork'){uncork(self);return jsUndefined()}
 if(key==='setTimeout'){
  if(jsTruthy(jsArg(args,1)))call(self,'on',[jsString('timeout'),jsArg(args,1)])
  const s=jsHttpOut(self)
  if(jsTruthy(s.socket))call(s.socket,'setTimeout',[first])
  else call(self,'once',[jsString('socket'),jsFunctionWithArity('socketSetTimeoutOnConnect',1,(me:JsValue,values:JsValue[]):JsValue=>{call(jsArg(values,0),'setTimeout',[first]);return jsUndefined()})])
  return self
 }
 if(key==='destroy'){
  if(truthy(self,'destroyed'))return self
  const s=jsHttpOut(self)
  jsSet(self,'destroyed',jsBoolean(true))
  s.errored=first
  if(jsTruthy(s.socket))call(s.socket,'destroy',[first])
  else jsNodeNextTick(():void=>{if(!truthy(self,'_closed')){jsSet(self,'_closed',jsBoolean(true));call(self,'emit',[jsString('close')])}})
  return self
 }
 if(key==='addTrailers')return addTrailers(self,first)
 if(key==='_finish'){call(self,'emit',[jsString('prefinish')]);return jsUndefined()}
 if(key==='_flush'){
  const s=jsHttpOut(self),socket=s.socket
  if(!jsTruthy(socket)||!truthy(socket,'writable'))return jsUndefined()
  // Everything queued before the socket was assigned goes out now.
  const result=call(self,'_flushOutput',[socket])
  if(truthy(self,'finished'))call(self,'_finish',[])
  else if(s.needDrain&&!(result.kind==='boolean'&&!result.value)){s.needDrain=false;call(self,'emit',[jsString('drain')])}
  return jsUndefined()
 }
 if(key==='_flushOutput')return flushOutput(self,first)
 if(key==='flushHeaders'){if(!truthy(self,'_header'))call(self,'_implicitHeader',[]);call(self,'_send',[jsString('')]);return jsUndefined()}
 if(key==='pipe'){call(self,'emit',[jsString('error'),jsNodeError(jsErrorClass(),'ERR_STREAM_CANNOT_PIPE','Cannot pipe, not readable')]);return jsUndefined()}
 if(key==='@@for nodejs.rejection'){call(self,'destroy',[first]);return jsUndefined()}
 // isLenient() of the default http validation is false.
 if(key==='_isLenientHeaderValidation')return jsBoolean(false)
 return boundary('OutgoingMessage.prototype.'+key)
}
function outgoingGetter(key:string,self:JsValue):JsValue {
 if(key==='headersSent')return jsBoolean(truthy(self,'_header'))
 if(key==='writableEnded')return jsGet(self,'finished')
 if(key==='closed')return jsGet(self,'_closed')
 if(key==='writableObjectMode')return jsBoolean(false)
 const s=jsHttpOut(self)
 if(key==='socket'||key==='connection')return s.socket
 if(key==='errored')return s.errored
 if(key==='writableFinished')return jsBoolean(s.finished)
 if(key==='writableLength')return jsNumber(writableLength(self,s))
 if(key==='writableHighWaterMark')return jsTruthy(s.socket)?jsGet(s.socket,'writableHighWaterMark'):jsNumber(s.highWaterMark)
 if(key==='writableCorked')return jsNumber(s.corked)
 if(key==='writableNeedDrain')return jsBoolean(!truthy(self,'destroyed')&&!truthy(self,'finished')&&s.needDrain)
 return boundary('OutgoingMessage getter '+key)
}
function outgoingSetter(key:string,self:JsValue,value:JsValue):void {
 if(key==='connection'){jsSet(self,'socket',value);return}
 if(key!=='socket'){boundary('OutgoingMessage setter '+key);return}
 const s=jsHttpOut(self)
 for(let n=0;n<s.corked;n++){
  if(!nullish(value))call(value,'cork',[])
  if(!nullish(s.socket))call(s.socket,'uncork',[])
 }
 s.socket=value
}

// --- ServerResponse ---
function constructResponse(self:JsValue,request:JsValue,options:JsValue):JsValue {
 constructOutgoing(self,options)
 const method=jsGet(request,'method')
 if(method.kind==='string'&&method.value==='HEAD')jsSet(self,'_hasBody',jsBoolean(false))
 jsSet(self,'req',request)
 jsSet(self,'sendDate',jsBoolean(true));jsSet(self,'_sent100',jsBoolean(false));jsSet(self,'_expect_continue',jsBoolean(false))
 if(numberOf(jsGet(request,'httpVersionMajor'))<1||numberOf(jsGet(request,'httpVersionMinor'))<1){
  jsSet(self,'useChunkedEncodingByDefault',jsBoolean(jsHttpHasWord(jsToString(jsGet(jsGet(request,'headers'),'te')),'chunked')))
  jsSet(self,'shouldKeepAlive',jsBoolean(false))
 }
 return jsUndefined()
}
function writeHead(self:JsValue,args:JsValue[]):JsValue {
 if(truthy(self,'_header'))return headersSent('write')
 const s=jsHttpOut(self),original=jsArg(args,0),reason=jsArg(args,1)
 let headers=jsArg(args,2)
 const code=jsToInt32(original)
 if(code<100||code>999)return jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_HTTP_INVALID_STATUS_CODE','Invalid status code: '+jsToString(original)))
 if(reason.kind==='string')jsSet(self,'statusMessage',reason)
 else{
  if(!truthy(self,'statusMessage')){const text=jsHttpStatusText(code);jsSet(self,'statusMessage',jsString(text===''?'unknown':text))}
  if(nullish(headers))headers=reason
 }
 jsSet(self,'statusCode',jsNumber(code))
 if(jsTruthy(s.headers)){
  // Slow case: setHeader() and writeHead() were both used.
  if(jsIsArray(headers)){
   const count=jsArrayLength(headers)
   if(count%2!==0)return oddHeaders(headers)
   for(let n=0;n<count;n+=2)call(self,'removeHeader',[jsGetIndex(headers,n)])
   for(let n=0;n<count;n+=2){const key=jsGetIndex(headers,n);if(jsTruthy(key))call(self,'appendHeader',[key,jsGetIndex(headers,n+1)])}
  }else if(jsTruthy(headers)){
   const keys=keysIn(headers,true)
   for(let i=0;i<keys.length;i++)if(keys[i]!=='')call(self,'setHeader',[jsString(keys[i]),jsGet(headers,keys[i])])
  }
  headers=s.headers
 }
 const message=jsToString(jsGet(self,'statusMessage'))
 if(invalidHeaderText(message))return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_CHAR','Invalid character in statusMessage'))
 if(code===204||code===304||code<=199)jsSet(self,'_hasBody',jsBoolean(false))
 // An unanswered Expect: 100-continue leaves the request body unread.
 if(truthy(self,'_expect_continue')&&!truthy(self,'_sent100'))jsSet(self,'shouldKeepAlive',jsBoolean(false))
 call(self,'_storeHeader',[jsString('HTTP/1.1 '+jsToString(jsNumber(code))+' '+message+'\r\n'),headers])
 return self
}
function responseMember(r:HttpRealm,key:string,self:JsValue,args:JsValue[]):JsValue {
 const first=jsArg(args,0)
 if(key==='writeHead'||key==='writeHeader')return writeHead(self,args)
 if(key==='_implicitHeader'){call(self,'writeHead',[jsGet(self,'statusCode')]);return jsUndefined()}
 if(key==='_finish')return jsCallSource(jsGet(r.outgoingPrototype,'_finish'),self,[],'_finish',true)
 if(key==='assignSocket'){
  if(truthy(first,'_httpMessage'))return jsThrow(jsNodeError(jsErrorClass(),'ERR_HTTP_SOCKET_ASSIGNED','ServerResponse has an already assigned socket'))
  jsSet(first,'_httpMessage',self)
  call(first,'on',[jsString('close'),r.onClose])
  jsSet(self,'socket',first)
  call(self,'emit',[jsString('socket'),first])
  call(self,'_flush',[])
  return jsUndefined()
 }
 if(key==='detachSocket'){
  call(first,'removeListener',[jsString('close'),r.onClose])
  jsSet(first,'_httpMessage',jsNull())
  jsSet(self,'socket',jsNull())
  return jsUndefined()
 }
 if(key==='writeInformation'){
  if(truthy(self,'_header'))return headersSent('write')
  if(!(first.kind==='number'&&(first.value===100||first.value===102||first.value===103)))return boundary('writeInformation for other codes')
  let head='HTTP/1.1 '+jsToString(jsNumber(first.value))+' '+jsHttpStatusText(first.value)+'\r\n'
  const headers=jsArg(args,1)
  if(!nullish(headers)){
   if(jsIsArray(headers))return boundary('writeInformation with a headers array')
   const keys=keysIn(headers,true)
   for(let i=0;i<keys.length;i++){
    validateHeaderName(jsString(keys[i]),'Header name');validateHeaderValue(jsString(keys[i]),jsGet(headers,keys[i]))
    head+=keys[i]+': '+jsToString(jsGet(headers,keys[i]))+'\r\n'
   }
  }
  return call(self,'_writeRaw',[jsString(head+'\r\n'),jsString('ascii'),jsArg(args,2)])
 }
 if(key==='writeContinue'){call(self,'writeInformation',[jsNumber(100),jsNull(),first]);jsSet(self,'_sent100',jsBoolean(true));return jsUndefined()}
 if(key==='writeProcessing'){call(self,'writeInformation',[jsNumber(102),jsNull(),first]);return jsUndefined()}
 return boundary('ServerResponse.prototype.'+key)
}

export function jsHttpKey(row:NodeChildMember):JsValue {
 if(row.symbol==='Symbol.asyncDispose')return jsWellKnownSymbol('asyncDispose')
 if(row.symbol==='for nodejs.rejection')return jsRegisteredSymbol('nodejs.rejection')
 if(row.symbol!=='')return jsSymbolDescribed(row.symbol)
 return jsString(row.key)
}
export function jsHttpInstall(prototype:JsValue,rows:NodeChildMember[],member:(key:string,self:JsValue,args:JsValue[])=>JsValue,get:(key:string,self:JsValue)=>JsValue,set:(key:string,self:JsValue,value:JsValue)=>void):void {
 if(prototype.kind!=='object')return
 for(let i=0;i<rows.length;i++){
  const row=rows[i],key=jsHttpKey(row)
  if(row.accessor){
   const getter=row.getter?jsSourceCallable(row.getName,0,row.getText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>get(row.key,self)):jsUndefined()
   const setter=row.setter?jsSourceCallable(row.setName,1,row.setText,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{set(row.key,self,jsArg(args,0));return jsUndefined()}):jsUndefined()
   defineAccessorKey(prototype.value,key,getter,setter,row.enumerable)
  }else if(row.value==='function'){
   const value=jsSourceCallable(row.name,row.length,row.text,false,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>member(row.key,self,args))
   defineDataKey(prototype.value,key,value,row.enumerable,row.writable,row.configurable)
  }else defineDataKey(prototype.value,key,row.value==='200'?jsNumber(200):jsUndefined(),row.enumerable,row.writable,row.configurable)
 }
}
/** A constructor over construct(), inheriting parent and its prototype. */
export function jsHttpClass(meta:NodeChildCallable,parent:JsValue,construct:(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[])=>JsValue):JsValue {
 const made=jsSourceCallable(meta.name,meta.length,meta.text,true,true,construct),prototype=jsGet(made,'prototype'),above=jsGet(parent,'prototype')
 if(made.kind!=='object'||prototype.kind!=='object'||parent.kind!=='object'||above.kind!=='object')return jsFault('t2p: node:http class storage unavailable')
 prototype.value.proto=above;made.value.proto=parent
 return made
}
function realm():HttpRealm {
 if(realms.length>0)return realms[0]
 const incoming=jsHttpClass(nodeHttpIncomingCallable,jsNodeReadable(),(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>constructIncoming(self,jsArg(args,0)))
 const outgoing=jsHttpClass(nodeHttpOutgoingCallable,jsNodeStream(),(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{constructOutgoing(self,jsArg(args,0));return jsUndefined()})
 const response=jsHttpClass(nodeHttpResponseCallable,outgoing,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>constructResponse(self,jsArg(args,0),jsArg(args,1)))
 const r:HttpRealm={incoming,incomingPrototype:jsGet(incoming,'prototype'),outgoing,outgoingPrototype:jsGet(outgoing,'prototype'),response,responsePrototype:jsGet(response,'prototype'),
  crlf:jsNodeFileBuffer([13,10]),
  onClose:jsFunctionWithArity('onServerResponseClose',0,(self:JsValue,args:JsValue[]):JsValue=>{const message=jsGet(self,'_httpMessage');if(jsTruthy(message))jsHttpEmitClose(message);return jsUndefined()}),
  nop:jsFunctionWithArity('nop',0,(self:JsValue,args:JsValue[]):JsValue=>jsUndefined())}
 realms.push(r)
 const noSetter=(key:string,self:JsValue,value:JsValue):void=>{boundary('setter '+key)}
 jsHttpInstall(r.incomingPrototype,nodeHttpIncomingMembers(),incomingMember,(key:string,self:JsValue):JsValue=>{
  if(key==='connection')return jsGet(self,'socket')
  if(key==='signal')return boundary('IncomingMessage.prototype.signal')
  return headerGetter(self,key)
 },(key:string,self:JsValue,value:JsValue):void=>{if(key==='connection')jsSet(self,'socket',value);else headerSetter(self,key,value)})
 jsHttpInstall(r.outgoingPrototype,nodeHttpOutgoingMembers(),outgoingMember,outgoingGetter,outgoingSetter)
 jsHttpInstall(r.responsePrototype,nodeHttpResponseMembers(),(key:string,self:JsValue,args:JsValue[]):JsValue=>responseMember(r,key,self,args),(key:string,self:JsValue):JsValue=>boundary('getter '+key),noSetter)
 if(r.responsePrototype.kind==='object')jsSet(r.responsePrototype,'writeHeader',jsGet(r.responsePrototype,'writeHead'))
 return r
}
/** The http module's three message classes. */
export function jsHttpMessageClass(name:string):JsValue {
 const r=realm()
 return name==='IncomingMessage'?r.incoming:name==='ServerResponse'?r.response:r.outgoing
}
