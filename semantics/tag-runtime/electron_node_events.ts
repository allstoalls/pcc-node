'use t2 static'
// node:events for Electron 44.7.0 run as Node 24.21.0 (the Harness backend). The
// module is EventEmitter itself, and all 32 captured EventEmitter metadata rows
// equal that runtime's, so both imports bind the Node24 component.
import {type JsValue,jsFault,jsGet} from './core.ts'
import {type JsNode24Emitter,jsNode24Emitter} from './node24_events.ts'
const owners:JsNode24Emitter[]=[]
/** The one EventEmitter component of this realm, for runtime-created emitters. */
export function jsElectronNodeEmitter():JsNode24Emitter {
 if(owners.length===0)owners.push(jsNode24Emitter())
 return owners[0]
}
export function jsElectronNodeEventsBinding(name:string):JsValue {
 if(owners.length===0)owners.push(jsNode24Emitter())
 if(name==='EventEmitter'||name==='default')return owners[0].value
 // events.once is EventEmitter.once, Node 24's async function once.
 if(name==='once')return jsGet(owners[0].value,'once')
 return jsFault('t2p: node:events.'+name+' is not translated yet')
}

/** require('node:events') is the EventEmitter module itself. */
export function jsElectronNodeEventsModule():JsValue {
 return jsElectronNodeEventsBinding('EventEmitter')
}
