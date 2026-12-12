'use t2 static'
// The Darwin mkdtemp profile uses secure uniform digits and an atomic mkdir
// per candidate. On EEXIST the low digit advances first, carrying when each
// digit returns to its starting value. See LICENSE.darwin-mktemp.
import {JsValue,jsArg,jsCall,jsFault,jsGet,jsObjectValue,newObject,jsNull,jsSourceCallable,jsString,jsThrow,jsUndefined} from './core.ts'
import {type PromiseCapability} from './promise.ts'
import {jsNodeFilesystemSubmit} from './node_filesystem_tasks.ts'
import {encodingName} from './node_fs_options.ts'
import {nodeFileOptions} from './node_write_options.ts'
import {nodeFilesystemNamedPath,nodeFilesystemErrorFrom,nodeFilesystemStart,nodeFilesystemAsyncFunction} from './node_filesystem_common.ts'
import {nodeRenameErrors} from './node_rename_metadata.ts'
import {hostEntropyBytes} from './host_entropy.ts'
import {hostFilesystemMkdirSync,hostFilesystemPathTypeSync,hostFilesystemMkdir,type HostFilesystemReply} from './host_filesystem.ts'
import {hostProcessPlatform} from './host_process.ts'
import {utf8Encode} from './utf8.ts'

declare function utf16UnitsIntrinsic(text:string):number[]
declare function utf16StringIntrinsic(units:number[], low:number, high:number):string
const alphabet = utf16UnitsIntrinsic('0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz')
let createBinding:JsValue = jsUndefined()
let promiseBinding:JsValue = jsUndefined()

function failure(code:string, template:string):JsValue {
  return jsThrow(nodeFilesystemErrorFrom(nodeRenameErrors,code,template,'mkdtemp',true))
}
interface TempSuffix {digits:number[];first:number[]}
function freshSuffix():TempSuffix {
  const digits:number[]=[]
  const first:number[]=[]
  while (digits.length < 6) {
    const bytes=hostEntropyBytes(6-digits.length)
    for (let i=0;i<bytes.length;i++) {
      if (bytes[i]<248) {
        const digit=bytes[i]%62
        digits.push(digit)
        first.push(digit)
      }
    }
  }
  return {digits,first}
}
function candidate(prefix:string,suffix:TempSuffix):string {
  const units:number[]=[]
  for(let i=0;i<suffix.digits.length;i++)units.push(alphabet[suffix.digits[i]])
  return prefix+utf16StringIntrinsic(units,0,units.length)
}
function advance(suffix:TempSuffix):boolean {
  for(let i=0;i<suffix.digits.length;i++){
    suffix.digits[i]=(suffix.digits[i]+1)%62
    if(suffix.digits[i]!==suffix.first[i])return true
  }
  return false
}
function parentPath(prefix:string):string {
  const units=utf16UnitsIntrinsic(prefix)
  let slash=units.length-1
  while(slash>0 && units[slash]!==47)slash--
  return slash>0?utf16StringIntrinsic(units,0,slash):''
}
function create(prefix:string):JsValue {
  const template=prefix+'XXXXXX'
  if(utf8Encode(template).length>=1024)return failure('ENAMETOOLONG',template)
  const suffix=freshSuffix(),parent=parentPath(prefix)
  if(parent!==''){
    const reply=hostFilesystemPathTypeSync(parent)
    if(reply.code!=='')return failure(reply.code,template)
    if(reply.count!==1)return failure('ENOTDIR',template)
  }
  for(;;){
    const path=candidate(prefix,suffix),reply=hostFilesystemMkdirSync(path,448)
    if(reply.code==='')return jsString(path)
    if(reply.code!=='EEXIST'||!advance(suffix))return failure(reply.code,template)
  }
}
function tempPrefix(args:JsValue[],name:string):string {
  const defaults=jsObjectValue(newObject(jsNull(), {kind:'ordinary'}))
  const options=nodeFileOptions(jsArg(args,1),defaults,name)
  const prefix=nodeFilesystemNamedPath(jsArg(args,0),'prefix')
  const units=utf16UnitsIntrinsic(prefix)
  if(units.length>0 && units[units.length-1]===88)jsFault('t2p: '+name+' prefix ending in X needs the nonportable-template warning')
  const enc=jsGet(options,'encoding')
  if(enc.kind!=='undefined' && enc.kind!=='null' && !(enc.kind==='string' && (enc.value==='' || encodingName(enc.value)==='utf8' || encodingName(enc.value)==='utf-8')))
    jsFault('t2p: '+name+' result requires its selected path encoding')
  if(hostProcessPlatform()!=='macos')jsFault('t2p: '+name+' requires the qualified Darwin template provider')
  return prefix
}
function mkdtemp(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue {
  return create(tempPrefix(args,'mkdtempSync'))
}
export function jsNodeMkdtempSync(source:string):JsValue {
  if (createBinding.kind==='undefined') createBinding=jsSourceCallable('mkdtempSync',2,source,true,true,mkdtemp)
  return createBinding
}
function rejectTemp(native:PromiseCapability,code:string,path:string):void {
  jsCall(native.reject,jsUndefined(),[nodeFilesystemErrorFrom(nodeRenameErrors,code,path,'mkdtemp',true)])
}
function submitCandidate(prefix:string,suffix:TempSuffix,native:PromiseCapability):void {
  const path=candidate(prefix,suffix)
  jsNodeFilesystemSubmit(hostFilesystemMkdir(path,448),(reply:HostFilesystemReply):void=>{
    if(reply.code==='')jsCall(native.resolve,jsUndefined(),[jsString(path)])
    else if(reply.code==='EEXIST'&&advance(suffix))submitCandidate(prefix,suffix,native)
    else rejectTemp(native,reply.code,path)
  })
}
export function jsNodeMkdtemp(source:string):JsValue {
  if(promiseBinding.kind==='undefined'){
    promiseBinding=nodeFilesystemAsyncFunction('mkdtemp',2,source,(args:JsValue[],native:PromiseCapability):void=>{
      const prefix=tempPrefix(args,'mkdtemp'),template=prefix+'XXXXXX'
      nodeFilesystemStart()
      // At PATH_MAX Darwin rejects the literal template before substituting its
      // suffix. Pass the exact bytes to the queued mkdir so it returns that errno.
      if(utf8Encode(template).length>=1024){
        jsNodeFilesystemSubmit(hostFilesystemMkdir(template,448),(reply:HostFilesystemReply):void=>{
          rejectTemp(native,reply.code,template)
        })
        return
      }
      // mkdir resolves the parent and creates the candidate in one worker turn.
      submitCandidate(prefix,freshSuffix(),native)
    })
  }
  return promiseBinding
}
