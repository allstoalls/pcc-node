'use t2 static'
// The Host reads the href of Node's POSIX file URL. Keep the URL's serialized
// state private so detaching the accessor preserves its original brand check.
import {JsValue, JsObject, jsUndefined, jsString, jsArg, jsGet, jsTruthy, jsFault,
  jsThrow, jsThrowTypeError, jsTypeErrorClass, jsSourceCallable, jsPartialHostObject,
  jsConstruct,jsToString,jsFunctionPropertyBoundary,jsObjectValue, objectPrototype, newObject, jsDefineAccessor, defineData,
  defineDataKey, jsAdmitSymbolKeys, jsWellKnownSymbol} from './core.ts'
import {jsNodeError, jsNodeReceived} from './node_errors.ts'
import {nodePosixResolve} from './node_path.ts'
import {hostProcessPlatform} from './host_process.ts'
import {utf8Encode,utf8Decode,utf8Decoder} from './utf8.ts'
import {fileURLViews,nodeURLConstructorText} from './node_file_url_views.ts'
import {type HttpLocation,nodeWebLocation,nodeApplicationLocation} from './node_http_location.ts'
import {resolveNodeFileHref} from './node_file_location.ts'

declare function utf16UnitsIntrinsic(text: string): number[]
declare function utf16StringIntrinsic(units: number[], low: number, high: number): string
declare function weakMapNewIntrinsic<K extends object,V>(): WeakMap<K,V>
declare function weakMapGetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,fallback:V):V
declare function weakMapSetIntrinsic<K extends object,V>(map:WeakMap<K,V>,key:K,value:V):void

const urls: WeakMap<JsObject,string> = weakMapNewIntrinsic()
const httpLocations:WeakMap<JsObject,HttpLocation[]>=weakMapNewIntrinsic()
let prototype: JsValue = jsUndefined()
let constructor: JsValue = jsUndefined()
let binding: JsValue = jsUndefined()
let toPathBinding: JsValue = jsUndefined()

export function nodePosixFileHref(path: string): string {
  let resolved = nodePosixResolve([path])
  const input = utf16UnitsIntrinsic(path)
  if (resolved !== '/' && input.length > 0 && input[input.length - 1] === 47) resolved += '/'
  const bytes = utf8Encode(resolved)
  const hex = utf16UnitsIntrinsic('0123456789ABCDEF')
  const out: number[] = []
  for (let i = 0; i < bytes.length; i++) {
    const b = bytes[i]
    if (b <= 32 || b >= 126 || b === 34 || b === 35 || b === 37 || b === 60 || b === 62 ||
        b === 63 || (b >= 91 && b <= 94) || b === 96 || (b >= 123 && b <= 125)) {
      out.push(37)
      out.push(hex[(b - b % 16) / 16])
      out.push(hex[b % 16])
    } else out.push(b)
  }
  return 'file://' + utf16StringIntrinsic(out, 0, out.length)
}

