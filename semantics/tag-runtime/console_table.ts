'use t2 static'
// Node Console.table's record and primitive paths. Compute the display width
// before styling, so inspector SGR sequences occupy no terminal columns.
import {type JsValue, jsNull, jsString, jsNumber, jsGet, jsCallMethod,
 jsObjectNew, jsLiteralPrototype, jsDefine, jsIsArray, jsIsCallable, jsHasOwnProperty,
 jsTruthy, jsTypeof, jsToString, jsFault, jsThrow, jsTypeErrorClass, ownKeys,
 jsForOfStartAt, jsForOfNext, jsForOfAt, jsForOfClose} from './core.ts'
import {jsNodeError,jsNodeReceived} from './node_errors.ts'
import {inspectPrimitiveAtBreak} from './console.ts'
import {tableWidthRuns, tableStyles} from './console_table_metadata.ts'
declare function utf16UnitsIntrinsic(text:string):number[]

interface Cell {text:string; width:number}
interface Column {header:Cell; width:number; cells:Cell[]}
interface Table {indices:JsValue; columns:Column[]; options:()=>JsValue}
const empty:Cell={text:'',width:0}
function boundary(feature:string):JsValue {return jsFault('t2p: Console.table needs its '+feature+' protocol')}

function widthFlags(scalar:number):number {
 let lo=0,hi=tableWidthRuns.length
 while(lo+1<hi){
  const mid=(lo+hi-(lo+hi)%2)/2
  if(tableWidthRuns[mid]<scalar*16+16)lo=mid
  else hi=mid
 }
 return tableWidthRuns[lo]%16
}
function textWidth(text:string):number {
 const units=utf16UnitsIntrinsic(text)
 let total=0,segment=false,sensitive=false
 for(let i=0;i<units.length;i++){
  let cp=units[i]
  if(cp<127){
   if(cp===27){boundary('VT escape in a raw table header or index');return 0}
   if(cp>=32)total++
   segment=false;sensitive=false
   continue
  }
  if(cp===155){boundary('VT escape in a raw table header or index');return 0}
  if(cp>=55296&&cp<=56319&&i+1<units.length&&units[i+1]>=56320&&units[i+1]<=57343){
   cp=65536+(cp-55296)*1024+units[i+1]-56320;i++
  }
  const flags=widthFlags(cp),joins=flags%8>=4,partSensitive=flags>=8
  if(joins&&segment&&(sensitive||partSensitive)){boundary('width-changing NFC composition');return 0}
  sensitive=joins&&segment?(sensitive||partSensitive):partSensitive
  segment=true;total+=flags%4
 }
 return total
}
function cell(text:string):Cell {return {text,width:textWidth(text)}}
function column(name:string):Column {
 const header=cell(name)
 return {header,width:header.width,cells:[]}
}
function assign(col:Column,row:number,value:Cell):void {
 while(col.cells.length<=row)col.cells.push(empty)
 col.cells[row]=value
}
function inspect(value:JsValue,options:JsValue):Cell {
 if(value.kind==='object'){boundary('nested object inspection');return empty}
 const keys=ownKeys(options)
 let colors=false,limit=10000
 for(let i=0;i<keys.length;i++){
  const key=keys[i],option=jsGet(options,key)
  if(key==='colors')colors=jsTruthy(option)
  else if(key==='maxStringLength'){
   if(option.kind==='null')limit=1/0
   else if(option.kind==='number'&&option.value>=0&&option.value%1===0)limit=option.value
   else{boundary('maxStringLength option');return empty}
  }else{boundary('inspection option '+key);return empty}
 }
 const plain=inspectPrimitiveAtBreak(value,limit,0,1/0),width=textWidth(plain)
 if(colors){
  const kind=value.kind==='null'?'null':jsTypeof(value)
  for(let i=0;i<tableStyles.length;i++){
   const style=tableStyles[i]
   if(style.kind===kind)return {text:style.open+plain+style.close,width}
  }
 }
 return {text:plain,width}
}
function recordCell(table:Table,key:string,row:number,item:JsValue,primitive:boolean):void {
 let id=jsGet(table.indices,key)
 if(id.kind==='undefined'){
  id=jsNumber(table.columns.length);jsDefine(table.indices,key,id);table.columns.push(column(key))
 }
 if(id.kind!=='number'){boundary('column identity');return}
 let value=empty
 if(!primitive&&jsHasOwnProperty(item,key)){
  const part=jsGet(item,key)
  value=inspect(part,table.options())
 }
 assign(table.columns[id.value],row,value)
}
function selectedColumns(table:Table,properties:JsValue,row:number,item:JsValue,primitive:boolean):void {
 const it=jsForOfStartAt(properties,'properties is not iterable')
 try {
  let i=jsForOfNext(it,0)
  while(i>=0){
   const k=jsForOfAt(it,i)
   if(k.kind!=='string'&&k.kind!=='number'){boundary('non-string column selection');return}
   recordCell(table,jsToString(k),row,item,primitive)
   i=jsForOfNext(it,i+1)
  }
 }catch(error){
  try{jsForOfClose(it)}catch(ignored){}
  jsThrow(error as JsValue)
 }
}

