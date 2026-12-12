'use t2 static'
// Native CommonJS export declarations become ordinary synthetic ESM cells.
// Source bodies still execute only through the existing CommonJS loader.
import { type JsValue, jsGet, jsHasOwnProperty, jsFault } from './core.ts'
import { type JsAsyncCell } from './async.ts'
import { type JsCommonJsModule, jsCommonJsLoadForImport } from './commonjs.ts'
import { type JsModule, jsModuleNew, jsModuleConfigure, jsModuleCell, jsModuleInitialize, jsModuleWrite } from './module.ts'
import { type JsModuleExport, type JsModuleImport, jsModuleCellExport, jsModuleExportsConfigure } from './module_exports.ts'

interface CommonJsNamespace {
 source:JsCommonJsModule
 module:JsModule
 originalNames:string[]
 reexports:()=>JsCommonJsModule[]
 names:string[]
 cells:JsAsyncCell[]
 defaultCell:JsAsyncCell
 // Electron 44.7.0 run as Node 24.21.0 also exports 'module.exports'.
 electronNode:boolean
 moduleExportsCell:JsAsyncCell
 entries:JsModuleExport[]
 preparing:boolean
 prepared:boolean
}
const namespaces:CommonJsNamespace[]=[]

function sourceNamespace(source:JsCommonJsModule):CommonJsNamespace{
 for(let i=0;i<namespaces.length;i++)if(namespaces[i].source===source)return namespaces[i]
 jsFault('t2p: CommonJS reexport metadata is not instantiated')
 return namespaces[0]
}
function addName(names:string[],name:string):void{
 for(let i=0;i<names.length;i++)if(names[i]===name)return
 names.push(name)
}
function cellExport(module:JsModule,name:string,cell:JsAsyncCell):JsModuleExport{
 return jsModuleCellExport(name,module,name,():JsAsyncCell=>cell)
}
function syntheticCell(name:string):JsAsyncCell{
 const cell=jsModuleCell(name,true)
 jsModuleInitialize(cell,{kind:'undefined'})
 return cell
}
function prepare(value:CommonJsNamespace):void{
 if(value.prepared)return
 if(value.preparing){jsFault('t2p: cyclic CommonJS reexport preparation is not admitted');return}
 value.preparing=true
 for(let i=0;i<value.originalNames.length;i++)addName(value.names,value.originalNames[i])
 const children=value.reexports()
 for(let i=0;i<children.length;i++){
  const child=sourceNamespace(children[i])
  prepare(child)
  for(let j=0;j<child.names.length;j++)addName(value.names,child.names[j])
 }
 value.entries.push(cellExport(value.module,'default',value.defaultCell))
 // Node 24's wrapper names add 'module.exports' when the lexer did not find it;
 // either way its value is the exports object, like default.
 if(value.electronNode)value.entries.push(cellExport(value.module,'module.exports',value.moduleExportsCell))
 for(let i=0;i<value.names.length;i++){
  const name=value.names[i]
  const cell=syntheticCell(name)
  value.cells.push(cell)
  if(name!=='default'&&!(value.electronNode&&name==='module.exports'))value.entries.push(cellExport(value.module,name,cell))
 }
 value.preparing=false
 value.prepared=true
}
function evaluate(value:CommonJsNamespace):void{
 prepare(value)
 const exports=jsCommonJsLoadForImport(value.source)
 for(let i=0;i<value.names.length;i++){
  const name=value.names[i]
  // HasOwnProperty is outside the getter catch in the native translator. Node 24
  // skips default and module.exports before it; Node 22 checks it first.
  if(value.electronNode){if(name==='default'||name==='module.exports'||!jsHasOwnProperty(exports,name))continue}
  else if(!jsHasOwnProperty(exports,name) || name==='default')continue
  let snapshot:JsValue={kind:'undefined'}
  try{snapshot=jsGet(exports,name)}catch(error){}
  jsModuleWrite(value.cells[i],snapshot)
 }
 jsModuleWrite(value.defaultCell,exports)
 if(value.electronNode)jsModuleWrite(value.moduleExportsCell,exports)
}
/** Whether a module record is the synthetic record of a CommonJS module
 * (Node's createCJSModuleWrap), rather than a source text module record. */
export function jsCommonJsSyntheticRecord(module:JsModule):boolean{
 for(let i=0;i<namespaces.length;i++)if(namespaces[i].module===module)return true
 return false
}
export function jsCommonJsEsm(source:JsCommonJsModule,names:string[],reexports:()=>JsCommonJsModule[]):JsModule{
 return namespaceFor(source,names,reexports,false)
}
export function jsElectronNodeCommonJsEsm(source:JsCommonJsModule,names:string[],reexports:()=>JsCommonJsModule[]):JsModule{
 return namespaceFor(source,names,reexports,true)
}
function namespaceFor(source:JsCommonJsModule,names:string[],reexports:()=>JsCommonJsModule[],electronNode:boolean):JsModule{
 for(let i=0;i<namespaces.length;i++)if(namespaces[i].source===source){
  if(namespaces[i].electronNode!==electronNode)jsFault('t2p: one CommonJS module was linked under two Node profiles')
  return namespaces[i].module
 }
 const module=jsModuleNew([])
 const value:CommonJsNamespace={source,module,originalNames:names,reexports,names:[],cells:[],
  defaultCell:syntheticCell('default'),electronNode,moduleExportsCell:syntheticCell('module.exports'),entries:[],preparing:false,prepared:false}
 namespaces.push(value)
 jsModuleConfigure(module,():JsModule[]=>[],():void=>evaluate(value))
 jsModuleExportsConfigure(module,():JsModuleExport[]=>{prepare(value);return value.entries},():JsModuleImport[]=>[])
 return module
}
