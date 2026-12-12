'use t2 static'
// Local file URL resolution. Delimiters are split before encoding, encoded
// dots participate in path shortening, and repeated path separators survive.
import {jsFault} from './core.ts'
import {utf8Encode} from './utf8.ts'
declare function utf16UnitsIntrinsic(s:string):number[]
declare function utf16StringIntrinsic(u:number[],low:number,high:number):string

interface Location { valid:boolean; path:string; query:string; fragment:string }
function invalid():Location {return {valid:false,path:'',query:'',fragment:''}}
export function urlInputUnits(value:string):number[] {
  const units=utf16UnitsIntrinsic(value)
  let a=0,b=units.length
  while(a<b&&units[a]<=32)a++
  while(b>a&&units[b-1]<=32)b--
  const result:number[]=[]
  for(let i=a;i<b;i++)if(units[i]!==9&&units[i]!==10&&units[i]!==13)result.push(units[i])
  return result
}
function letter(c:number):boolean {return (c>=65&&c<=90)||(c>=97&&c<=122)}
function lower(c:number):number {return c>=65&&c<=90?c+32:c}
export function encodeUrlPart(value:string, part:string):string {
  const bytes=utf8Encode(value), hex=utf16UnitsIntrinsic('0123456789ABCDEF'), out:number[]=[]
  for(let i=0;i<bytes.length;i++){
    const b=bytes[i]
    let escape=b<=32||b>=127||b===34||b===60||b===62
    if(part==='path'||part==='userinfo')escape=escape||b===35||b===63||b===94||b===96||b===123||b===125
    if(part==='userinfo')escape=escape||b===47||b===58||b===59||b===61||b===64||b===91||b===92||b===93||b===124
    if(part==='query')escape=escape||b===35||b===39
    if(part==='fragment')escape=escape||b===96
    if(escape){out.push(37);out.push(hex[(b-b%16)/16]);out.push(hex[b%16])}
    else out.push(b)
  }
  return utf16StringIntrinsic(out,0,out.length)
}
function dots(units:number[],a:number,b:number):number {
  let n=0
  while(a<b){
    if(units[a]===46)a++
    else if(a+2<b&&units[a]===37&&units[a+1]===50&&lower(units[a+2])===101)a+=3
    else return 0
    n++
  }
  return n
}
export function normalizeUrlPath(value:string,file:boolean):string {
  const units=utf16UnitsIntrinsic(value)
  const segments:string[]=[]
  let start=1
  for(let i=1;i<=units.length;i++){
    if(i<units.length&&units[i]!==47)continue
    const count=dots(units,start,i)
    if(count===1||count===2){
      if(count===2&&segments.length>0)segments.pop()
      if(i===units.length)segments.push('')
    }else{
      if(file&&segments.length===0&&i-start===2&&letter(units[start])&&(units[start+1]===58||units[start+1]===124)){
        jsFault('t2p: file URL drive roots require their Windows drive-letter semantics')
        return ''
      }
      segments.push(encodeUrlPart(utf16StringIntrinsic(units,start,i),'path'))
    }
    start=i+1
  }
  let path=''
  for(let i=0;i<segments.length;i++)path+='/'+segments[i]
  return path
}
function parse(value:string,base:Location):Location {
  const u=urlInputUnits(value)
  let at=0,colon=0
  if(u.length>0&&letter(u[0])){
    colon=1
    while(colon<u.length&&(letter(u[colon])||(u[colon]>=48&&u[colon]<=57)||u[colon]===43||u[colon]===45||u[colon]===46))colon++
  }
  if(colon>0&&colon<u.length&&u[colon]===58){
    if(colon!==4||lower(u[0])!==102||lower(u[1])!==105||lower(u[2])!==108||lower(u[3])!==101){
      jsFault('t2p: the Node URL constructor needs its original non-file scheme parser')
      return invalid()
    }
    at=colon+1
  }else if(!base.valid)return invalid()
  let end=at
  while(end<u.length&&u[end]!==63&&u[end]!==35){
    if(u[end]===92)u[end]=47
    end++
  }
  let hash=end
  while(hash<u.length&&u[hash]!==35)hash++
  let query=end<u.length&&u[end]===63?'?'+encodeUrlPart(utf16StringIntrinsic(u,end+1,hash),'query'):''
  const fragment=hash<u.length?'#'+encodeUrlPart(utf16StringIntrinsic(u,hash+1,u.length),'fragment'):''
  let authority=false
  if(at+1<end&&u[at]===47&&u[at+1]===47){
    authority=true
    let stop=at+2
    while(stop<end&&u[stop]!==47)stop++
    if(stop>at+2){
      const host:number[]=[]
      for(let i=at+2;i<stop;i++)host.push(lower(u[i]))
      if(utf16StringIntrinsic(host,0,host.length)!=='localhost'){
        jsFault('t2p: the Node file URL constructor needs its nonlocal authority parser')
        return invalid()
      }
    }
    at=stop
  }
  let path=''
  if(at===end){
    path=authority||!base.valid?'/':base.path
    if(!authority&&base.valid&&query==='')query=base.query
  }else if(u[at]===47)path=normalizeUrlPath(utf16StringIntrinsic(u,at,end),true)
  else{
    const parent=utf16UnitsIntrinsic(authority||!base.valid?'/':base.path)
    let last=parent.length
    while(last>0&&parent[last-1]!==47)last--
    path=normalizeUrlPath(utf16StringIntrinsic(parent,0,last)+utf16StringIntrinsic(u,at,end),true)
  }
  return {valid:true,path,query,fragment}
}
// An empty result represents an invalid URL or base. Unadmitted valid schemes
// and authority forms retain a separate source capability boundary.
export function resolveNodeFileHref(input:string,base:string,hasBase:boolean):string {
  let parent=invalid()
  if(hasBase){parent=parse(base,parent);if(!parent.valid)return ''}
  const loc=parse(input,parent)
  return loc.valid?'file://'+loc.path+loc.query+loc.fragment:''
}

// Node's ESM resolver treats these path forms relative to the parent. A file:
// URL is parsed independently (in particular, file:name starts at /).
// An empty result leaves package, builtin and other scheme selection to the loader.
export function nodeImportFileHref(specifier:string,parentHref:string):string {
  const raw=utf16UnitsIntrinsic(specifier)
  if(raw.length!==0&&(raw[0]===47||specifier==='.'||specifier==='..'||
      (raw[0]===46&&raw.length>1&&(raw[1]===47||(raw[1]===46&&raw.length>2&&raw[2]===47))))){
    return resolveNodeFileHref(specifier,parentHref,true)
  }
  const units=urlInputUnits(specifier)
  if(units.length>=5&&lower(units[0])===102&&lower(units[1])===105&&lower(units[2])===108&&lower(units[3])===101&&units[4]===58)
    return resolveNodeFileHref(specifier,'',false)
  return ''
}
