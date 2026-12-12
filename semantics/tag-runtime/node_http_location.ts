'use t2 static'
// Absolute HTTP(S) endpoint URLs used by the provider configuration. File
// URLs keep their own authority/drive rules; both reuse the special-URL path
// and percent-encoding algorithms.
import {jsFault} from './core.ts'
import {urlInputUnits,encodeUrlPart,normalizeUrlPath} from './node_file_location.ts'
declare function utf16StringIntrinsic(units:number[],start:number,end:number):string
export interface HttpLocation {
 selected:boolean;href:string;protocol:string;hostname:string;host:string;port:string;username:string;password:string;
 pathname:string;search:string;hash:string;origin:string
}
function initial():HttpLocation {
 return {selected:false,href:'',protocol:'',hostname:'',host:'',port:'',username:'',password:'',pathname:'',search:'',hash:'',origin:''}
}
function lower(c:number):number{return c>=65&&c<=90?c+32:c}
function digit(c:number):boolean{return c>=48&&c<=57}
function hex(c:number):boolean{return digit(c)||(c>=97&&c<=102)}
function endsInNumber(u:number[]):boolean {
 let end=u.length
 if(end!==0&&u[end-1]===46)end--
 let start=end
 while(start>0&&u[start-1]!==46)start--
 if(start===end)return false
 if(end-start>=2&&u[start]===48&&u[start+1]===120){
  for(let i=start+2;i<end;i++)if(!hex(u[i]))return false
  return true
 }
 for(let i=start;i<end;i++)if(!digit(u[i]))return false
 return true
}
function hostname(u:number[],start:number,end:number):string {
 if(start===end)return ''
 const name:number[]=[]
 for(let i=start;i<end;i++){
  const c=lower(u[i])
  if(c<=32||c===35||c===47||c===60||c===62||c===63||c===64||c===92||c===94||c===124||c===127)return ''
  if(!digit(c)&&!(c>=97&&c<=122)&&c!==45&&c!==46&&c!==95){
   jsFault('t2p: HTTP URL host needs its IDNA, escaped host or IPv6 parser');return ''
  }
  if((i===start||u[i-1]===46)&&c===120&&i+3<end&&lower(u[i+1])===110&&u[i+2]===45&&u[i+3]===45){
   jsFault('t2p: HTTP URL host needs IDNA label validation');return ''
  }
  name.push(c)
 }
 // WHATWG selects IPv4 by the last label, including legacy numeric forms.
 if(endsInNumber(name)){
  let stop=name.length
  if(name[stop-1]===46)stop--
  let begin=0,count=0
  while(begin<=stop){
   let e=begin
   while(e<stop&&name[e]!==46)e++
   if(e===begin||(e-begin>1&&name[begin]===48)){jsFault('t2p: HTTP URL uses a noncanonical IPv4 spelling');return ''}
   let value=0
   for(let i=begin;i<e;i++){
    if(!digit(name[i]))return ''
    value=value*10+(name[i]-48)
   }
   count++
   if(value>255||count>4){jsFault('t2p: HTTP URL needs its full IPv4 number algorithm');return ''}
   begin=e+1
  }
  if(count!==4){jsFault('t2p: HTTP URL needs its short IPv4 normalization');return ''}
  return utf16StringIntrinsic(name,0,stop)
 }
 return utf16StringIntrinsic(name,0,name.length)
}
export function nodeHttpLocation(input:string):HttpLocation {return nodeWebLocation(input,false)}
export function nodeWebLocation(input:string,websocket:boolean):HttpLocation {
 const out=initial(),u=urlInputUnits(input)
 let at=0
 while(at<u.length&&u[at]!==58&&at<5)at++
 if(at===u.length||u[at]!==58)return out
 const scheme:number[]=[]
 for(let i=0;i<at;i++)scheme.push(lower(u[i]))
 const name=utf16StringIntrinsic(scheme,0,scheme.length)
 if(name!=='http'&&name!=='https'&&!(websocket&&(name==='ws'||name==='wss')))return out
 out.selected=true;out.protocol=name+':';at++
 if(at+1>=u.length||u[at]!==47||u[at+1]!==47){jsFault('t2p: HTTP URL needs its special authority slash handling');return out}
 at+=2
 if(websocket)while(at<u.length&&(u[at]===47||u[at]===92))at++
 let stop=at
 while(stop<u.length&&u[stop]!==47&&u[stop]!==92&&u[stop]!==63&&u[stop]!==35)stop++
 if(stop===at&&stop<u.length&&(u[stop]===47||u[stop]===92)){jsFault('t2p: HTTP URL needs its special authority slash handling');return out}
 let userEnd=-1
 for(let i=at;i<stop;i++)if(u[i]===64)userEnd=i
 if(userEnd>=0){
  let colon=at
  while(colon<userEnd&&u[colon]!==58)colon++
  out.username=encodeUrlPart(utf16StringIntrinsic(u,at,colon),'userinfo')
  if(colon<userEnd)out.password=encodeUrlPart(utf16StringIntrinsic(u,colon+1,userEnd),'userinfo')
  at=userEnd+1
 }
 let split=at
 while(split<stop&&u[split]!==58)split++
 out.hostname=hostname(u,at,split)
 if(out.hostname==='')return out
 if(split<stop&&split+1<stop){
  let number=0
  for(let i=split+1;i<stop;i++){
   if(!digit(u[i]))return out
   number=number*10+(u[i]-48)
   if(number>65535)return out
  }
  const defaultPort=name==='https'||name==='wss'?443:80
  if(number!==defaultPort)out.port=''+number
 }
 out.host=out.hostname+(out.port===''?'':':'+out.port)
 let pathEnd=stop
 while(pathEnd<u.length&&u[pathEnd]!==63&&u[pathEnd]!==35){if(u[pathEnd]===92)u[pathEnd]=47;pathEnd++}
 out.pathname=pathEnd===stop?'/':normalizeUrlPath(utf16StringIntrinsic(u,stop,pathEnd),false)
 let hash=pathEnd
 while(hash<u.length&&u[hash]!==35)hash++
 let query='',fragment=''
 if(pathEnd<u.length&&u[pathEnd]===63)query='?'+encodeUrlPart(utf16StringIntrinsic(u,pathEnd+1,hash),'query')
 if(hash<u.length)fragment='#'+encodeUrlPart(utf16StringIntrinsic(u,hash+1,u.length),'fragment')
 out.search=query==='?'?'':query;out.hash=fragment==='#'?'':fragment
 let user=out.username
 if(out.password!=='')user+=':'+out.password
 if(user!=='')user+='@'
 out.origin=out.protocol+'//'+out.host
 out.href=out.protocol+'//'+user+out.host+out.pathname+query+fragment
 return out
}

