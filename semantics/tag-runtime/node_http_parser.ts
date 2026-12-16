'use t2 static'
// The request half of llhttp 9.4.3 in strict mode, with the node_http_parser.cc rules
// around it (16 KiB header and chunk-extension limits, trimmed header values,
// HPE_* codes, reasons and bytesParsed), as Electron 44.7.0 run as Node 24.21.0
// parses for an HTTP server. Bytes may be split anywhere. The caller receives each
// completed header block, body range and message, in order, while execute() runs.
// Response parsing, lenient flags, RTSP and ICE are absent. The HTTP/2 preface stops
// the parser with HPE_PAUSED_H2_UPGRADE, as in Node.
import {nodeHttpMethods} from './node_http_metadata.ts'
declare function utf16StringIntrinsic(units:number[],low:number,high:number):string
declare function utf16UnitsIntrinsic(text:string):number[]

export interface JsHttpHead {
 method:string;url:string;major:number;minor:number;headers:string[];upgrade:boolean;keepAlive:boolean
}
export interface JsHttpSink {
 // 2 stops after the header block: the rest belongs to another protocol.
 head:(head:JsHttpHead)=>number;body:(bytes:number[])=>void;complete:(trailers:string[])=>void;begin:()=>void
}
/** consumed is the offset execution stopped at; code is '' without an error. */
export interface JsHttpResult {consumed:number;code:string;reason:string}
const START=0,METHOD=1,BEFORE_URL=2,URL=3,VERSION=4,VERSION_LF=5,FIELD_START=6,FIELD=7,VALUE_START=8,VALUE=9,VALUE_LF=10,HEADERS_LF=11
const BODY=12,CHUNK_SIZE=13,CHUNK_EXTENSION=14,CHUNK_SIZE_LF=15,CHUNK_DATA=16,CHUNK_CR=17,CHUNK_LF=18,CLOSED=19,UPGRADED=20,FAILED=21,PREFACE=22
// What follows the PRI request line's version.
const preface:number[]=[13,10,13,10,83,77,13,10,13,10]
export interface JsHttpParser {
 sink:JsHttpSink;state:number;limit:number;token:number[];seen:number
 method:string;url:string;major:number;minor:number;headers:string[];field:string;trailers:boolean
 // Value of the header being read: what its name makes llhttp check.
 special:string;repeated:boolean;emptyLength:boolean;digits:number;length:number;hasLength:boolean;hasEncoding:boolean;chunked:boolean
 connectionClose:boolean;connectionKeepAlive:boolean;connectionUpgrade:boolean;hasUpgrade:boolean
 remaining:number;extension:number;headersDone:boolean;error:JsHttpResult[]
}
export function jsHttpParser(limit:number,sink:JsHttpSink):JsHttpParser {
 return {sink,state:START,limit:limit>0?limit:16384,token:[],seen:0,method:'',url:'',major:1,minor:1,headers:[],field:'',trailers:false,
  special:'',repeated:false,emptyLength:false,digits:0,length:0,hasLength:false,hasEncoding:false,chunked:false,connectionClose:false,connectionKeepAlive:false,connectionUpgrade:false,hasUpgrade:false,
  remaining:0,extension:0,headersDone:false,error:[]}
}
function reset(p:JsHttpParser):void {
 p.token=[];p.seen=0;p.method='';p.url='';p.major=1;p.minor=1;p.headers=[];p.field='';p.trailers=false
 p.special='';p.repeated=false;p.emptyLength=false;p.digits=0;p.length=0;p.hasLength=false;p.hasEncoding=false;p.chunked=false
 p.connectionClose=false;p.connectionKeepAlive=false;p.connectionUpgrade=false;p.hasUpgrade=false
 p.remaining=0;p.extension=0;p.headersDone=false
}
function text(units:number[]):string {return utf16StringIntrinsic(units,0,units.length)}
/** The method that starts with these units: 2 exact, 1 a longer one, 0 none. */
const methodUnits:number[][]=[]
function methodMatch(units:number[]):number {
 if(methodUnits.length===0){
  for(let i=0;i<nodeHttpMethods.length;i++)methodUnits.push(utf16UnitsIntrinsic(nodeHttpMethods[i]))
  methodUnits.push(utf16UnitsIntrinsic('PRI'))
 }
 let best=0
 for(let i=0;i<methodUnits.length;i++){
  const name=methodUnits[i]
  let same=name.length>=units.length
  for(let k=0;same&&k<units.length;k++)if(name[k]!==units[k])same=false
  if(!same)continue
  if(name.length===units.length)return 2
  best=1
 }
 return best
}
export function jsHttpTokenUnit(c:number):boolean {
 if((c>=97&&c<=122)||(c>=65&&c<=90)||(c>=48&&c<=57))return true
 return c===33||(c>=35&&c<=39)||c===42||c===43||c===45||c===46||c===94||c===95||c===96||c===124||c===126
}
function trimmed(units:number[]):string {
 let high=units.length
 while(high>0&&(units[high-1]===32||units[high-1]===9))high--
 return utf16StringIntrinsic(units,0,high)
}
/** ASCII lower case, as llhttp matches names and tokens. */
function lower(units:number[]):string {
 const out:number[]=[]
 for(let i=0;i<units.length;i++)out.push(units[i]>=65&&units[i]<=90?units[i]+32:units[i])
 return text(out)
}
/** The comma-separated tokens of a value, trimmed and in lower case. */
function tokensOf(units:number[]):string[] {
 const out:string[]=[]
 let part:number[]=[]
 for(let i=0;i<=units.length;i++){
  if(i<units.length&&units[i]!==44){
   if(part.length>0||(units[i]!==32&&units[i]!==9))part.push(units[i])
   continue
  }
  out.push(lower(utf16UnitsIntrinsic(trimmed(part))))
  part=[]
 }
 return out
}
/** Each comma-separated Connection token sets its flag. */
function connectionTokens(p:JsHttpParser):void {
 const parts=tokensOf(p.token)
 for(let i=0;i<parts.length;i++){
  const part=parts[i]
  if(part==='close')p.connectionClose=true
  else if(part==='keep-alive')p.connectionKeepAlive=true
  else if(part==='upgrade')p.connectionUpgrade=true
 }
}
function finishValue(p:JsHttpParser):void {
 const value=trimmed(p.token)
 p.headers.push(p.field)
 p.headers.push(value)
 if(p.trailers)return
 if(p.special==='connection')connectionTokens(p)
 else if(p.special==='upgrade')p.hasUpgrade=true
 else if(p.special==='transfer-encoding'){
  const parts=tokensOf(p.token)
  p.chunked=parts[parts.length-1]==='chunked'
 }
}
/** Whether the last coding read so far is chunked: another one may not follow it. */
function endsChunked(units:number[]):boolean {
 const parts=tokensOf(units)
 return parts[parts.length-1]==='chunked'
}
/** Whether an absolute URL's units contain "://" after a scheme. */
function absolute(units:number[]):boolean {
 for(let i=1;i+2<units.length;i++)if(units[i]===58&&units[i+1]===47&&units[i+2]===47)return true
 return false
}
const versionPrefix:number[]=[72,84,84,80,47]
function keepAlive(p:JsHttpParser):boolean {
 if(p.major>0&&p.minor>0){if(p.connectionClose)return false}
 else if(!p.connectionKeepAlive)return false
 return true
}
function hexDigit(c:number):number {
 if(c>=48&&c<=57)return c-48
 if(c>=97&&c<=102)return c-87
 if(c>=65&&c<=70)return c-55
 return -1
}
function slice(bytes:number[],low:number,high:number):number[] {
 if(low===0&&high===bytes.length)return bytes
 const out:number[]=[]
 for(let i=low;i<high;i++)out.push(bytes[i])
 return out
}
function fail(p:JsHttpParser,at:number,code:string,reason:string):JsHttpResult {
 p.state=FAILED
 const result:JsHttpResult={consumed:at,code,reason}
 p.error=[{consumed:0,code,reason}]
 return result
}
/** TrackHeader: URL, name and value bytes against maxHeaderSize. The reported
 * offset is the end of the span, which is the end of this input for a split one. */