function readHref(callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue {
  if (self.kind === 'object') {
    const href = weakMapGetIntrinsic(urls, self.value, '')
    if (href !== '') return jsString(href)
  }
  return jsThrowTypeError('Receiver must be an instance of class URL')
}

export function jsNodeURLCreate(): JsValue {
  const prototype = jsPartialHostObject(jsObjectValue(objectPrototype), 'URL.prototype',
    ['searchParams'])
  const constructor=jsSourceCallable('URL',1,nodeURLConstructorText,true,true,constructURL)
  jsFunctionPropertyBoundary(constructor,'URL',['parse','canParse','createObjectURL','revokeObjectURL'])
  jsAdmitSymbolKeys(constructor,[jsWellKnownSymbol('hasInstance'),jsWellKnownSymbol('toStringTag'),jsWellKnownSymbol('toPrimitive')])
  if(constructor.kind==='object')defineData(constructor.value,'prototype',prototype,false,false,false)
  if(prototype.kind==='object')defineData(prototype.value,'constructor',constructor,false,true,true)
  const body = '() {\n    // Updates to URLSearchParams are lazily propagated to URL, so we need to check we\'re in sync.\n    this.#ensureSearchParamsUpdated();\n    return this.#context.href;\n  }'
  const get = jsSourceCallable('get href', 0, 'get href' + body, false, true, readHref)
  const set = jsSourceCallable('set href', 1, 'set href(value) {\n    value = `${value}`;\n    const href = bindingUrl.update(this.#context.href, updateActions.kHref, value);\n    if (!href) { throw new ERR_INVALID_URL(value); }\n    this.#updateContext(href, true);\n  }', false, true,
    (callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue => jsFault('t2p: setting a file URL href requires mutable WHATWG URL state'))
  for (let i=0;i<fileURLViews.length;i++) installFileView(prototype,fileURLViews[i].key,fileURLViews[i].get,fileURLViews[i].set)
  jsDefineAccessor(prototype, 'href', get, set, true)
  if (prototype.kind === 'object') {
    defineData(prototype.value, 'toString', jsSourceCallable('toString', 0, 'toString' + body, false, true, readHref), true, true, true)
    defineData(prototype.value, 'toJSON', jsSourceCallable('toJSON', 0, 'toJSON' + body, false, true, readHref), true, true, true)
    const tag = jsWellKnownSymbol('toStringTag')
    jsAdmitSymbolKeys(prototype, [tag, jsWellKnownSymbol('toPrimitive')])
    defineDataKey(prototype.value, tag, jsString('URL'), false, false, true)
  }
  return constructor
}

function fileUrlPrototype():JsValue {
  jsNodeURLGlobal()
  return prototype
}

function pathToFileURL(callee: JsValue, newTarget: JsValue, self: JsValue, args: JsValue[]): JsValue {
  const path = jsArg(args, 0)
  if (path.kind !== 'string')
    return jsThrow(jsNodeError(jsTypeErrorClass(), 'ERR_INVALID_ARG_TYPE', 'The "path" argument must be of type string. Received ' + jsNodeReceived(path)))
  const options = jsArg(args, 1)
  const windows = options.kind === 'undefined' || options.kind === 'null' ? jsUndefined() : jsGet(options, 'windows')
  if (windows.kind === 'null' || windows.kind === 'undefined') {
    const host = hostProcessPlatform()
    if (host !== 'macos' && host !== 'linux') return jsFault('t2p: pathToFileURL needs the executing platform path convention')
  } else if (jsTruthy(windows)) return jsFault('t2p: pathToFileURL windows paths require their original UNC and drive semantics')
  const href = nodePosixFileHref(path.value)
  const object = newObject(fileUrlPrototype(), {kind: 'ordinary'})
  weakMapSetIntrinsic(urls, object, href)
  return jsObjectValue(object)
}

export function jsNodeFileURLBinding(sourceText: string): JsValue {
  if (binding.kind === 'undefined') binding = jsSourceCallable('pathToFileURL', 2, sourceText, true, true, pathToFileURL)
  return binding
}

function installFileView(proto:JsValue, key:string, getter:string, setter:string):void {
  const get=jsSourceCallable('get '+key,0,getter,false,true,
    (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>{
      if(self.kind==='object'){
        const href=weakMapGetIntrinsic(urls,self.value,'')
        if(href!==''){
          const locations:HttpLocation[]=weakMapGetIntrinsic(httpLocations,self.value,[])
          if(locations.length!==0){
            const loc=locations[0]
            if(key==='origin')return jsString(loc.origin)
            if(key==='protocol')return jsString(loc.protocol)
            if(key==='hostname')return jsString(loc.hostname)
            if(key==='host')return jsString(loc.host)
            if(key==='port')return jsString(loc.port)
            if(key==='username')return jsString(loc.username)
            if(key==='password')return jsString(loc.password)
            if(key==='search')return jsString(loc.search)
            if(key==='hash')return jsString(loc.hash)
            return jsString(loc.pathname)
          }
          if(key==='origin')return jsString('null')
          if(key==='protocol')return jsString('file:')
          if(key==='hostname'||key==='host'||key==='port'||key==='username'||key==='password')return jsString('')
          const units=utf16UnitsIntrinsic(href)
          let stop=7
          while(stop<units.length&&units[stop]!==63&&units[stop]!==35)stop++
          if(key==='pathname')return jsString(utf16StringIntrinsic(units,7,stop))
          let hash=stop
          while(hash<units.length&&units[hash]!==35)hash++
          if(key==='hash')return jsString(hash+1<units.length?utf16StringIntrinsic(units,hash,units.length):'')
          return jsString(stop+1<hash?utf16StringIntrinsic(units,stop,hash):'')
        }
      }
      return jsThrowTypeError('Cannot read private member #context from an object whose class did not declare it')
    })
  const set=setter===''?jsUndefined():jsSourceCallable('set '+key,1,setter,false,true,
    (callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsFault('t2p: URL setter requires mutable WHATWG URL state'))
  jsDefineAccessor(proto,key,get,set,true)
}
function nibble(byte:number):number {
  if(byte>=48 && byte<=57)return byte-48
  if(byte>=65 && byte<=70)return byte-55
  if(byte>=97 && byte<=102)return byte-87
  return -1
}
function posixFilePath(url:JsValue):JsValue {
  const host=jsGet(url,'hostname')
  if(host.kind!=='string'||host.value!==''){
    const platform=hostProcessPlatform()
    return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_FILE_URL_HOST',
      'File URL host must be "localhost" or empty on '+(platform==='macos'?'darwin':platform)))
  }
  const path=jsGet(url,'pathname')
  if(path.kind!=='string')return jsFault('t2p: fileURLToPath requires the original non-string pathname protocol')
  const bytes=utf8Encode(path.value)
  for(let i=0;i+2<bytes.length;i++){
    if(bytes[i]===37 && bytes[i+1]===50 && (bytes[i+2]===70||bytes[i+2]===102)){
      const error=jsNodeError(jsTypeErrorClass(),'ERR_INVALID_FILE_URL_PATH','File URL path must not include encoded / characters')
      if(error.kind==='object')defineData(error.value,'input',url,true,true,true)
      return jsThrow(error)
    }
  }
  const data:number[]=[]
  for(let i=0;i<bytes.length;i++){
    if(bytes[i]!==37){data.push(bytes[i]);continue}
    if(i+2>=bytes.length)return jsFault('t2p: malformed file URL needs the original URIError')
    const a=nibble(bytes[i+1]),b=nibble(bytes[i+2])
    if(a<0||b<0)return jsFault('t2p: malformed file URL needs the original URIError')
    data.push(a*16+b);i+=2
  }
  const decoded=utf8Decode(utf8Decoder(),data,true)
  const check=utf8Encode(decoded)
  if(check.length!==data.length)return jsFault('t2p: malformed UTF-8 file URL needs the original URIError')
  for(let i=0;i<data.length;i++)if(check[i]!==data[i])return jsFault('t2p: malformed UTF-8 file URL needs the original URIError')
  return jsString(decoded)
}
function fileURLToPath(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue {
  return nodeFilePathFromArgs(args)
}
export function nodeFilePathFromArgs(args:JsValue[]):JsValue {
  const options=jsArg(args,1)
  const windows=options.kind==='undefined'||options.kind==='null'?jsUndefined():jsGet(options,'windows')
  let input=jsArg(args,0)
  if(input.kind==='string')input=jsConstruct(jsNodeURLGlobal(),[input])
  else if(input.kind==='undefined'||input.kind==='null'||!jsTruthy(jsGet(input,'href'))||!jsTruthy(jsGet(input,'protocol'))||
      jsGet(input,'auth').kind!=='undefined'||jsGet(input,'path').kind!=='undefined')
    return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_ARG_TYPE','The "path" argument must be of type string or an instance of URL. Received '+jsNodeReceived(input)))
  const scheme=jsGet(input,'protocol')
  if(scheme.kind==='string' && scheme.value==='electron:')return jsString('electron')
  const file=jsGet(input,'protocol')
  if(file.kind!=='string'||file.value!=='file:')return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_INVALID_URL_SCHEME','The URL must be of scheme file'))
  if(windows.kind==='null'||windows.kind==='undefined'){
    const host=hostProcessPlatform()
    if(host!=='macos'&&host!=='linux')return jsFault('t2p: fileURLToPath requires the executing path convention')
  }else if(jsTruthy(windows))return jsFault('t2p: Windows fileURLToPath needs its drive and UNC path semantics')
  return posixFilePath(input)
}
export function jsNodeFileURLToPathBinding(sourceText:string):JsValue {
  if(toPathBinding.kind==='undefined')toPathBinding=jsSourceCallable('fileURLToPath',1,sourceText,true,true,fileURLToPath)
  return toPathBinding
}

function constructURL(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue {
  if(newTarget.kind==='undefined')return jsThrowTypeError("Class constructor URL cannot be invoked without 'new'")
  if(args.length===0)return jsThrow(jsNodeError(jsTypeErrorClass(),'ERR_MISSING_ARGS','The "url" argument must be specified'))
  const input=jsToString(args[0])
  const baseValue=jsArg(args,1)
  const hasBase=baseValue.kind!=='undefined'
  const base=hasBase?jsToString(baseValue):''
  if(args.length>2)return jsFault('t2p: URL third argument requires its native parse mode')
  let loc=nodeWebLocation(input,true)
  if(!loc.selected)loc=nodeApplicationLocation(input)
  let href=''
  if(hasBase){
    const endpoint=nodeWebLocation(base,true)
    if(endpoint.selected && endpoint.href!==''){
      if(!loc.selected){
        const path=utf16UnitsIntrinsic(input)
        if(path.length===0||path[0]!==47||(path.length>1&&(path[1]===47||path[1]===92)))
          return jsFault('t2p: relative endpoint URL requires its original path resolution protocol')
        const authority=utf16UnitsIntrinsic(endpoint.href)
        let end=utf16UnitsIntrinsic(endpoint.protocol).length+2
        while(end<authority.length&&authority[end]!==47)end++
        loc=nodeWebLocation(utf16StringIntrinsic(authority,0,end)+input,true)
      }
      href=loc.href
    }else if(!endpoint.selected){
      if(loc.selected){
        if(resolveNodeFileHref(base,'',false)!=='')href=loc.href
      }else href=resolveNodeFileHref(input,base,true)
    }
  }else href=loc.selected?loc.href:resolveNodeFileHref(input,'',false)
  if(href===''){
    const error=jsNodeError(jsTypeErrorClass(),'ERR_INVALID_URL','Invalid URL')
    if(error.kind==='object'){
      defineData(error.value,'input',jsString(input),true,true,true)
      if(hasBase)defineData(error.value,'base',jsString(base),true,true,true)
    }
    return jsThrow(error)
  }
  if(self.kind!=='object')return jsFault('t2p: missing URL instance storage')
  weakMapSetIntrinsic(urls,self.value,href)
  if(loc.selected){const values:HttpLocation[]=[loc];weakMapSetIntrinsic(httpLocations,self.value,values)}
  return self
}
export function jsNodeURLGlobal():JsValue {
  if(constructor.kind==='undefined'){
    constructor=jsNodeURLCreate()
    prototype=jsGet(constructor,'prototype')
  }
  return constructor
}

const nodeURLModuleKeys:string[]=['Url','parse','resolve','resolveObject','format','URL','URLPattern','URLSearchParams','domainToASCII','domainToUnicode','pathToFileURL','fileURLToPath','fileURLToPathBuffer','urlToHttpOptions']
const nodePathToFileURLText="function pathToFileURL(path, options) {\n  validateString(path, 'path');\n\n  return _pathToFileURL(path, options);\n}"
const nodeFileURLToPathText="function fileURLToPath(path, options = kEmptyObject) {\n  const windows = options?.windows;\n  if (typeof path === 'string')\n    path = new URL(path);\n  else if (!isURL(path))\n    throw new ERR_INVALID_ARG_TYPE('path', ['string', 'URL'], path);\n  if (path.protocol === 'electron:')\n    return 'electron';\n  if (path.protocol !== 'file:')\n    throw new ERR_INVALID_URL_SCHEME('file');\n  return (windows ?? isWindows) ? getPathFromURLWin32(path) : getPathFromURLPosix(path);\n}"
let urlModuleValue:JsValue=jsUndefined()
/** The CommonJS/default `node:url` object: the captured key set, with URL and
 * the two file converters sharing the named bindings' identities. */
export function jsNodeURLModule():JsValue {
 if(urlModuleValue.kind==='undefined'){
  const object=newObject(jsObjectValue(objectPrototype),{kind:'ordinary'})
  const empty=jsUndefined()
  for(let i=0;i<nodeURLModuleKeys.length;i++){
   const key=nodeURLModuleKeys[i]
   if(key==='URL')defineData(object,key,jsNodeURLGlobal(),true,true,true)
   else if(key==='pathToFileURL')defineData(object,key,jsNodeFileURLBinding(nodePathToFileURLText),true,true,true)
   else if(key==='fileURLToPath')defineData(object,key,jsNodeFileURLToPathBinding(nodeFileURLToPathText),true,true,true)
   else object.props.push({key:jsString(key),value:empty,getter:empty,setter:empty,accessor:false,enumerable:true,writable:true,configurable:true,unimplemented:'node:url.'+key})
  }
  urlModuleValue=jsObjectValue(object)
 }
 return urlModuleValue
}