// Hierarchical, non-special application URLs have an opaque host. In contrast
// with HTTP, its case and literal backslashes in the path are significant.
export function nodeApplicationLocation(input:string):HttpLocation {
 const out=initial(),u=urlInputUnits(input)
 if(u.length===0||!((lower(u[0])>=97)&&(lower(u[0])<=122)))return out
 let end=0,scheme=''
 while(end<u.length&&u[end]!==58){
  const c=lower(u[end])
  if(!(c>=97&&c<=122)&&!digit(c)&&c!==43&&c!==45&&c!==46)return out
  scheme+=utf16StringIntrinsic([c],0,1);end++
 }
 if(end+2>=u.length||u[end+1]!==47||u[end+2]!==47)return out
 if(scheme==='http'||scheme==='https'||scheme==='file'||scheme==='ftp'||scheme==='ws'||scheme==='wss'||scheme==='blob')return out
 out.selected=true
 let at=end+3
 while(at<u.length&&u[at]!==47&&u[at]!==63&&u[at]!==35){
  const c=u[at]
  if(!(lower(c)>=97&&lower(c)<=122)&&!digit(c)&&c!==45&&c!==46&&c!==95){
   jsFault('t2p: application URL needs its extended opaque-host or authority protocol');return out
  }
  at++
 }
 if(at===end+3){jsFault('t2p: application URL requires a nonempty authority');return out}
 out.protocol=scheme+':';out.host=utf16StringIntrinsic(u,end+3,at);out.hostname=out.host;out.origin='null'
 let stop=at
 while(stop<u.length&&u[stop]!==63&&u[stop]!==35)stop++
 if(at<stop)out.pathname=normalizeUrlPath(utf16StringIntrinsic(u,at,stop),false)
 let hash=stop
 while(hash<u.length&&u[hash]!==35)hash++
 let query='',fragment=''
 if(stop<u.length&&u[stop]===63)query='?'+encodeUrlPart(utf16StringIntrinsic(u,stop+1,hash),'ordinary-query')
 if(hash<u.length)fragment='#'+encodeUrlPart(utf16StringIntrinsic(u,hash+1,u.length),'fragment')
 out.search=query==='?'?'':query;out.hash=fragment==='#'?'':fragment
 out.href=out.protocol+'//'+out.host+out.pathname+query+fragment
 return out
}
