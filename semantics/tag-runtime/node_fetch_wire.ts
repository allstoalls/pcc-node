'use t2 static'
// HTTP/1 framing for the streamed loopback provider. Header parsing uses
// bytes; body data is never decoded as text here.
import {jsThrowTypeError} from './core.ts'
declare function utf16UnitsIntrinsic(s:string):number[]
declare function utf16StringIntrinsic(u:number[],a:number,b:number):string
export interface HttpField { name:string; value:string }
export interface HttpHead { status:number; reason:string; fields:HttpField[] }
export interface HttpBodyFraming { mode:string; remaining:number; phase:string; done:boolean }
export function lowerAscii(s:string):string{
 const u=utf16UnitsIntrinsic(s)
 for(let i=0;i<u.length;i++)if(u[i]>=65&&u[i]<=90)u[i]+=32
 return utf16StringIntrinsic(u,0,u.length)
}
export function headerName(s:string):boolean{
 const u=utf16UnitsIntrinsic(s)
 if(u.length===0)return false
 for(let i=0;i<u.length;i++){
  const b=u[i]
  if(!(b>=65&&b<=90||b>=97&&b<=122||b>=48&&b<=57||b===33||b===35||b===36||b===37||b===38||b===39||b===42||b===43||b===45||b===46||b===94||b===95||b===96||b===124||b===126))return false
 }
 return true
}
export function fieldText(s:string):string{
 const u=utf16UnitsIntrinsic(s)
 let a=0,b=u.length
 while(a<b&&(u[a]===32||u[a]===9))a++
 while(b>a&&(u[b-1]===32||u[b-1]===9))b--
 for(let i=a;i<b;i++)if(u[i]<32&&u[i]!==9||u[i]===127||u[i]>255){jsThrowTypeError('Invalid HTTP header value');return ''}
 return utf16StringIntrinsic(u,a,b)
}
export function field(fields:HttpField[],name:string):string{
 let result='',seen=false
 for(let i=0;i<fields.length;i++)if(fields[i].name===name){if(seen)result+=name==='cookie'?'; ':', ';result+=fields[i].value;seen=true}
 return result
}
export function hasField(fields:HttpField[],name:string):boolean{
 for(let i=0;i<fields.length;i++)if(fields[i].name===name)return true
 return false
}
function indexCrlf(buf:number[],from:number):number{
 for(let i=from;i+1<buf.length;i++)if(buf[i]===13&&buf[i+1]===10)return i
 return -1
}
export function takeWire(buf:number[],n:number):number[]{
 const bytes:number[]=[]
 for(let i=0;i<n;i++)bytes.push(buf[i])
 for(let i=n;i<buf.length;i++)buf[i-n]=buf[i]
 for(let i=0;i<n;i++)buf.pop()
 return bytes
}
function malformed():void{jsThrowTypeError('fetch failed')}
function parseField(bytes:number[],start:number,end:number):HttpField{
 let colon=start
 while(colon<end&&bytes[colon]!==58)colon++
 const name=lowerAscii(utf16StringIntrinsic(bytes,start,colon))
 if(colon===end||!headerName(name))malformed()
 return {name,value:fieldText(utf16StringIntrinsic(bytes,colon+1,end))}
}
export function readHttpHead(buf:number[]):HttpHead[]{
 let end=0
 while(end+3<buf.length&&(buf[end]!==13||buf[end+1]!==10||buf[end+2]!==13||buf[end+3]!==10))end++
 if(end>65536)malformed()
 if(end+3>=buf.length)return []
 const bytes=takeWire(buf,end+4),line=indexCrlf(bytes,0)
 if(line<12)malformed()
 const prefix=utf16StringIntrinsic(bytes,0,7)
 if(prefix!=='HTTP/1.'||(bytes[7]!==48&&bytes[7]!==49)||bytes[8]!==32)malformed()
 let status=0
 for(let i=9;i<12;i++){if(bytes[i]<48||bytes[i]>57)malformed();status=status*10+bytes[i]-48}
 if(status<100||status>599||(line>12&&bytes[12]!==32))malformed()
 const reason=line===12?'':utf16StringIntrinsic(bytes,13,line),fields:HttpField[]=[]
 let start=line+2
 while(start<end){const stop=indexCrlf(bytes,start);fields.push(parseField(bytes,start,stop));start=stop+2}
 const head:HttpHead={status,reason,fields}
 return [head]
}
function numberText(s:string,base:number):number{
 const u=utf16UnitsIntrinsic(lowerAscii(s));let n=0
 if(u.length===0)malformed()
 for(let i=0;i<u.length;i++){const c=u[i],digit=c>=48&&c<=57?c-48:c>=97&&c<=102?c-87:16;if(digit>=base)malformed();n=n*base+digit;if(n>9007199254740991)malformed()}
 return n
}
export function bodyFraming(h:HttpHead):HttpBodyFraming{
 const transfer=lowerAscii(field(h.fields,'transfer-encoding')),size=field(h.fields,'content-length')
 const framing:HttpBodyFraming={mode:'close',remaining:0,phase:'size',done:false}
 if(h.status===204||h.status===205||h.status===304){framing.done=true;return framing}
 if(transfer!==''){
  if(transfer!=='chunked'||hasField(h.fields,'content-length'))malformed()
  framing.mode='chunked'
 }else if(hasField(h.fields,'content-length')){
  framing.mode='fixed';framing.remaining=numberText(size,10);framing.done=framing.remaining===0
 }
 return framing
}
// Return one available payload prefix. Chunk headers, delimiters and trailers
// may themselves span socket reads.
export function readHttpBody(f:HttpBodyFraming,buf:number[],eof:boolean):number[]{
 if(f.done)return []
 if(f.mode==='close'){f.done=eof;return takeWire(buf,buf.length)}
 if(f.mode==='fixed'){
  const n=buf.length<f.remaining?buf.length:f.remaining;f.remaining-=n;f.done=f.remaining===0
  if(eof&&!f.done)malformed()
  return takeWire(buf,n)
 }
 while(!f.done){
  if(f.phase==='data'){
   const n=buf.length<f.remaining?buf.length:f.remaining
   f.remaining-=n;if(f.remaining===0)f.phase='delimiter'
   if(n!==0)return takeWire(buf,n)
   break
  }
  const end=indexCrlf(buf,0)
  if(end<0){if(buf.length>8192)malformed();break}
  const line=takeWire(buf,end+2)
  if(f.phase==='delimiter'){if(end!==0)malformed();f.phase='size'}
  else if(f.phase==='trailers'){if(end===0)f.done=true;else parseField(line,0,end)}
  else{
   let ext=0;while(ext<end&&line[ext]!==59)ext++
   f.remaining=numberText(utf16StringIntrinsic(line,0,ext),16)
   f.phase=f.remaining===0?'trailers':'data'
  }
 }
 if(eof&&!f.done)malformed()
 return []
}