function over(p:JsHttpParser,count:number):boolean {p.seen+=count;return p.seen>=p.limit}
function messageComplete(p:JsHttpParser,trailers:string[]):void {
 const next=keepAlive(p)?START:CLOSED
 p.state=next
 p.sink.complete(trailers)
 reset(p)
}
/** Feed one input. Parsing stops at an error or after an upgraded header block. */
export function jsHttpExecute(p:JsHttpParser,bytes:number[]):JsHttpResult {
 if(p.error.length>0)return p.error[0]
 const size=bytes.length
 let i=0
 // The start of this input's part of the current URL, name or value.
 let mark=0
 while(i<size){
  const c=bytes[i],state=p.state
  if(state===BODY||state===CHUNK_DATA){
   const take=size-i<p.remaining?size-i:p.remaining
   p.remaining-=take
   const part=slice(bytes,i,i+take)
   i+=take
   const ended=p.remaining===0
   if(ended&&state===CHUNK_DATA)p.state=CHUNK_CR
   p.sink.body(part)
   if(ended&&state===BODY)messageComplete(p,[])
   continue
  }
  if(state===VALUE){
   if(c===13||c===10){
    if(over(p,i-mark))return fail(p,i+1,'HPE_HEADER_OVERFLOW','Header overflow')
    if(c===10)return fail(p,i,'HPE_CR_EXPECTED','Missing expected CR after header value')
    p.state=VALUE_LF;i++;continue
   }
   if((c<32&&c!==9)||c===127)return fail(p,i,'HPE_INVALID_HEADER_TOKEN','Invalid header value char')
   if(c===44&&p.special==='transfer-encoding'&&endsChunked(p.token))return fail(p,i+1,'HPE_INVALID_TRANSFER_ENCODING','Invalid `Transfer-Encoding` header value')
   if(p.special==='content-length'){
    if(c>=48&&c<=57&&p.digits===0){
     p.length=p.length*10+(c-48)
     if(p.length>=18446744073709551616)return fail(p,i+1,'HPE_INVALID_CONTENT_LENGTH','Content-Length overflow')
    }else if(c===32||c===9)p.digits=1
    else return fail(p,i,'HPE_INVALID_CONTENT_LENGTH','Invalid character in Content-Length')
   }
   p.token.push(c);i++;continue
  }
  if(state===FIELD){
   if(c===58){
    if(over(p,i-mark))return fail(p,i+1,'HPE_HEADER_OVERFLOW','Header overflow')
    p.field=text(p.token);p.special='';p.repeated=false
    if(!p.trailers){
     const name=lower(p.token)
     if(name==='connection'||name==='upgrade'||name==='content-length'||name==='transfer-encoding')p.special=name
     if(name==='content-length'){
      p.repeated=p.hasLength
      if(p.hasEncoding)return fail(p,i+1,'HPE_INVALID_CONTENT_LENGTH',"Content-Length can't be present with Transfer-Encoding")
      p.hasLength=true
     }else if(name==='transfer-encoding'){
      if(p.hasLength)return fail(p,i+1,'HPE_INVALID_TRANSFER_ENCODING',"Transfer-Encoding can't be present with Content-Length")
      p.hasEncoding=true
     }
    }
    p.token=[];p.digits=0;p.state=VALUE_START;i++;continue
   }
   if(!jsHttpTokenUnit(c))return fail(p,i,'HPE_INVALID_HEADER_TOKEN','Invalid header token')
   p.token.push(c);i++;continue
  }
  if(state===URL){
   if(c===32||c===13||c===10){
    if(over(p,i-mark))return fail(p,i,'HPE_HEADER_OVERFLOW','Header overflow')
    const first=p.token[0],url=text(p.token)
    if(p.method!=='CONNECT'&&first!==47&&first!==42&&!absolute(p.token))return fail(p,i+1,'HPE_INVALID_URL','Invalid characters in url')
    p.url=url;p.token=[]
    if(c===32){p.state=VERSION;i++;continue}
    // An HTTP/0.9 request line.
    p.major=0;p.minor=9;p.state=c===13?VERSION_LF:FIELD_START;i++;continue
   }
   if(c<33||c>=127)return fail(p,i,'HPE_INVALID_URL','Invalid char in url path')
   if(p.token.length===0){
    const alpha=(c>=97&&c<=122)||(c>=65&&c<=90)
    if(!(c===47||c===42||alpha||(p.method==='CONNECT'&&((c>=48&&c<=57)||c===91))))return fail(p,i,'HPE_INVALID_URL','Unexpected start char in url')
   }else if(p.method!=='CONNECT'&&p.token[0]!==47&&p.token[0]!==42){
    const last=p.token[p.token.length-1]
    let colon=-1
    for(let k=p.token.length-1;k>=0;k--)if(p.token[k]===58)colon=k
    if(colon<0&&c!==58&&!((c>=97&&c<=122)||(c>=65&&c<=90)))return fail(p,i,'HPE_INVALID_URL','Unexpected char in url schema')
    if(((last===58&&colon===p.token.length-1)||(last===47&&colon===p.token.length-2))&&c!==47)return fail(p,i,'HPE_INVALID_URL','Unexpected char in url schema')
   }
   p.token.push(c);i++;continue
  }
  if(state===FIELD_START){
   if(p.emptyLength)return fail(p,i,'HPE_INVALID_CONTENT_LENGTH','Empty Content-Length')
   if(c===13){p.state=HEADERS_LF;i++;continue}
   if(c===10)return fail(p,i,'HPE_INVALID_HEADER_TOKEN','Invalid header token')
   if(c===32||c===9){
    if(p.headers.length>0)return fail(p,i,'HPE_INVALID_HEADER_TOKEN','Unexpected whitespace after header value')
    if(c===32)return fail(p,i+1,'HPE_UNEXPECTED_SPACE','Unexpected space after start line')
   }
   if(!jsHttpTokenUnit(c))return fail(p,i,'HPE_INVALID_HEADER_TOKEN','Invalid header token')
   p.token=[];mark=i;p.state=FIELD;continue
  }
  if(state===VALUE_START){
   if(c===32||c===9){i++;continue}
   if(c===10)return fail(p,i+1,'HPE_INVALID_HEADER_TOKEN','Invalid header value char')
   if(c===13)p.emptyLength=p.special==='content-length'
   else if(p.repeated)return fail(p,i,'HPE_UNEXPECTED_CONTENT_LENGTH','Duplicate Content-Length')
   mark=i;p.state=VALUE;continue
  }
  if(state===VALUE_LF){
   if(c!==10)return fail(p,i,'HPE_LF_EXPECTED','Missing expected LF after header value')
   finishValue(p)
   p.token=[];p.state=FIELD_START;i++;continue
  }
  if(state===HEADERS_LF){
   if(c!==10)return fail(p,i,'HPE_STRICT','Expected LF after headers')
   i++
   const headers=p.headers
   p.headers=[]
   if(p.trailers){messageComplete(p,headers);continue}
   const connect=p.method==='CONNECT',upgrade=connect||(p.hasUpgrade&&p.connectionUpgrade)
   p.headersDone=true
   // llhttp decides the next state after the callback, from its own flags.
   const answer=p.sink.head({method:p.method,url:p.url,major:p.major,minor:p.minor,headers,upgrade,keepAlive:keepAlive(p)})
   if(answer===2){p.state=UPGRADED;return {consumed:i,code:'',reason:''}}
   if(p.chunked){p.seen=0;p.state=CHUNK_SIZE;p.token=[];p.digits=0;continue}
   if(p.hasEncoding)return fail(p,i,'HPE_INVALID_TRANSFER_ENCODING','Request has invalid `Transfer-Encoding`')
   if(p.hasLength&&p.length>0){p.remaining=p.length;p.state=BODY;continue}
   messageComplete(p,[])
   continue
  }
  if(state===START){
   if(c===13||c===10){i++;continue}
   reset(p)
   p.sink.begin()
   p.state=METHOD
   continue
  }
  if(state===METHOD){
   if(c===32){
    p.method=text(p.token)
    if(p.token.length>0&&methodMatch(p.token)===2){p.token=[];p.state=BEFORE_URL;i++;continue}
    return fail(p,i,'HPE_INVALID_METHOD','Invalid method encountered')
   }
   const exact=p.token.length>0&&methodMatch(p.token)===2
   p.token.push(c)
   if(methodMatch(p.token)===0)return fail(p,i,'HPE_INVALID_METHOD',exact?'Expected space after method':'Invalid method encountered')
   i++;continue
  }
  if(state===BEFORE_URL){
   if(c===32){i++;continue}
   mark=i;p.state=URL;continue
  }
  if(state===VERSION){
   // HTTP/d.d and CR, one byte at a time; the token is what was read.
   const n=p.token.length
   if(n===0&&c===32){i++;continue}
   if(n<5){
    if(c!==versionPrefix[n])return fail(p,i,'HPE_INVALID_CONSTANT','Expected HTTP/, RTSP/ or ICE/')
   }else if(n===5){
    if(c<48||c>57)return fail(p,i,'HPE_INVALID_VERSION','Invalid major version')
    p.major=c-48
   }else if(n===6){if(c!==46)return fail(p,i,'HPE_INVALID_VERSION','Expected dot')}
   else if(n===7){
    if(c<48||c>57)return fail(p,i,'HPE_INVALID_VERSION','Invalid minor version')
    p.minor=c-48
    if(!((p.major===1&&p.minor<=1)||(p.major===2&&p.minor===0)||(p.major===0&&p.minor===9)))return fail(p,i+1,'HPE_INVALID_VERSION','Invalid HTTP version')
    if(p.method==='PRI'){p.token=[];p.state=PREFACE;i++;continue}
   }else if(c!==13)return fail(p,i+(c===10?1:0),'HPE_INVALID_VERSION','Expected CRLF after version')
   else{p.token=[];p.state=VERSION_LF;i++;continue}
   p.token.push(c);i++;continue
  }
  if(state===PREFACE){
   if(c!==preface[p.token.length])return fail(p,i,'HPE_INVALID_VERSION','Expected HTTP/2 Connection Preface')
   p.token.push(c);i++
   if(p.token.length===preface.length)return fail(p,i,'HPE_PAUSED_H2_UPGRADE','Pause on PRI/Upgrade')
   continue
  }
  if(state===VERSION_LF){
   if(c!==10)return fail(p,i,p.minor===9?'HPE_CR_EXPECTED':'HPE_STRICT',p.minor===9?'Expected CRLF':'Expected CRLF after version')
   p.token=[];p.state=FIELD_START;i++;continue
  }
  if(state===CHUNK_SIZE){
   const digit=hexDigit(c)
   if(digit>=0){
    p.remaining=p.digits===0?digit:p.remaining*16+digit
    p.digits++
    if(p.remaining>=18446744073709551616)return fail(p,i,'HPE_INVALID_CHUNK_SIZE','Chunk size overflow')
    i++;continue
   }
   if(p.digits===0)return fail(p,i,'HPE_INVALID_CHUNK_SIZE','Invalid character in chunk size')
   if(c===13){p.state=CHUNK_SIZE_LF;i++;continue}
   if(c===59||c===32){p.extension=0;p.state=CHUNK_EXTENSION;i++;continue}
   return fail(p,i,'HPE_INVALID_CHUNK_SIZE','Invalid character in chunk size')
  }
  if(state===CHUNK_EXTENSION){
   if(c===13){p.state=CHUNK_SIZE_LF;i++;continue}
   if(!jsHttpTokenUnit(c)&&c!==61&&c!==59&&c!==34)return fail(p,i+1,'HPE_STRICT','Invalid character in chunk extensions value')
   p.extension++
   if(p.extension>16384)return fail(p,i,'HPE_CHUNK_EXTENSIONS_OVERFLOW','Chunk extensions overflow')
   i++;continue
  }
  if(state===CHUNK_SIZE_LF){
   if(c!==10)return fail(p,i,'HPE_STRICT','Expected LF after chunk size')
   i++;p.digits=0
   if(p.remaining===0){p.trailers=true;p.headers=[];p.token=[];p.seen=0;p.state=FIELD_START}
   else p.state=CHUNK_DATA
   continue
  }
  if(state===CHUNK_CR||state===CHUNK_LF){
   if(c!==(state===CHUNK_CR?13:10))return fail(p,i,'HPE_STRICT','Expected LF after chunk data')
   i++;p.remaining=0
   p.state=state===CHUNK_CR?CHUNK_LF:CHUNK_SIZE
   continue
  }
  // closed: only line ends may follow a message without keep-alive.
  if(state===CLOSED){
   if(c===13||c===10){i++;continue}
   return fail(p,i+1,'HPE_CLOSED_CONNECTION','Data after `Connection: close`')
  }
  return {consumed:i,code:'',reason:''}
 }
 const state=p.state
 if((state===URL||state===FIELD||state===VALUE)&&over(p,size-mark))return fail(p,size,'HPE_HEADER_OVERFLOW','Header overflow')
 return {consumed:size,code:'',reason:''}
}
/** llhttp_finish at the end of input. */
export function jsHttpFinish(p:JsHttpParser):JsHttpResult {
 if(p.error.length>0)return p.error[0]
 if(p.state===START||p.state===CLOSED||p.state===UPGRADED)return {consumed:0,code:'',reason:''}
 p.state=FAILED
 p.error=[{consumed:0,code:'HPE_INVALID_EOF_STATE',reason:'Invalid EOF state'}]
 return p.error[0]
}
