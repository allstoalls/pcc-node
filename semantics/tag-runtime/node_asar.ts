'use t2 static'
// Realpath consults ASAR metadata only. A package carries trusted SHA-256
// header digests; the archive and its unpacked siblings are deployed resources.
import {JsValue,jsUndefined,jsString,jsNumber,jsTruthy,jsIsArray,jsGet,jsSet,jsHasOwnProperty,
 jsErrorNew,jsErrorClass,jsThrow,jsFault} from './core.ts'
import {hostFilesystemOpenSync,hostFilesystemCloseSync,hostFilesystemReadSync,hostFilesystemPathTypeSync,type HostFilesystemRequest} from './host_filesystem.ts'
import {hostProcessEnvironment,hostProcessPlatform} from './host_process.ts'
import {nodeFilesystemHasAsar} from './node_filesystem_common.ts'
import {jsNodeProcess} from './node_process.ts'
import {nodeSha256Bytes} from './node_crypto.ts'
import {jsJsonParse} from './json.ts'
import {utf8Decode,utf8Decoder} from './utf8.ts'
import {posixNormalize,posixIsAbsolute} from './posix_path.ts'
declare function utf16UnitsIntrinsic(value:string):number[]
declare function utf16StringIntrinsic(units:number[],a:number,b:number):string

export interface AsarEntry {archive:string; member:string; file:boolean}
interface CachedArchive {path:string; header:JsValue}
interface Candidate {path:string; directory:boolean}
const trusted:string[]=[]
const archives:CachedArchive[]=[]
const candidates:Candidate[]=[]
const envNoAsar=hostProcessEnvironment('ELECTRON_NO_ASAR').value!==''
export function jsTrustAsarHeader(digest:string):void {trusted.push(digest)}

function readBytes(fd:HostFilesystemRequest,size:number):number[] {
 const result:number[]=[]
 while(result.length<size){
  const left=size-result.length
  const reply=hostFilesystemReadSync(fd,left<8192?left:8192)
  if(reply.code!==''||reply.count===0)return []
  for(let i=0;i<reply.data.length;i++)result.push(reply.data[i])
 }
 return result
}
function word(bytes:number[],i:number):number {
 return bytes[i]+bytes[i+1]*256+bytes[i+2]*65536+bytes[i+3]*16777216
}
function invalid(path:string):JsValue {return jsThrow(jsErrorNew(jsErrorClass(),'Invalid package '+path))}
function header(path:string):JsValue {
 for(let i=0;i<archives.length;i++)if(archives[i].path===path)return archives[i].header
 if(trusted.length===0)return jsFault('t2p: ASAR realpath requires a trusted deployment header digest')
 const opened=hostFilesystemOpenSync(path,0,'r')
 if(opened.code!=='')return invalid(path)
 const fd:HostFilesystemRequest={low:opened.low,high:opened.high}
 try {
  const prefix=readBytes(fd,8)
  if(prefix.length!==8||word(prefix,0)!==4)return invalid(path)
  const size=word(prefix,4)
  if(size>16777216)return jsFault('t2p: ASAR header exceeds the 16 MiB metadata profile')
  if(size<8||size%4!==0)return invalid(path)
  const framing=readBytes(fd,8)
  if(framing.length!==8||word(framing,0)!==size-4)return invalid(path)
  const length=word(framing,4),padding=size-8-length
  if(padding<0||padding>3)return invalid(path)
  const data=readBytes(fd,length)
  if(data.length!==length||readBytes(fd,padding).length!==padding)return invalid(path)
  const digest=nodeSha256Bytes(data)
  let approved=false
  for(let i=0;i<trusted.length;i++)if(trusted[i]===digest)approved=true
  if(!approved)return jsFault('t2p: ASAR header digest differs from the deployed resource catalog')
  let parsed=jsUndefined()
  try{parsed=jsJsonParse(utf8Decode(utf8Decoder(),data,true),jsUndefined())}catch(error){return invalid(path)}
  if(parsed.kind!=='object'||jsIsArray(parsed))return invalid(path)
  archives.push({path,header:parsed})
  return parsed
 }finally{hostFilesystemCloseSync(fd)}
}
function own(dict:JsValue,key:string):JsValue {
 if(dict.kind!=='object'||jsIsArray(dict)||!jsHasOwnProperty(dict,key))return jsUndefined()
 return jsGet(dict,key)
}
function lookup(root:JsValue,path:string,depth:number):JsValue {
 const u=utf16UnitsIntrinsic(path)
 let node=root,start=0
 for(let i=0;i<=u.length;i++){
  if(i<u.length&&u[i]!==47)continue
  if(i>start){
   const link=own(node,'link')
   if(link.kind==='string'){
    if(depth>=40)return jsUndefined()
    node=lookup(root,link.value,depth+1)
   }
   node=own(own(node,'files'),utf16StringIntrinsic(u,start,i))
   if(node.kind!=='object'||jsIsArray(node))return jsUndefined()
  }
  start=i+1
 }
 return node
}
function isDirectory(path:string):boolean {
 for(let i=0;i<candidates.length;i++)if(candidates[i].path===path)return candidates[i].directory
 const type=hostFilesystemPathTypeSync(path)
 if(type.code!=='')return false
 if(type.count!==1&&type.count!==2){jsFault('t2p: ASAR deployment requires a regular archive');return false}
 const directory=type.count===1
 candidates.push({path,directory})
 return directory
}
function suffix(u:number[],start:number,end:number):boolean {
 return end-start>=5&&u[end-5]===46&&(u[end-4]===97||u[end-4]===65)&&(u[end-3]===115||u[end-3]===83)&&
   (u[end-2]===97||u[end-2]===65)&&(u[end-1]===114||u[end-1]===82)
}
export function nodeAsarEntry(path:string):AsarEntry {
 const none:AsarEntry={archive:'',member:'',file:false}
 if(!nodeFilesystemHasAsar(path)||envNoAsar||jsTruthy(jsGet(jsNodeProcess(),'noAsar')))return none
 if(hostProcessPlatform()!=='macos'||!posixIsAbsolute(path)){
  jsFault('t2p: ASAR metadata lookup requires an absolute deployed Darwin path')
  return none
 }
 const u=utf16UnitsIntrinsic(posixNormalize(path))
 let length=u.length
 while(length>0&&u[length-1]===47)length--
 let end=length
 while(end>0){
  let start=end
  while(start>0&&u[start-1]!==47)start--
  if(suffix(u,start,end)){
   const archive=utf16StringIntrinsic(u,0,end)
   if(!isDirectory(archive)){
    const member=end===length?'':utf16StringIntrinsic(u,end+1,length)
    const root=header(archive),node=lookup(root,member,0)
    if(node.kind!=='object'){
     const err=jsErrorNew(jsErrorClass(),'ENOENT, '+member+' not found in '+archive)
     jsSet(err,'code',jsString('ENOENT'));jsSet(err,'errno',jsNumber(-2));jsThrow(err)
     return none
    }
    const link=own(node,'link')
    const selected=link.kind==='string'?link.value:member
    const actual=link.kind==='string'?lookup(root,selected,0):node
    const size=own(actual,'size')
    return {archive,member:selected,file:size.kind==='number'}
   }
  }
  end=start-1
 }
 return none
}
