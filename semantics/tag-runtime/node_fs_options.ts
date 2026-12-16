'use t2 static'
import {type JsValue,jsToString,jsThrow,jsFault,jsTypeErrorClass,jsRangeErrorClass,jsTruthy,jsNumber} from './core.ts'
import {jsNodeError,jsNodeReceived,jsNodeRangeReceived} from './node_errors.ts'
declare function utf16UnitsIntrinsic(text:string):number[]
declare function utf16StringIntrinsic(units:number[],low:number,high:number):string
// util.inspect of a string inside an internal/errors message: single quotes
// unless the text holds one. Escapes and mixed quotes need source inspect.
export function inspected(value:JsValue):string {
 if(value.kind==='boolean')return jsToString(value)
 if(value.kind!=='string'){jsFault('t2p: fs argument diagnostics for this value require source inspect');return ''}
 const units=utf16UnitsIntrinsic(value.value)
 let single=false
 let double=false
 for(let i=0;i<units.length;i++){
  const unit=units[i]
  if(unit===39)single=true
  else if(unit===34)double=true
  else if(unit<32||unit===92||unit===96||unit===127){jsFault('t2p: fs argument diagnostics for this string require source inspect');return ''}
 }
 if(!single)return `'${value.value}'`
 if(!double)return `"${value.value}"`
 jsFault('t2p: fs argument diagnostics for this string require source inspect');return ''
}
export function outOfRange(name:string,range:string,value:number):void {
 jsThrow(jsNodeError(jsRangeErrorClass(),'ERR_OUT_OF_RANGE',`The value of "${name}" is out of range. It must be ${range}. Received ${jsNodeRangeReceived(value)}`))
}
export function integral(value:number):boolean {return value===value&&value!==1/0&&value!==-1/0&&value%1===0}
// Shared parseFileMode policy; each source API supplies its native default.
export function nodeFilesystemMode(value:JsValue,defaultMode:number):number {
 return nodeFilesystemNamedMode(value,jsNumber(defaultMode),'mode')
}
export function nodeFilesystemNamedMode(value:JsValue,fallback:JsValue,name:string):number {
 let selected:JsValue=value
 if(selected.kind==='undefined'||selected.kind==='null')selected=fallback
 const member=name==='options.mode'?'property':'argument'
 let mode=0
 if(selected.kind==='string'){
  const units=utf16UnitsIntrinsic(selected.value)
  let octal=units.length!==0
  for(let i=0;i<units.length;i++)if(units[i]<48||units[i]>55)octal=false
  if(!octal){
   jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_VALUE',`The ${member} '${name}' must be a 32-bit unsigned integer or an octal string. Received ${inspected(selected)}`));return 0
  }
  for(let i=0;i<units.length;i++)mode=mode*8+(units[i]-48)
 }else if(selected.kind==='number')mode=selected.value
 else{
  jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',`The "${name}" ${member} must be of type number. Received ${jsNodeReceived(selected)}`));return 0
 }
 if(!integral(mode)){outOfRange(name,'an integer',mode);return 0}
 if(mode<0||mode>4294967295){outOfRange(name,'>= 0 && <= 4294967295',mode);return 0}
 if(mode>511){jsFault('t2p: file modes beyond the permission bits require their native profile');return 0}
 return mode
}

// stringToFlags for openSync: the write-only creations are admitted dispositions.
export function openWriteFlags(value:JsValue):string {
 if(value.kind==='string'&&(value.value==='w'||value.value==='a'||value.value==='wx'||value.value==='xw'))return value.value
 refusedFlags(value);return ''
}
function refusedFlags(value:JsValue):void {
 if(value.kind==='number'){
  if(!integral(value.value)){outOfRange('flags','an integer',value.value);return}
  if(value.value< -2147483648||value.value>2147483647){outOfRange('flags','>= -2147483648 && <= 2147483647',value.value);return}
  jsFault('t2p: numeric open flags require their native platform constants');return
 }
 if(value.kind==='undefined'||value.kind==='null'){jsFault("t2p: openSync flag 'r' requires its admitted native disposition");return}
 if(value.kind==='string'){
  const flags=value.value
  if(flags==='r'||flags==='rs'||flags==='sr'||flags==='r+'||flags==='rs+'||flags==='sr+'||flags==='w+'||flags==='wx+'||flags==='xw+'||
     flags==='ax'||flags==='xa'||flags==='as'||flags==='sa'||flags==='a+'||flags==='ax+'||flags==='xa+'||flags==='as+'||flags==='sa+'){
   jsFault(`t2p: openSync flag '${flags}' requires its admitted native disposition`);return
  }
 }
 jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_VALUE',`The argument 'flags' is invalid. Received ${inspected(value)}`))
}

function encodingInspected(value:JsValue):string {
 if(value.kind==='number')return jsNodeRangeReceived(value.value)
 if(value.kind==='null'||value.kind==='undefined')return jsToString(value)
 return inspected(value)
}
export function encodingName(text:string):string {
 const units=utf16UnitsIntrinsic(text)
 for(let i=0;i<units.length;i++)if(units[i]>=65&&units[i]<=90)units[i]+=32
 return utf16StringIntrinsic(units,0,units.length)
}
export function validEncoding(value:JsValue):void {
 if(!jsTruthy(value))return
 if(value.kind==='string'){
  const v=encodingName(value.value)
  if(v==='utf8'||v==='utf-8'||v==='UTF8'||v==='UTF-8'||v==='ascii'||v==='latin1'||v==='binary'||v==='hex'||v==='base64'||v==='base64url'||v==='ucs2'||v==='ucs-2'||v==='utf16le'||v==='utf-16le')return
 }
 jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_VALUE',`The argument 'encoding' is invalid encoding. Received ${encodingInspected(value)}`))
}

export function nodeFilesystemFlags(value:JsValue):string {
 if(value.kind==='string'&&(value.value==='a'||value.value==='w'||value.value==='wx'||value.value==='xw'||value.value==='r+'||value.value==='r'))return value.value
 refusedFlags(value);return ''
}
