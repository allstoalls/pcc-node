'use t2 static'
import {type JsValue, jsArg, jsGet, jsIsArray, jsIsCallable, jsSourceCallable, jsString,
  jsThrow, jsTypeErrorClass} from './core.ts'
import {jsNodeError, jsNodeReceived} from './node_errors.ts'

declare function hostUuidV4Intrinsic(direct:boolean):string

export function jsElectronNodeRandomUUID():JsValue {
  return jsSourceCallable('randomUUID',1,"function randomUUID(options) {\n  if (options !== undefined)\n    validateObject(options, 'options');\n  const {\n    disableEntropyCache = false,\n  } = options || kEmptyObject;\n\n  validateBoolean(disableEntropyCache, 'options.disableEntropyCache');\n\n  return disableEntropyCache ? getUnbufferedUUID() : getBufferedUUID();\n}",true,true,
    (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
      const options=jsArg(args,0)
      let direct=false
      if(options.kind!=='undefined') {
        if(options.kind!=='object'||jsIsArray(options)||jsIsCallable(options))
          return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',
            'The "options" argument must be of type object. Received '+jsNodeReceived(options)))
        const flag=jsGet(options,'disableEntropyCache')
        if(flag.kind==='boolean')direct=flag.value
        else if(flag.kind!=='undefined')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE',
          'The "options.disableEntropyCache" property must be of type boolean. Received '+jsNodeReceived(flag)))
      }
      return jsString(hostUuidV4Intrinsic(direct))
    })
}
