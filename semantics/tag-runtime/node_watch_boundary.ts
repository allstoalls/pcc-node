'use t2 static'
// chokidar 5.0.0's handler.js imports `watch, unwatchFile, watchFile` from
// node:fs and `open` from node:fs/promises at load. Under Electron 44.7.0 run as
// Node 24.21.0 these bind with Electron's names, lengths and texts. watch is
// Node 24.21's fs.watch over a native path watch (node_fs_watch.ts); calling
// watchFile, unwatchFile or open keeps a named boundary until the polling stat
// watcher and FileHandle are translated.
import {type JsValue,jsUndefined,jsFault,jsSourceCallable} from './core.ts'
import {nodeFsWatchText,nodeFsWatchFileText,nodeFsUnwatchFileText,electronNodeOpenText} from './node_watch_metadata.ts'
import {jsNodeFsWatchCall} from './node_fs_watch.ts'

let watchValue:JsValue=jsUndefined(),watchFileValue:JsValue=jsUndefined(),unwatchFileValue:JsValue=jsUndefined(),openValue:JsValue=jsUndefined()
function boundary(name:string,length:number,text:string,message:string):JsValue {
 return jsSourceCallable(name,length,text,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsFault(message))
}
export function jsElectronNodeWatchBinding(name:string):JsValue {
 if(name==='watch'){if(watchValue.kind==='undefined')watchValue=jsSourceCallable('watch',3,nodeFsWatchText,true,true,(callee:JsValue,newTarget:JsValue,self:JsValue,args:JsValue[]):JsValue=>jsNodeFsWatchCall(args));return watchValue}
 if(name==='watchFile'){if(watchFileValue.kind==='undefined')watchFileValue=boundary('watchFile',3,nodeFsWatchFileText,'t2p: node:fs watchFile needs its polling stat watcher');return watchFileValue}
 if(name==='unwatchFile'){if(unwatchFileValue.kind==='undefined')unwatchFileValue=boundary('unwatchFile',2,nodeFsUnwatchFileText,'t2p: node:fs unwatchFile needs its polling stat watcher');return unwatchFileValue}
 if(name==='open'){if(openValue.kind==='undefined')openValue=boundary('',0,electronNodeOpenText,'t2p: fs/promises open needs the original FileHandle protocol');return openValue}
 return jsFault('t2p: node:fs.'+name+' is not translated yet')
}
