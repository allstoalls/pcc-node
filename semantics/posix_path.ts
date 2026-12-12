'use t2 static'
import {utf16Units,utf16String} from './text_units.ts'
// Shared POSIX text operations. No host path parser or source-language execution.
// basename preserves Node22 suffix matching; see LICENSE.node-path.
export function posixNormalize(value:string):string {
 const units=utf16Units(value),absolute=units.length>0&&units[0]===47,parts:string[]=[]
 let start=0
 for(let i=0;i<=units.length;i++)if(i===units.length||units[i]===47){
  const part=utf16String(units,start,i);start=i+1
  if(part===''||part==='.')continue
  if(part==='..'){
   if(parts.length>0&&parts[parts.length-1]!=='..')parts.pop()
   else if(!absolute)parts.push(part)
  }else parts.push(part)
 }
 let result=absolute?'/':''
 for(let i=0;i<parts.length;i++){if(i>0)result+='/';result+=parts[i]}
 if(result==='')result='.'
 if(units.length>0&&units[units.length-1]===47&&result!=='/')result+='/'
 return result
}
export function posixJoin(parts:string[]):string {
 let joined=''
 for(let i=0;i<parts.length;i++){
  if(parts[i]==='')continue
  if(joined!=='')joined+='/'
  joined+=parts[i]
 }
 return posixNormalize(joined)
}
export function posixResolvedPath(path:string):string {
 const result=posixNormalize(path),units=utf16Units(result)
 return units.length>1&&units[units.length-1]===47?utf16String(units,0,units.length-1):result
}
export function posixIsAbsolute(path:string):boolean {
 const units=utf16Units(path)
 return units.length>0&&units[0]===47
}
export function posixExtname(path:string):string {
 const units=utf16Units(path)
 let end=units.length
 while(end>0&&units[end-1]===47)end--
 let start=end,dot=-1
 while(start>0&&units[start-1]!==47){start--;if(dot<0&&units[start]===46)dot=start}
 if(dot<=start||(end-start===2&&units[start]===46&&units[start+1]===46))return ''
 return utf16String(units,dot,end)
}
export function posixDirname(path:string):string {
 const units=utf16Units(path)
 if(units.length===0)return '.'
 let end=units.length-1
 while(end>0&&units[end]===47)end--
 while(end>=1&&units[end]!==47)end--
 if(end<1)return units[0]===47?'/':'.'
 if(end===1&&units[0]===47)return '//'
 return utf16String(units,0,end)
}
export function posixBasename(path:string,suffix:string):string {
 const units=utf16Units(path),ending=utf16Units(suffix)
 let start=0,end=-1,slashes=true
 if(ending.length>0&&ending.length<=units.length){
  if(path===suffix)return ''
  let matched=ending.length-1,whole=-1
  for(let i=units.length-1;i>=0;i--){
   if(units[i]===47){if(!slashes){start=i+1;break}}
   else {
    if(whole<0){slashes=false;whole=i+1}
    if(matched>=0){
     if(units[i]===ending[matched]){matched--;if(matched<0)end=i}
     else {matched=-1;end=whole}
    }
   }
  }
  if(start===end)end=whole
  else if(end<0)end=units.length
  return utf16String(units,start,end<0?0:end)
 }
 for(let i=units.length-1;i>=0;i--){
  if(units[i]===47){if(!slashes){start=i+1;break}}
  else if(end<0){slashes=false;end=i+1}
 }
 return end<0?'':utf16String(units,start,end)
}
