'use t2 static'
// The Node-facing Fetch owner uses portable byte I/O. A response has its own
// socket, parser and readable stream; there is no shared request state.
import {type JsValue,type JsObject,jsUndefined,jsNull,jsNumber,jsBoolean,jsString,jsArg,jsGet,jsGetKey,jsCall,jsCallMethod,
 jsToString,jsToNumber,jsTruthy,jsIsArray,ownKeys,jsObjectValue,objectPrototype,jsPartialHostObject,jsSourceCallable,jsFunctionWithArity,
 jsFunctionPropertyBoundary,jsAdmitSymbolKeys,jsWellKnownSymbol,defineData,defineDataKey,defineAccessor,jsThrow,jsThrowTypeError,
 jsErrorNew,jsTypeErrorClass,jsRangeErrorClass,jsFault} from './core.ts'
import {type PromiseCapability,jsPromiseCapability,jsPromiseAwait,jsPromiseMarkHandled,jsPromiseRejectIntrinsic} from './promise.ts'
import {type HttpLocation,nodeHttpLocation} from './node_http_location.ts'
import {jsNodeURLGlobal} from './node_file_url.ts'
import {jsConstruct,jsHasProperty} from './core.ts'
import {hostTcpConnect,hostTcpConnectTls,hostTcpSend,hostTcpReceive,hostTcpClose} from './host_tcp.ts'
import {type Utf8Decoder,utf8Encode,utf8Decoder,utf8Decode} from './utf8.ts'
import {jsNodeGlobalTimer} from './node_global_timers.ts'
import {type JsNodeBodySource,jsNodeBodySource} from './node_web_stream.ts'
import {jsNodeByteChunk,jsNodeOwnedByteChunk,jsNodeChunkBytes,jsNodeIsByteView} from './node_web_crypto.ts'
import {type HttpHead,type HttpBodyFraming,type HttpField,lowerAscii,headerName,fieldText,field,hasField,readHttpHead,bodyFraming,readHttpBody} from './node_fetch_wire.ts'
import {fetchClasses,fetchText} from './node_fetch_metadata.ts'
declare function weakMapNewIntrinsic<K extends object,V>():WeakMap<K,V>
declare function weakMapSetIntrinsic<K extends object,V>(m:WeakMap<K,V>,key:K,v:V):void
declare function weakMapGetIntrinsic<K extends object,V>(m:WeakMap<K,V>,key:K,otherwise:V):V
declare function utf16UnitsIntrinsic(s:string):number[]
declare function utf16StringIntrinsic(u:number[],a:number,b:number):string
interface Exchange{
 url:HttpLocation; method:string; signal:JsValue; abort:JsValue; promise:PromiseCapability
 key:number; wire:number[]; sent:number; buffer:number[]; framing:HttpBodyFraming; body:JsNodeBodySource
 resolved:boolean; closed:boolean; stopped:boolean; peerEof:boolean
}
interface ResponseInfo {href:string;type:string;head:HttpHead;headers:JsValue;body:JsNodeBodySource;hasBody:boolean}
const responseSlots:WeakMap<JsObject,ResponseInfo[]>=weakMapNewIntrinsic()
const headerSlots:WeakMap<JsObject,ResponseInfo[]>=weakMapNewIntrinsic()
interface ClassBinding {name:string;ctor:JsValue;proto:JsValue}
const classes:ClassBinding[]=[]
let fetchValue=jsUndefined()
function error():JsValue{return jsErrorNew(jsTypeErrorClass(),'fetch failed')}
function socketClose(x:Exchange):void{
 if(!x.closed){x.closed=true;if(x.key!==0)hostTcpClose(x.key)}
}
function retire(x:Exchange):void{
 socketClose(x)
 if(x.stopped)return
 x.stopped=true
 if(x.signal.kind==='object'&&x.abort.kind!=='undefined')jsCallMethod(x.signal,'removeEventListener',[jsString('abort'),x.abort])
}
function failed(x:Exchange,why:JsValue):void{
 if(x.stopped)return
 retire(x)
 if(x.resolved)x.body.error(why);else jsCall(x.promise.reject,jsUndefined(),[why])
}
function later(x:Exchange,task:()=>void):void{
 if(x.stopped)return
 const fn=jsFunctionWithArity('',0,(self:JsValue,args:JsValue[]):JsValue=>{
  if(!x.stopped)try{task()}catch(caught){failed(x,caught as JsValue)}
  return jsUndefined()
 })
 jsCall(jsNodeGlobalTimer('setTimeout'),jsUndefined(),[fn,jsNumber(1)])
}
interface TextRead { reader:JsValue; result:PromiseCapability; decoder:Utf8Decoder; text:string }
function readTextStep(state:TextRead):void{
 const promise=jsCallMethod(state.reader,'read',[])
 jsPromiseAwait(promise,jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{
  const item=jsArg(args,0)
  if(jsTruthy(jsGet(item,'done'))){
   state.text+=utf8Decode(state.decoder,[],true)
   const u=utf16UnitsIntrinsic(state.text)
   if(u.length>0&&u[0]===65279)state.text=utf16StringIntrinsic(u,1,u.length)
   jsCall(state.result.resolve,jsUndefined(),[jsString(state.text)])
  }else{
   state.text+=utf8Decode(state.decoder,jsNodeChunkBytes(jsGet(item,'value')),false)
   readTextStep(state)
  }
  return jsUndefined()
 }),state.result.reject)
}
function consumeText(x:ResponseInfo):JsValue{
 const result=jsPromiseCapability()
 if(!x.hasBody){jsCall(result.resolve,jsUndefined(),[jsString('')]);return result.promise}
 if(x.body.disturbed()||jsTruthy(jsGet(x.body.readable,'locked')))return jsPromiseRejectIntrinsic(jsErrorNew(jsTypeErrorClass(),'Body is unusable: Body has already been read'))
 const state:TextRead={reader:jsCallMethod(x.body.readable,'getReader',[]),result,decoder:utf8Decoder(),text:''}
 readTextStep(state);return result.promise
}
interface RequestInfo {href:string;method:string}
const requests:WeakMap<JsObject,RequestInfo[]>=weakMapNewIntrinsic()

