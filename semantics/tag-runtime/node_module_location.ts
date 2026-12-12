'use t2 static'
// Resolve the compiler's source-root-relative filename under a launcher-owned
// deployment root. Each module keeps one public meta object for its lifetime.
import {type JsValue,type JsObject,jsFault,jsGet,jsNull,jsNumber,jsObjectValue,newObject,defineData} from './core.ts'
import {type JsModule,jsModuleMeta,jsModuleFileMeta} from './module.ts'
import {hostLaunchEnvironment,hostProcessPlatform} from './host_process.ts'
import {posixIsAbsolute,posixJoin,posixDirname} from './posix_path.ts'
import {nodePosixFileHref} from './node_file_url.ts'

export function nodeDeployedFile(relative:string):string {
 const root=hostLaunchEnvironment('TAGC_NODE_DEPLOY_ROOT')
 if(!root.present)return ''
 const platform=hostProcessPlatform()
 if((platform!=='macos'&&platform!=='linux')||!posixIsAbsolute(root.value)){
  jsFault('t2p: Node module location needs an absolute POSIX deployment root')
  return ''
 }
 return posixJoin([root.value,relative])
}

export function jsNodeDeployedMeta(module:JsModule,relative:string):JsValue {
 if(module.meta.kind!=='undefined')return module.meta
 const file=nodeDeployedFile(relative)
 if(file==='')return jsModuleMeta(module)
 return jsModuleFileMeta(module,nodePosixFileHref(file),file,posixDirname(file))
}

// Project configuration supplies only records actually retained by the linker.
// Defer indexing until a lookup, so linking a library requires no deployment
// environment and never runs a source body or reads its public import.meta.
interface ImportLocation {relative:string;module:JsModule}
const importLocations:ImportLocation[]=[]
const importIndex:JsObject=newObject(jsNull(),{kind:'ordinary'})
let indexedLocations=0
export function jsNodeRegisterImportRecord(module:JsModule,relative:string):void {
 importLocations.push({relative,module})
}
export function nodeLinkedImportRecord(href:string):JsModule[] {
 const index=jsObjectValue(importIndex)
 while(indexedLocations<importLocations.length){
  const row=importLocations[indexedLocations]
  const file=nodeDeployedFile(row.relative)
  if(file===''){jsFault('t2p: computed import needs the Node deployment root');return []}
  const key=nodePosixFileHref(file)
  const previous=jsGet(index,key)
  if(previous.kind==='number'&&importLocations[previous.value].module!==row.module){
   jsFault('t2p: multiple linked module records have the same deployed URL');return []
  }
  defineData(importIndex,key,jsNumber(indexedLocations),false,false,true)
  indexedLocations++
 }
 const position=jsGet(index,href)
 if(position.kind==='number')return [importLocations[position.value].module]
 return []
}