function fill(text:string,count:number):string {
 let result='',block=text
 while(count>0){
  if(count%2!==0)result+=block
  count=(count-count%2)/2
  if(count>0)block+=block
 }
 return result
}
function border(columns:Column[],left:string,join:string,right:string):string {
 let line=left
 for(let i=0;i<columns.length;i++){if(i>0)line+=join;line+=fill('─',columns[i].width+2)}
 return line+right
}
function renderRow(columns:Column[],row:number):string {
 let text='│ '
 for(let i=0;i<columns.length;i++){
  if(i>0)text+=' │ '
  const col=columns[i],v=row<0?col.header:row<col.cells.length?col.cells[row]:empty
  text+=v.text+fill(' ',col.width-v.width)
 }
 return text+' │'
}
function rows(columns:Column[],count:number):string {
 for(let i=0;i<columns.length;i++){
  const col=columns[i]
  for(let r=0;r<col.cells.length;r++)if(col.cells[r].width>col.width)col.width=col.cells[r].width
 }
 let text=border(columns,'┌','┬','┐')+'\n'+renderRow(columns,-1)+'\n'+border(columns,'├','┼','┤')+'\n'
 for(let i=0;i<count;i++)text+=renderRow(columns,i)+'\n'
 return text+border(columns,'└','┴','┘')
}

export function jsConsoleTable(self:JsValue,data:JsValue,properties:JsValue,options:()=>JsValue):JsValue {
 if(properties.kind!=='undefined'&&!jsIsArray(properties))return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "properties" argument must be an instance of Array. Received '+jsNodeReceived(properties)))
 if(data.kind!=='object'||jsIsCallable(data))return jsCallMethod(self,'log',[data])
 if(data.value.internal.kind!=='ordinary'&&data.value.internal.kind!=='array')return boundary('collection or exotic top-level value')
 const indices=jsObjectNew()
 jsLiteralPrototype(indices,jsNull())
 const table:Table={indices,columns:[],options}
 const positions=column('(index)'),values=column('Values'),keys=ownKeys(data)
 for(let row=0;row<keys.length;row++){
  const name=keys[row],item=jsGet(data,name)
  assign(positions,row,cell(name))
  const primitive=item.kind!=='object'
  if(properties.kind==='undefined'&&primitive){
   assign(values,row,inspect(item,options()))
  }else if(properties.kind!=='undefined'){
   selectedColumns(table,properties,row,item,primitive)
  }else{
   const members=ownKeys(item)
   for(let i=0;i<members.length;i++)recordCell(table,members[i],row,item,false)
  }
 }
 const order=ownKeys(indices),sorted:Column[]=[positions]
 for(let i=0;i<order.length;i++){
  const id=jsGet(indices,order[i])
  if(id.kind==='number')sorted.push(table.columns[id.value])
 }
 if(values.cells.length>0)sorted.push(values)
 return jsCallMethod(self,'log',[jsString(rows(sorted,keys.length))])
}