function newRequest(target:JsValue,self:JsValue,args:JsValue[]):JsValue {
 if(target.kind==='undefined')return jsThrowTypeError("Class constructor _Request cannot be invoked without 'new'")
 if(args.length===0)return jsThrowTypeError('Request constructor: 1 argument required, but 0 found.')
 const input=jsArg(args,0),init=jsArg(args,1)
 if(input.kind!=='string')return jsFault('t2p: constructing Request from another Request or URL object requires its input conversion')
 let href='',credentials=false
 try{
  const url=jsConstruct(jsNodeURLGlobal(),[input])
  href=jsToString(jsGet(url,'href'))
  credentials=jsTruthy(jsGet(url,'username'))||jsTruthy(jsGet(url,'password'))
 }catch(error){return jsThrowTypeError('Failed to parse URL from '+input.value)}
 if(credentials)return jsThrowTypeError('Request cannot be constructed from a URL that includes credentials: '+input.value)
 let method='GET'
 if(init.kind!=='undefined'&&init.kind!=='null'){
  if(init.kind!=='object')return jsFault('t2p: Request options require Web IDL dictionary conversion')
  if(init.value.internal.kind!=='ordinary')return jsFault('t2p: Request needs ordinary init dictionary storage')
  const unsupported:string[]=['headers','body','referrer','referrerPolicy','mode','credentials','cache','redirect','integrity','keepalive','signal','window','duplex','dispatcher','priority']
  for(let n=0;n<unsupported.length;n++)if(jsHasProperty(init,unsupported[n]))return jsFault('t2p: Request option needs its original protocol: '+unsupported[n])
  const raw=jsGet(init,'method')
  if(raw.kind!=='undefined'){
   const value=jsToString(raw),lower=lowerAscii(value)
   if(!headerName(value))return jsThrowTypeError("'"+value+"' is not a valid HTTP method.")
   if(lower==='connect'||lower==='trace'||lower==='track')return jsThrowTypeError("'"+value+"' HTTP method is unsupported.")
   if(lower==='head')method='HEAD';else if(lower==='get')method='GET';else if(lower==='post')method='POST'
   else if(lower==='put')method='PUT';else if(lower==='delete')method='DELETE';else if(lower==='options')method='OPTIONS';else method=value
  }
 }
 if(self.kind!=='object')return jsFault('t2p: missing Request instance')
 const slots:RequestInfo[]=[{href,method}]
 weakMapSetIntrinsic(requests,self.value,slots)
 return self
}
function member(name:string,key:string,self:JsValue,args:JsValue[]):JsValue{
 if(name==='Request'){
  const empty:RequestInfo[]=[]
  const info:RequestInfo[]=self.kind==='object'?weakMapGetIntrinsic(requests,self.value,empty):empty
  if(info.length===0)return jsThrowTypeError('Illegal invocation')
  if(key==='url')return jsString(info[0].href)
  if(key==='method')return jsString(info[0].method)
  return key==='body'?jsNull():jsBoolean(false)
 }
 const none:ResponseInfo[]=[]
 const slots=name==='Headers'?headerSlots:responseSlots
 const owners:ResponseInfo[]=self.kind==='object'?weakMapGetIntrinsic(slots,self.value,none):none
 if(owners.length===0)return jsThrowTypeError('Illegal invocation')
 const x=owners[0]
 if(name==='Headers'){
  const k=lowerAscii(jsToString(jsArg(args,0)))
  if(!headerName(k))return jsThrowTypeError('Invalid header name')
  if(key==='has')return jsBoolean(hasField(x.head.fields,k))
  return hasField(x.head.fields,k)?jsString(field(x.head.fields,k)):jsNull()
 }
 if(key==='status')return jsNumber(x.head.status)
 if(key==='ok')return jsBoolean(x.head.status>=200&&x.head.status<300)
 if(key==='statusText')return jsString(x.head.reason)
 if(key==='body')return x.hasBody?x.body.readable:jsNull()
 if(key==='bodyUsed')return jsBoolean(x.body.disturbed())
 if(key==='headers')return x.headers
 if(key==='url')return jsString(x.href)
 if(key==='type')return jsString(x.type)
 if(key==='redirected')return jsBoolean(false)
 return consumeText(x)
}
function binding(name:string):ClassBinding{
 for(let i=0;i<classes.length;i++)if(classes[i].name===name)return classes[i]
 for(let i=0;i<fetchClasses.length;i++){
  const row=fetchClasses[i]
  if(row.name!==name)continue
  const proto=jsPartialHostObject(jsObjectValue(objectPrototype),name+'.prototype',row.deferred)
  const ctor=jsSourceCallable(name,name==='Request'?1:0,row.text,true,true,(c:JsValue,t:JsValue,v:JsValue,args:JsValue[]):JsValue=>name==='Request'?newRequest(t,v,args):name==='Response'?newResponse(t,v,args):jsFault('t2p: public '+name+' construction requires its complete dictionary protocol'))
  if(ctor.kind!=='object'||proto.kind!=='object')jsFault('t2p: missing Fetch prototype')
  if(ctor.kind==='object')defineData(ctor.value,'prototype',proto,false,false,false)
  jsFunctionPropertyBoundary(ctor,name,row.statics);jsAdmitSymbolKeys(ctor,[jsWellKnownSymbol('hasInstance'),jsWellKnownSymbol('toPrimitive')])
  jsAdmitSymbolKeys(proto,[jsWellKnownSymbol('toStringTag'),jsWellKnownSymbol('toPrimitive')])
  if(proto.kind==='object'){
   defineData(proto.value,'constructor',ctor,false,true,true)
   defineDataKey(proto.value,jsWellKnownSymbol('toStringTag'),jsString(name),false,false,true)
   for(let j=0;j<row.members.length;j++){
    const m=row.members[j],key=m.key
    const fn=jsSourceCallable(m.name,m.arity,m.text,false,true,(c:JsValue,t:JsValue,v:JsValue,args:JsValue[]):JsValue=>member(name,key,v,args))
    if(m.getter)defineAccessor(proto.value,key,fn,jsUndefined(),m.enumerable);else defineData(proto.value,key,fn,m.enumerable,true,true)
   }
  }
  const item:ClassBinding={name,ctor,proto};classes.push(item);return item
 }
 jsFault('t2p: unknown Fetch class');return classes[0]
}
function object(name:string,x:ResponseInfo):JsValue{
 const result=jsPartialHostObject(binding(name).proto,name,[])
 jsAdmitSymbolKeys(result,[jsWellKnownSymbol('toStringTag'),jsWellKnownSymbol('toPrimitive')])
 const rows:ResponseInfo[]=[x]
 const slots=name==='Headers'?headerSlots:responseSlots
 if(result.kind==='object')weakMapSetIntrinsic(slots,result.value,rows)
 return result
}
function byteString(value:JsValue):string {
 const text=jsToString(value),u=utf16UnitsIntrinsic(text)
 for(let i=0;i<u.length;i++)if(u[i]>255){
  jsThrowTypeError('Cannot convert argument to a ByteString because the character at index '+i+' has a value of '+u[i]+' which is greater than 255.')
  return ''
 }
 return text
}
function headerInput(input:JsValue):HttpField[] {
 const fields:HttpField[]=[]
 if(input.kind==='undefined')return fields
 if(input.kind!=='object'||jsIsArray(input)){jsFault('t2p: response headers require a supported record');return fields}
 if(jsGetKey(input,jsWellKnownSymbol('iterator')).kind!=='undefined'){jsFault('t2p: iterable response headers require pair conversion');return fields}
 const keys=ownKeys(input)
 for(let i=0;i<keys.length;i++){
  const name=byteString(jsString(keys[i])),value=byteString(jsGet(input,keys[i]))
  fields.push({name,value})
 }
 return fields
}
function headerWhitespace(n:number):boolean{return n===9||n===10||n===13||n===32}
function normalizeFields(fields:HttpField[]):void {
 for(let i=0;i<fields.length;i++){
  const row=fields[i],u=utf16UnitsIntrinsic(row.value)
  if(!headerName(row.name)){jsThrowTypeError('Headers.append: "'+row.name+'" is an invalid header name.');return}
  let a=0,b=u.length
  while(a<b&&headerWhitespace(u[a]))a++
  while(b>a&&headerWhitespace(u[b-1]))b--
  for(let j=a;j<b;j++)if(u[j]===0||u[j]===10||u[j]===13){
   jsThrowTypeError('Headers.append: "'+row.value+'" is an invalid header value.');return
  }
  row.name=lowerAscii(row.name);row.value=utf16StringIntrinsic(u,a,b)
 }
}
function newResponse(target:JsValue,self:JsValue,args:JsValue[]):JsValue {
 if(target.kind==='undefined')return jsThrowTypeError("Class constructor _Response cannot be invoked without 'new'")
 const raw=jsArg(args,0),init=jsArg(args,1)
 const hasBody=raw.kind!=='undefined'&&raw.kind!=='null'
 if(hasBody&&raw.kind!=='string'&&!jsNodeIsByteView(raw))return jsFault('t2p: Response BodyInit needs its original stream or binary protocol')
 let status=200,reason=''
 let fields:HttpField[]=[]
 if(init.kind!=='undefined'&&init.kind!=='null'){
  if(init.kind!=='object')return jsFault('t2p: Response needs its Web IDL dictionary conversion')
  fields=headerInput(jsGet(init,'headers'))
  const code=jsGet(init,'status')
  if(code.kind!=='undefined'){
   const n=jsToNumber(code)
   status=n!==n||n===1/0||n===-1/0?0:(((n-n%1)%65536)+65536)%65536
  }
  const message=jsGet(init,'statusText')
  if(message.kind!=='undefined')reason=byteString(message)
 }
 if(status<200||status>599)return jsThrow(jsErrorNew(jsRangeErrorClass(),'init["status"] must be in the range of 200 to 599, inclusive.'))
 const units=utf16UnitsIntrinsic(reason)
 for(let i=0;i<units.length;i++)if(units[i]<32&&units[i]!==9||units[i]===127)return jsThrowTypeError('Invalid statusText')
 normalizeFields(fields)
 if(hasBody&&(status===204||status===205||status===304))return jsThrowTypeError('Response constructor: Invalid response status code '+status)
 if(raw.kind==='string'&&!hasField(fields,'content-type'))fields.push({name:'content-type',value:'text/plain;charset=UTF-8'})
 // Web IDL reads init before extracting a snapshot of a BufferSource.
 let bytes:number[]=[]
 if(raw.kind==='string')bytes=utf8Encode(raw.value)
 else if(hasBody)bytes=jsNodeChunkBytes(raw)
 const body=jsNodeBodySource((why:JsValue):void=>{})
 if(bytes.length>0)jsPromiseMarkHandled(body.write(jsNodeOwnedByteChunk(bytes)))
 jsPromiseMarkHandled(body.close())
 const head:HttpHead={status,reason,fields}
 const info:ResponseInfo={href:'',type:'default',head,headers:jsUndefined(),body,hasBody}
 info.headers=object('Headers',info)
 if(self.kind!=='object')return jsFault('t2p: missing Response instance storage')
 const rows:ResponseInfo[]=[info]
 weakMapSetIntrinsic(responseSlots,self.value,rows)
 return self
}
function pump(x:Exchange):void{
 if(x.stopped)return
 if(x.key===0){
  // https: one verified TLS client stream to the URL host (brackets removed
  // from an IPv6 literal); http: the numeric IPv4 loopback only.
  const tls=x.url.protocol==='https:',name=utf16UnitsIntrinsic(x.url.hostname)
  const port=x.url.port===''?(tls?443:80):jsToNumber(jsString(x.url.port))
  const host=name.length>1&&name[0]===91?utf16StringIntrinsic(name,1,name.length-1):x.url.hostname
  const open=tls?hostTcpConnectTls(port,utf8Encode(host)):hostTcpConnect(port)
  if(tls&&open.stage==='unsupported'){jsFault('t2p: fetch over TLS is not qualified on this target');return}
  if(open.code!==''){failed(x,error());return}
  x.key=open.count
 }
 if(x.sent<x.wire.length){
  const part:number[]=[]
  let n=x.wire.length-x.sent;if(n>16384)n=16384
  for(let i=0;i<n;i++)part.push(x.wire[x.sent+i])
  const out=hostTcpSend(x.key,part)
  if(out.code!==''){failed(x,error());return}
  x.sent+=out.count
  if(x.sent<x.wire.length){later(x,():void=>pump(x));return}
  x.wire=[];x.sent=0
 }
 // Drain already received frames before pulling more network data.
 let bytes:number[]=[]
 if(x.resolved)bytes=readHttpBody(x.framing,x.buffer,x.peerEof)
 if(bytes.length===0&&!x.framing.done&&!x.peerEof&&!x.closed){
  const wire=hostTcpReceive(x.key)
  if(wire.code!==''){failed(x,error());return}
  x.peerEof=wire.stage==='eof'
  for(let i=0;i<wire.data.length;i++)x.buffer.push(wire.data[i])
 }
 while(!x.resolved){
  const heads=readHttpHead(x.buffer)
  if(heads.length===0){if(x.peerEof)failed(x,error());else later(x,():void=>pump(x));return}
  const head=heads[0]
  if(head.status<200){if(head.status===101){failed(x,error());return}continue}
  if((head.status===301||head.status===302||head.status===303||head.status===307||head.status===308)&&hasField(head.fields,'location')){failed(x,error());return}
  const encoding=lowerAscii(field(head.fields,'content-encoding'))
  if(encoding!==''&&encoding!=='identity'){jsFault('t2p: Fetch response needs its content decoder');return}
  x.framing=bodyFraming(head)
  const hasBody=x.method!=='HEAD'&&head.status!==204&&head.status!==205&&head.status!==304
  if(!hasBody)x.framing.done=true
  const info:ResponseInfo={head,href:x.url.href,type:'basic',headers:jsUndefined(),body:x.body,hasBody}
  info.headers=object('Headers',info);x.resolved=true;jsCall(x.promise.resolve,jsUndefined(),[object('Response',info)])
 }
 if(bytes.length===0)bytes=readHttpBody(x.framing,x.buffer,x.peerEof)
 if(x.peerEof||x.framing.done)socketClose(x)
 if(bytes.length>0){
  jsPromiseAwait(x.body.write(jsNodeByteChunk(bytes)),jsFunctionWithArity('',0,(self:JsValue,args:JsValue[]):JsValue=>{later(x,():void=>pump(x));return jsUndefined()}),
   jsFunctionWithArity('',1,(self:JsValue,args:JsValue[]):JsValue=>{failed(x,jsArg(args,0));return jsUndefined()}))
 }else if(x.framing.done){retire(x);x.body.close()}
 else if(x.peerEof)failed(x,error())
 else later(x,():void=>pump(x))
}
function start(args:JsValue[],result:PromiseCapability):void{
 const input=jsArg(args,0),init=jsArg(args,1)
 if(input.kind!=='string'||init.kind!=='object'){jsFault('t2p: fetch requires its admitted URL and request dictionary');return}
 const url=nodeHttpLocation(input.value)
 if(!url.selected||url.href===''){jsThrowTypeError('Invalid URL');return}
 if(url.protocol!=='https:'&&(url.protocol!=='http:'||url.hostname!=='127.0.0.1')){jsFault('t2p: fetch needs a qualified remote or TLS transport');return}
 if(url.username!==''||url.password!==''){jsThrowTypeError('Request cannot contain credentials in the URL');return}
 const rawMethod=jsGet(init,'method'),rawHeaders=jsGet(init,'headers'),body=jsGet(init,'body'),redirect=jsGet(init,'redirect'),signal=jsGet(init,'signal')
 const method=rawMethod.kind==='undefined'?'GET':jsToString(rawMethod)
 if(method!=='POST'&&method!=='GET'&&method!=='HEAD'){jsFault('t2p: unsupported Fetch request method');return}
 if(redirect.kind!=='undefined'&&jsToString(redirect)!=='error'){jsFault('t2p: Fetch redirect mode needs its redirect protocol');return}
 if(body.kind!=='undefined'&&body.kind!=='null'&&body.kind!=='string'){jsFault('t2p: Fetch body requires its byte-source protocol');return}
 if(method!=='POST'&&body.kind==='string'){jsThrowTypeError('Request with GET/HEAD method cannot have body.');return}
 let head=method+' '+url.pathname+url.search+' HTTP/1.1\r\nhost: '+url.host+'\r\nconnection: close\r\n'
 const fields:HttpField[]=[]
 if(rawHeaders.kind!=='undefined'){
  if(rawHeaders.kind!=='object'||jsIsArray(rawHeaders)){jsFault('t2p: fetch requires an ordinary header record');return}
  const keys=ownKeys(rawHeaders)
  for(let i=0;i<keys.length;i++){
   const k=lowerAscii(keys[i]),value=fieldText(jsToString(jsGet(rawHeaders,keys[i])))
   if(!headerName(k)){jsThrowTypeError('Invalid header name');return}
   if(k==='transfer-encoding'||k==='connection'||k==='host'||k==='content-length'){jsFault('t2p: Fetch request overrides native framing');return}
   fields.push({name:k,value})
  }
 }
 for(let i=0;i<fields.length;i++)head+=fields[i].name+': '+fields[i].value+'\r\n'
 if(!hasField(fields,'accept'))head+='accept: */*\r\n'
 if(!hasField(fields,'accept-encoding'))head+='accept-encoding: identity\r\n'
 const bytes:number[]=body.kind==='string'?utf8Encode(body.value):[]
 if(body.kind==='string'&&!hasField(fields,'content-type'))head+='content-type: text/plain;charset=UTF-8\r\n'
 if(method==='POST')head+='content-length: '+bytes.length+'\r\n'
 const wire=utf16UnitsIntrinsic(head+'\r\n')
 for(let i=0;i<bytes.length;i++)wire.push(bytes[i])
 const empty:Exchange[]=[]
 const source=jsNodeBodySource((why:JsValue):void=>{if(empty.length>0)retire(empty[0])})
 const x:Exchange={url,method,signal,abort:jsUndefined(),promise:result,key:0,wire,sent:0,buffer:[],
  framing:{mode:'close',remaining:0,phase:'size',done:false},body:source,resolved:false,closed:false,stopped:false,peerEof:false}
 empty.push(x)
 if(signal.kind==='object'){
  if(jsTruthy(jsGet(signal,'aborted'))){failed(x,jsGet(signal,'reason'));return}
  x.abort=jsFunctionWithArity('',0,(s:JsValue,a:JsValue[]):JsValue=>{failed(x,jsGet(signal,'reason'));return jsUndefined()})
  jsCallMethod(signal,'addEventListener',[jsString('abort'),x.abort])
 }
 later(x,():void=>pump(x))
}
export function jsNodeFetchBinding(name:string):JsValue{
 if(name!=='fetch')return binding(name).ctor
 if(fetchValue.kind==='undefined')fetchValue=jsSourceCallable('fetch',1,fetchText,true,true,(callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
  const result=jsPromiseCapability()
  try{start(args,result)}catch(caught){jsCall(result.reject,jsUndefined(),[caught as JsValue])}
  return result.promise
 })
 return fetchValue
}
