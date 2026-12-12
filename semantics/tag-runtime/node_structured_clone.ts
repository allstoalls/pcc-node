'use t2 static'
// Node's WebIDL conversion precedes V8 serialization. A snapshot is not
// published until every value and every observed source getter has completed.
import {type JsValue,jsArg,jsUndefined,jsGet,jsGetKey,jsWellKnownSymbol,jsIsCallable,jsForOfNext,jsForOfAt,
 jsIterationFromMethod,jsObjectPrototype,objectPrototype,jsObjectValue,jsSameValue,jsThrow,jsFault,jsTypeErrorClass,jsSourceCallable} from './core.ts'
import {jsNodeError} from './node_errors.ts'
import {jsDataCloneError} from './dom_exception.ts'
import {jsMessageWrite,jsMessageRead} from './message_clone.ts'
import {nodeStructuredCloneText} from './node_structured_clone_metadata.ts'

function conversion(message:string):JsValue{
 return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',"Failed to execute 'structuredClone': "+message))
}
function checkTransfers(options:JsValue):void {
 if(options.kind==='undefined'||options.kind==='null')return
 if(options.kind!=='object'){conversion('Options cannot be converted to a dictionary');return}
 const list=jsGet(options,'transfer')
 if(list.kind==='undefined')return
 if(list.kind!=='object'){conversion('transfer in Options cannot be converted to sequence.');return}
 const method=jsGetKey(list,jsWellKnownSymbol('iterator'))
 if(!jsIsCallable(method)){conversion('transfer in Options cannot be converted to sequence.');return}
 const it=jsIterationFromMethod(list,method),items:JsValue[]=[]
 let i=jsForOfNext(it,0)
 while(i>=0){
  const item=jsForOfAt(it,i)
  if(item.kind!=='object'){conversion('transfer in Options['+items.length+'] is not an object.');return}
  items.push(item)
  i=jsForOfNext(it,i+1)
 }
 if(items.length===0)return
 const first=items[0]
 if(first.kind==='object'&&first.value.internal.kind==='ordinary'){
  const proto=jsObjectPrototype(first.value)
  if(proto.kind==='null'||jsSameValue(proto,jsObjectValue(objectPrototype))){jsThrow(jsDataCloneError('Found invalid value in transferList.'));return}
 }
 jsFault('t2p: structuredClone transfer requires the source transferable ownership protocol')
}
let binding=jsUndefined()
export function jsNodeStructuredClone():JsValue{
 if(binding.kind==='undefined')binding=jsSourceCallable('structuredClone',2,nodeStructuredCloneText,true,true,(callee:JsValue,target:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
  if(args.length===0)return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_MISSING_ARGS','The "The value argument must be specified" argument must be specified'))
  checkTransfers(jsArg(args,1))
  const result=jsMessageWrite(jsArg(args,0))
  if(!result.ok)return jsThrow(jsDataCloneError(result.error))
  return jsMessageRead(result.snapshot)
 })
 return binding
}
