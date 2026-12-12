# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
class Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665366636343635333233343566363537363635366537343566366436353734363136343631373436313566373437335f733461373334353664363937343734363537323464363537343638366636343566333133323334"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5):
        self._fields = [field0, field1, field2, field3, field4, field5]
        self._addressed = 0

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(0)

    @property
    def _slot_identity_689f6a6273(self):
        return self._cell(1)

    @property
    def _slot_name_82a3537ff0(self):
        return self._cell(2)

    @property
    def _slot_length_0f82aca66a(self):
        return self._cell(3)

    @property
    def _slot_text_982d9e3eb9(self):
        return self._cell(4)

    @property
    def _slot_constructible_6c7ee916d3(self):
        return self._cell(5)

class Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8(_RecordFields):
    "Source record: t2p_u40636f6d70696c65722f72656e64657265722d6172746966616374_s7432705f7537343332373035663732373435663665366636343635333233343566363537363635366537343566366436353734363136343631373436313566373437335f73346137333435366436393734373436353732353037323666373036353732373437393566333233343336"
    __slots__ = ()

    def __init__(self, field0, field1, field2, field3, field4, field5, field6):
        self._fields = [field0, field1, field2, field3, field4, field5, field6]
        self._addressed = 0

    @property
    def _slot_owner_4c1029697e(self):
        return self._cell(0)

    @property
    def _slot_key_2c70e12b7a(self):
        return self._cell(1)

    @property
    def _slot_symbol_b76a7ca153(self):
        return self._cell(2)

    @property
    def _slot_enumerable_b485d78759(self):
        return self._cell(3)

    @property
    def _slot_configurable_b5d6a27b2b(self):
        return self._cell(4)

    @property
    def _slot_writable_6ebd0a2e7f(self):
        return self._cell(5)

    @property
    def _slot_accessor_4fc565ab79(self):
        return self._cell(6)

def fn_t2p_rt_node24_event_metadata_ts_jsEmitte_706cdcb603(state):
    "Generated function: fn_t2p_rt_node24_event_metadata_ts_jsEmitte_706cdcb603"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter", 6.0, "EventEmitter", 1.0, "function EventEmitter(opts) {\n  EventEmitter.init.call(this, opts);\n}", True)
                                local_t2p_l10369_77dab7b207_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l10369_77dab7b207_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("onceWrapper", 33.0, "wrapper", 0.0, "function wrapper(...args) {\n    if (fired) return;\n    fired = true;\n    target.removeListener(type, wrapper);\n    return ReflectApply(listener, target, args);\n  }", True)
                                local_t2p_l10370_a216b5a24e_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l10370_a216b5a24e_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.addAbortListener", 7.0, "addAbortListener", 2.0, "function addAbortListener(signal, listener) {\n  if (signal === undefined) {\n    throw new ERR_INVALID_ARG_TYPE('signal', 'AbortSignal', signal);\n  }\n  validateAbortSignal(signal, 'signal');\n  validateFunction(listener, 'listener');\n\n  let removeEventListener;\n  if (signal.aborted) {\n    queueMicrotask ??= require('internal/process/task_queues').queueMicrotask;\n    queueMicrotask(() => listener());\n  } else {\n    kResistStopPropagation ??= require('internal/event_target').kResistStopPropagation;\n    abortListenerOptions ??= ObjectFreeze({ __proto__: null, once: true, [kResistStopPropagation]: true });\n    // TODO(atlowChemi) add { subscription: true } and return directly\n    signal.addEventListener('abort', listener, abortListenerOptions);\n    removeEventListener = () => {\n      signal.removeEventListener('abort', listener);\n    };\n  }\n  return {\n    __proto__: null,\n    [SymbolDispose]() {\n      removeEventListener?.();\n    },\n  };\n}", True)
                                local_t2p_l10371_d0103464df_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l10371_d0103464df_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.once", 8.0, "once", 2.0, "async function once(emitter, name, options = kEmptyObject) {\n  validateObject(options, 'options');\n  const { signal } = options;\n  validateAbortSignal(signal, 'options.signal');\n  if (signal?.aborted)\n    throw new AbortError(undefined, { cause: signal.reason });\n  return new Promise((resolve, reject) => {\n    const errorListener = (err) => {\n      emitter.removeListener(name, resolver);\n      if (signal != null) {\n        eventTargetAgnosticRemoveListener(signal, 'abort', abortListener);\n      }\n      reject(err);\n    };\n    const resolver = (...args) => {\n      if (typeof emitter.removeListener === 'function') {\n        emitter.removeListener('error', errorListener);\n      }\n      if (signal != null) {\n        eventTargetAgnosticRemoveListener(signal, 'abort', abortListener);\n      }\n      resolve(args);\n    };\n\n    kResistStopPropagation ??= require('internal/event_target').kResistStopPropagation;\n    const opts = { __proto__: null, once: true, [kResistStopPropagation]: true };\n    eventTargetAgnosticAddListener(emitter, name, resolver, opts);\n    if (name !== 'error' && typeof emitter.once === 'function') {\n      // EventTarget does not have `error` event semantics like Node\n      // EventEmitters, we listen to `error` events only on EventEmitters.\n      emitter.once('error', errorListener);\n    }\n    function abortListener() {\n      eventTargetAgnosticRemoveListener(emitter, name, resolver);\n      eventTargetAgnosticRemoveListener(emitter, 'error', errorListener);\n      reject(new AbortError(undefined, { cause: signal?.reason }));\n    }\n    if (signal != null) {\n      eventTargetAgnosticAddListener(\n        signal, 'abort', abortListener, { __proto__: null, once: true, [kResistStopPropagation]: true });\n    }\n  });\n}", False)
                                local_t2p_l10372_4dcbcfd5da_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l10372_4dcbcfd5da_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.on", 9.0, "on", 2.0, "function on(emitter, event, options = kEmptyObject) {\n  // Parameters validation\n  validateObject(options, 'options');\n  const signal = options.signal;\n  validateAbortSignal(signal, 'options.signal');\n  if (signal?.aborted)\n    throw new AbortError(undefined, { cause: signal.reason });\n  // Support both highWaterMark and highWatermark for backward compatibility\n  const highWatermark = options.highWaterMark ?? options.highWatermark ?? NumberMAX_SAFE_INTEGER;\n  validateInteger(highWatermark, 'options.highWaterMark', 1);\n  // Support both lowWaterMark and lowWatermark for backward compatibility\n  const lowWatermark = options.lowWaterMark ?? options.lowWatermark ?? 1;\n  validateInteger(lowWatermark, 'options.lowWaterMark', 1);\n\n  // Preparing controlling queues and variables\n  FixedQueue ??= require('internal/fixed_queue');\n  const unconsumedEvents = new FixedQueue();\n  const unconsumedPromises = new FixedQueue();\n  let paused = false;\n  let error = null;\n  let finished = false;\n  let size = 0;\n\n  const iterator = ObjectSetPrototypeOf({\n    next() {\n      // First, we consume all unread events\n      if (size) {\n        const value = unconsumedEvents.shift();\n        size--;\n        if (paused && size < lowWatermark) {\n          emitter.resume(); // Can not be finished yet\n          paused = false;\n        }\n        return PromiseResolve(createIterResult(value, false));\n      }\n\n      // Then we error, if an error happened\n      // This happens one time if at all, because after 'error'\n      // we stop listening\n      if (error) {\n        const p = PromiseReject(error);\n        // Only the first element errors\n        error = null;\n        return p;\n      }\n\n      // If the iterator is finished, resolve to done\n      if (finished) return closeHandler();\n\n      // Wait until an event happens\n      return new Promise(function(resolve, reject) {\n        unconsumedPromises.push({ resolve, reject });\n      });\n    },\n\n    return() {\n      return closeHandler();\n    },\n\n    throw(err) {\n      if (!err || !(err instanceof Error)) {\n        throw new ERR_INVALID_ARG_TYPE('EventEmitter.AsyncIterator',\n                                       'Error', err);\n      }\n      errorHandler(err);\n    },\n    [SymbolAsyncIterator]() {\n      return this;\n    },\n    [kWatermarkData]: {\n      /**\n       * The current queue size\n       * @returns {number}\n       */\n      get size() {\n        return size;\n      },\n      /**\n       * The low watermark. The emitter is resumed every time size is lower than it\n       * @returns {number}\n       */\n      get low() {\n        return lowWatermark;\n      },\n      /**\n       * The high watermark. The emitter is paused every time size is higher than it\n       * @returns {number}\n       */\n      get high() {\n        return highWatermark;\n      },\n      /**\n       * It checks whether the emitter is paused by the watermark controller or not\n       * @returns {boolean}\n       */\n      get isPaused() {\n        return paused;\n      },\n    },\n  }, AsyncIteratorPrototype);\n\n  // Adding event handlers\n  const { addEventListener, removeAll } = listenersController();\n  kFirstEventParam ??= require('internal/events/symbols').kFirstEventParam;\n  addEventListener(emitter, event, options[kFirstEventParam] ? eventHandler : function(...args) {\n    return eventHandler(args);\n  });\n  if (event !== 'error' && typeof emitter.on === 'function') {\n    addEventListener(emitter, 'error', errorHandler);\n  }\n  const closeEvents = options?.close;\n  if (closeEvents?.length) {\n    for (let i = 0; i < closeEvents.length; i++) {\n      addEventListener(emitter, closeEvents[i], closeHandler);\n    }\n  }\n\n  const abortListenerDisposable = signal ? addAbortListener(signal, abortListener) : null;\n\n  return iterator;\n\n  function abortListener() {\n    errorHandler(new AbortError(undefined, { cause: signal?.reason }));\n  }\n\n  function eventHandler(value) {\n    if (unconsumedPromises.isEmpty()) {\n      size++;\n      if (!paused && size > highWatermark) {\n        paused = true;\n        emitter.pause();\n      }\n      unconsumedEvents.push(value);\n    } else unconsumedPromises.shift().resolve(createIterResult(value, false));\n  }\n\n  function errorHandler(err) {\n    if (unconsumedPromises.isEmpty()) error = err;\n    else unconsumedPromises.shift().reject(err);\n\n    closeHandler();\n  }\n\n  function closeHandler() {\n    abortListenerDisposable?.[SymbolDispose]();\n    removeAll();\n    finished = true;\n    paused = false;\n    const doneResult = createIterResult(undefined, true);\n    while (!unconsumedPromises.isEmpty()) {\n      unconsumedPromises.shift().resolve(doneResult);\n    }\n\n    return PromiseResolve(doneResult);\n  }\n}", True)
                                local_t2p_l10373_b017488eb5_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l10373_b017488eb5_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.getEventListeners", 10.0, "getEventListeners", 2.0, "function getEventListeners(emitterOrTarget, type) {\n  // First check if EventEmitter\n  if (typeof emitterOrTarget.listeners === 'function') {\n    return emitterOrTarget.listeners(type);\n  }\n  // Require event target lazily to avoid always loading it\n  const { isEventTarget, kEvents } = require('internal/event_target');\n  if (isEventTarget(emitterOrTarget)) {\n    const root = emitterOrTarget[kEvents]?.get(type);\n    const listeners = [];\n    let handler = root?.next;\n    while (handler?.listener !== undefined) {\n      const listener = handler.listener?.deref ?\n        handler.listener.deref() : handler.listener;\n      listeners.push(listener);\n      handler = handler.next;\n    }\n    return listeners;\n  }\n  throw new ERR_INVALID_ARG_TYPE('emitter',\n                                 ['EventEmitter', 'EventTarget'],\n                                 emitterOrTarget);\n}", True)
                                local_t2p_l10374_107d2000c1_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l10374_107d2000c1_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.getMaxListeners", 11.0, "getMaxListeners", 1.0, "function getMaxListeners(emitterOrTarget) {\n  if (typeof emitterOrTarget?.getMaxListeners === 'function') {\n    return _getMaxListeners(emitterOrTarget);\n  } else if (typeof emitterOrTarget?.[kMaxEventTargetListeners] === 'number') {\n    return emitterOrTarget[kMaxEventTargetListeners];\n  }\n\n  throw new ERR_INVALID_ARG_TYPE('emitter',\n                                 ['EventEmitter', 'EventTarget'],\n                                 emitterOrTarget);\n}", True)
                                local_t2p_l10375_ba6fc00f6e_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l10375_ba6fc00f6e_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.listenerCount", 12.0, "listenerCount", 2.0, "function listenerCount(emitterOrTarget, type) {\n  if (typeof emitterOrTarget.listenerCount === 'function') {\n    return emitterOrTarget.listenerCount(type);\n  }\n  const { isEventTarget, kEvents } = require('internal/event_target');\n  if (isEventTarget(emitterOrTarget)) {\n    return emitterOrTarget[kEvents]?.get(type)?.size ?? 0;\n  }\n  throw new ERR_INVALID_ARG_TYPE('emitter',\n                                 ['EventEmitter', 'EventTarget'],\n                                 emitterOrTarget);\n}", True)
                                local_t2p_l10376_00f16073b1_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l10376_00f16073b1_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.EventEmitter", 6.0, "EventEmitter", 1.0, "function EventEmitter(opts) {\n  EventEmitter.init.call(this, opts);\n}", True)
                                local_t2p_l10377_b0e722334b_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l10377_b0e722334b_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.captureRejections.get", 13.0, "get", 0.0, "get() {\n    return EventEmitter.prototype[kCapture];\n  }", False)
                                local_t2p_l10378_b3a2e39472_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l10378_b3a2e39472_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.captureRejections.set", 14.0, "set", 1.0, "set(value) {\n    validateBoolean(value, 'EventEmitter.captureRejections');\n\n    EventEmitter.prototype[kCapture] = value;\n  }", False)
                                local_t2p_l10379_5775568c32_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l10379_5775568c32_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.EventEmitterAsyncResource.get", 15.0, "lazyEventEmitterAsyncResource", 0.0, "function lazyEventEmitterAsyncResource() {\n  if (EventEmitterAsyncResource === undefined) {\n    const {\n      AsyncResource,\n    } = require('async_hooks');\n\n    class EventEmitterReferencingAsyncResource extends AsyncResource {\n      #eventEmitter;\n\n      /**\n       * @param {EventEmitter} ee\n       * @param {string} [type]\n       * @param {{\n       *   triggerAsyncId?: number,\n       *   requireManualDestroy?: boolean,\n       * }} [options]\n       */\n      constructor(ee, type, options) {\n        super(type, options);\n        this.#eventEmitter = ee;\n      }\n\n      /**\n       * @type {EventEmitter}\n       */\n      get eventEmitter() {\n        return this.#eventEmitter;\n      }\n    }\n\n    EventEmitterAsyncResource =\n      class EventEmitterAsyncResource extends EventEmitter {\n        #asyncResource;\n\n        /**\n         * @param {{\n         *   name?: string,\n         *   triggerAsyncId?: number,\n         *   requireManualDestroy?: boolean,\n         * }} [options]\n         */\n        constructor(options = undefined) {\n          let name;\n          if (typeof options === 'string') {\n            name = options;\n            options = undefined;\n          } else {\n            if (new.target === EventEmitterAsyncResource) {\n              validateString(options?.name, 'options.name');\n            }\n            name = options?.name || new.target.name;\n          }\n          super(options);\n\n          this.#asyncResource = new EventEmitterReferencingAsyncResource(this, name, options);\n        }\n\n        /**\n         * @param {symbol|string} event\n         * @param {any[]} args\n         * @returns {boolean}\n         */\n        emit(event, ...args) {\n          const asyncResource = this.#asyncResource;\n          ArrayPrototypeUnshift(args, super.emit, this, event);\n          return ReflectApply(asyncResource.runInAsyncScope, asyncResource,\n                              args);\n        }\n\n        /**\n         * @returns {void}\n         */\n        emitDestroy() {\n          this.#asyncResource.emitDestroy();\n        }\n\n        /**\n         * @type {number}\n         */\n        get asyncId() {\n          return this.#asyncResource.asyncId();\n        }\n\n        /**\n         * @type {number}\n         */\n        get triggerAsyncId() {\n          return this.#asyncResource.triggerAsyncId();\n        }\n\n        /**\n         * @type {EventEmitterReferencingAsyncResource}\n         */\n        get asyncResource() {\n          return this.#asyncResource;\n        }\n      };\n  }\n  return EventEmitterAsyncResource;\n}", True)
                                local_t2p_l10380_425e6a880e_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l10380_425e6a880e_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.defaultMaxListeners.get", 16.0, "get", 0.0, "function() {\n    return defaultMaxListeners;\n  }", True)
                                local_t2p_l10381_a021c052f0_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l10381_a021c052f0_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.defaultMaxListeners.set", 17.0, "set", 1.0, "function(arg) {\n    validateNumber(arg, 'defaultMaxListeners', 0);\n    defaultMaxListeners = arg;\n  }", True)
                                local_t2p_l10382_b0f2189af4_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l10382_b0f2189af4_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.setMaxListeners", 18.0, "", 0.0, "function(n = defaultMaxListeners, ...eventTargets) {\n    validateNumber(n, 'setMaxListeners', 0);\n    if (eventTargets.length === 0) {\n      defaultMaxListeners = n;\n    } else {\n      if (isEventTarget === undefined)\n        isEventTarget = require('internal/event_target').isEventTarget;\n\n      for (let i = 0; i < eventTargets.length; i++) {\n        const target = eventTargets[i];\n        if (isEventTarget(target)) {\n          target[kMaxEventTargetListeners] = n;\n          target[kMaxEventTargetListenersWarned] = false;\n        } else if (typeof target.setMaxListeners === 'function') {\n          target.setMaxListeners(n);\n        } else {\n          throw new ERR_INVALID_ARG_TYPE(\n            'eventTargets',\n            ['EventEmitter', 'EventTarget'],\n            target);\n        }\n      }\n    }\n  }", True)
                                local_t2p_l10383_4f50515636_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l10383_4f50515636_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.init", 19.0, "", 1.0, "function(opts) {\n\n  if (this._events === undefined ||\n      this._events === ObjectGetPrototypeOf(this)._events) {\n    this._events = { __proto__: null };\n    this._eventsCount = 0;\n    this[kShapeMode] = false;\n  } else {\n    this[kShapeMode] = true;\n  }\n\n  this._maxListeners ||= undefined;\n\n\n  if (opts?.captureRejections) {\n    validateBoolean(opts.captureRejections, 'options.captureRejections');\n    this[kCapture] = Boolean(opts.captureRejections);\n  } else {\n    // Assigning the kCapture property directly saves an expensive\n    // prototype lookup in a very sensitive hot path.\n    this[kCapture] = EventEmitter.prototype[kCapture];\n  }\n}", True)
                                local_t2p_l10384_202df98f8c_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l10384_202df98f8c_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.constructor", 6.0, "EventEmitter", 1.0, "function EventEmitter(opts) {\n  EventEmitter.init.call(this, opts);\n}", True)
                                local_t2p_l10385_45b9979a66_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l10385_45b9979a66_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.setMaxListeners", 20.0, "setMaxListeners", 1.0, "function setMaxListeners(n) {\n  validateNumber(n, 'setMaxListeners', 0);\n  this._maxListeners = n;\n  return this;\n}", True)
                                local_t2p_l10386_806d4c90e8_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l10386_806d4c90e8_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.getMaxListeners", 21.0, "getMaxListeners", 0.0, "function getMaxListeners() {\n  return _getMaxListeners(this);\n}", True)
                                local_t2p_l10387_ff11721a47_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            value_93 = _roots.keep(local_t2p_l10387_ff11721a47_91)
                            value_94 = _roots.keep(value_93)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.emit", 22.0, "emit", 1.0, "function emit(type, ...args) {\n  let doError = (type === 'error');\n\n  const events = this._events;\n  if (events !== undefined) {\n    if (doError && events[kErrorMonitor] !== undefined)\n      this.emit(kErrorMonitor, ...args);\n    doError &&= events.error === undefined;\n  } else if (!doError)\n    return false;\n\n  // If there is no 'error' event listener then throw.\n  if (doError) {\n    const er = getUnhandledErrorException(this, args);\n    // Note: The comments on the `throw` lines are intentional, they show\n    // up in Node's output if this results in an unhandled exception.\n    throw er; // Unhandled 'error' event\n  }\n\n  const handler = events[type];\n\n  if (handler === undefined)\n    return false;\n\n  if (typeof handler === 'function') {\n    const result = handler.apply(this, args);\n\n    // We check if result is undefined first because that\n    // is the most common case so we do not pay any perf\n    // penalty\n    if (result !== undefined && result !== null) {\n      addCatch(this, result, type, args);\n    }\n  } else {\n    handler[kEmitting]++;\n    try {\n      for (let i = 0; i < handler.length; ++i) {\n        const result = ReflectApply(handler[i], this, args);\n\n        // We check if result is undefined first because that\n        // is the most common case so we do not pay any perf\n        // penalty.\n        // This code is duplicated because extracting it away\n        // would make it non-inlineable.\n        if (result !== undefined && result !== null) {\n          addCatch(this, result, type, args);\n        }\n      }\n    } finally {\n      handler[kEmitting]--;\n    }\n  }\n\n  return true;\n}", True)
                                local_t2p_l10388_222aa1981c_96 = _roots.bind(_Cell(value_96))
                            finally:
                                _roots.heap.poll()
                            value_98 = _roots.keep(local_t2p_l10388_222aa1981c_96)
                            value_99 = _roots.keep(value_98)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.addListener", 23.0, "addListener", 2.0, "function addListener(type, listener) {\n  return _addListener(this, type, listener, false);\n}", True)
                                local_t2p_l10389_100a23a11c_101 = _roots.bind(_Cell(value_101))
                            finally:
                                _roots.heap.poll()
                            value_103 = _roots.keep(local_t2p_l10389_100a23a11c_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.on", 23.0, "addListener", 2.0, "function addListener(type, listener) {\n  return _addListener(this, type, listener, false);\n}", True)
                                local_t2p_l10390_d06e644cbd_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l10390_d06e644cbd_106)
                            value_109 = _roots.keep(value_108)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.prependListener", 24.0, "prependListener", 2.0, "function prependListener(type, listener) {\n      return _addListener(this, type, listener, true);\n    }", True)
                                local_t2p_l10391_cbc2080e0f_111 = _roots.bind(_Cell(value_111))
                            finally:
                                _roots.heap.poll()
                            value_113 = _roots.keep(local_t2p_l10391_cbc2080e0f_111)
                            value_114 = _roots.keep(value_113)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.once", 25.0, "once", 2.0, "function once(type, listener) {\n  checkListener(listener);\n\n  this.on(type, _onceWrap(this, type, listener));\n  return this;\n}", True)
                                local_t2p_l10392_d00dc78fa0_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l10392_d00dc78fa0_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.prependOnceListener", 26.0, "prependOnceListener", 2.0, "function prependOnceListener(type, listener) {\n      checkListener(listener);\n\n      this.prependListener(type, _onceWrap(this, type, listener));\n      return this;\n    }", True)
                                local_t2p_l10393_0dd399d2e8_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l10393_0dd399d2e8_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.removeListener", 27.0, "removeListener", 2.0, "function removeListener(type, listener) {\n      checkListener(listener);\n\n      const events = this._events;\n      if (events === undefined)\n        return this;\n\n      let list = events[type];\n      if (list === undefined)\n        return this;\n\n      if (list === listener || list.listener === listener) {\n        this._eventsCount -= 1;\n\n        if (this[kShapeMode]) {\n          events[type] = undefined;\n        } else if (this._eventsCount === 0) {\n          this._events = { __proto__: null };\n        } else {\n          delete events[type];\n        }\n\n        if (events.removeListener !== undefined)\n          this.emit('removeListener', type, list.listener || listener);\n      } else if (typeof list !== 'function') {\n        list = ensureMutableListenerArray(events, type, list);\n        let position = -1;\n\n        for (let i = list.length - 1; i >= 0; i--) {\n          if (list[i] === listener || list[i].listener === listener) {\n            position = i;\n            break;\n          }\n        }\n\n        if (position < 0)\n          return this;\n\n        if (position === 0)\n          list.shift();\n        else {\n          spliceOne(list, position);\n        }\n\n        if (list.length === 1)\n          events[type] = list[0];\n\n        if (events.removeListener !== undefined)\n          this.emit('removeListener', type, listener);\n      }\n\n      return this;\n    }", True)
                                local_t2p_l10394_22d4c59665_126 = _roots.bind(_Cell(value_126))
                            finally:
                                _roots.heap.poll()
                            value_128 = _roots.keep(local_t2p_l10394_22d4c59665_126)
                            value_129 = _roots.keep(value_128)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.off", 27.0, "removeListener", 2.0, "function removeListener(type, listener) {\n      checkListener(listener);\n\n      const events = this._events;\n      if (events === undefined)\n        return this;\n\n      let list = events[type];\n      if (list === undefined)\n        return this;\n\n      if (list === listener || list.listener === listener) {\n        this._eventsCount -= 1;\n\n        if (this[kShapeMode]) {\n          events[type] = undefined;\n        } else if (this._eventsCount === 0) {\n          this._events = { __proto__: null };\n        } else {\n          delete events[type];\n        }\n\n        if (events.removeListener !== undefined)\n          this.emit('removeListener', type, list.listener || listener);\n      } else if (typeof list !== 'function') {\n        list = ensureMutableListenerArray(events, type, list);\n        let position = -1;\n\n        for (let i = list.length - 1; i >= 0; i--) {\n          if (list[i] === listener || list[i].listener === listener) {\n            position = i;\n            break;\n          }\n        }\n\n        if (position < 0)\n          return this;\n\n        if (position === 0)\n          list.shift();\n        else {\n          spliceOne(list, position);\n        }\n\n        if (list.length === 1)\n          events[type] = list[0];\n\n        if (events.removeListener !== undefined)\n          this.emit('removeListener', type, listener);\n      }\n\n      return this;\n    }", True)
                                local_t2p_l10395_37521400d4_131 = _roots.bind(_Cell(value_131))
                            finally:
                                _roots.heap.poll()
                            value_133 = _roots.keep(local_t2p_l10395_37521400d4_131)
                            value_134 = _roots.keep(value_133)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.removeAllListeners", 28.0, "removeAllListeners", 1.0, "function removeAllListeners(type) {\n      const events = this._events;\n      if (events === undefined)\n        return this;\n\n      // Not listening for removeListener, no need to emit\n      if (events.removeListener === undefined) {\n        if (arguments.length === 0) {\n          this._events = { __proto__: null };\n          this._eventsCount = 0;\n        } else if (events[type] !== undefined) {\n          if (--this._eventsCount === 0)\n            this._events = { __proto__: null };\n          else\n            delete events[type];\n        }\n        this[kShapeMode] = false;\n        return this;\n      }\n\n      // Emit removeListener for all listeners on all events\n      if (arguments.length === 0) {\n        for (const key of ReflectOwnKeys(events)) {\n          if (key === 'removeListener') continue;\n          this.removeAllListeners(key);\n        }\n        this.removeAllListeners('removeListener');\n        this._events = { __proto__: null };\n        this._eventsCount = 0;\n        this[kShapeMode] = false;\n        return this;\n      }\n\n      const listeners = events[type];\n\n      if (typeof listeners === 'function') {\n        this.removeListener(type, listeners);\n      } else if (listeners !== undefined) {\n        // LIFO order\n        for (let i = listeners.length - 1; i >= 0; i--) {\n          this.removeListener(type, listeners[i]);\n        }\n      }\n\n      return this;\n    }", True)
                                local_t2p_l10396_4651d2a6c7_136 = _roots.bind(_Cell(value_136))
                            finally:
                                _roots.heap.poll()
                            value_138 = _roots.keep(local_t2p_l10396_4651d2a6c7_136)
                            value_139 = _roots.keep(value_138)
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.listeners", 29.0, "listeners", 1.0, "function listeners(type) {\n  return _listeners(this, type, true);\n}", True)
                                local_t2p_l10397_4b145237dc_141 = _roots.bind(_Cell(value_141))
                            finally:
                                _roots.heap.poll()
                            value_143 = _roots.keep(local_t2p_l10397_4b145237dc_141)
                            value_144 = _roots.keep(value_143)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.rawListeners", 30.0, "rawListeners", 1.0, "function rawListeners(type) {\n  return _listeners(this, type, false);\n}", True)
                                local_t2p_l10398_ce2af3e115_146 = _roots.bind(_Cell(value_146))
                            finally:
                                _roots.heap.poll()
                            value_148 = _roots.keep(local_t2p_l10398_ce2af3e115_146)
                            value_149 = _roots.keep(value_148)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.listenerCount", 31.0, "listenerCount", 2.0, "function listenerCount(type, listener) {\n  const events = this._events;\n\n  if (events !== undefined) {\n    const evlistener = events[type];\n\n    if (typeof evlistener === 'function') {\n      if (listener != null) {\n        return listener === evlistener || listener === evlistener.listener ? 1 : 0;\n      }\n\n      return 1;\n    } else if (evlistener !== undefined) {\n      if (listener != null) {\n        let matching = 0;\n\n        for (let i = 0, l = evlistener.length; i < l; i++) {\n          if (evlistener[i] === listener || evlistener[i].listener === listener) {\n            matching++;\n          }\n        }\n\n        return matching;\n      }\n\n      return evlistener.length;\n    }\n  }\n\n  return 0;\n}", True)
                                local_t2p_l10399_15bfe9e827_151 = _roots.bind(_Cell(value_151))
                            finally:
                                _roots.heap.poll()
                            value_153 = _roots.keep(local_t2p_l10399_15bfe9e827_151)
                            value_154 = _roots.keep(value_153)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_78815b0669("EventEmitter.prototype.eventNames", 32.0, "eventNames", 0.0, "function eventNames() {\n  if (this._eventsCount === 0)\n    return [];\n  const events = this._events;\n  const names = [];\n  for (const key of ReflectOwnKeys(events)) {\n    // Removed listeners leave the key in place with an `undefined` value.\n    if (events[key] !== undefined)\n      ArrayPrototypePush(names, key);\n  }\n  return names;\n}", True)
                                local_t2p_l10400_f74c212705_156 = _roots.bind(_Cell(value_156))
                            finally:
                                _roots.heap.poll()
                            value_158 = _roots.keep(local_t2p_l10400_f74c212705_156)
                            value_159 = _roots.keep(value_158)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        value_161 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160], 32))
                        local_t2p_l10401_cc43266b27_161 = _roots.bind(_Cell(value_161))
                    value_163 = _roots.keep(local_t2p_l10401_cc43266b27_161)
                    value_164 = _roots.keep(value_163)
                _roots.operands[0].append(value_164)
                return value_164
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node24_event_metadata_ts_jsEmitte_c09eb162a1(state):
    "Generated function: fn_t2p_rt_node24_event_metadata_ts_jsEmitte_c09eb162a1"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            try:
                                value_1 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "length", False, False, True, False, False)
                                local_t2p_l10402_b8098d392a_1 = _roots.bind(_Cell(value_1))
                            finally:
                                _roots.heap.poll()
                            value_3 = _roots.keep(local_t2p_l10402_b8098d392a_1)
                            value_4 = _roots.keep(value_3)
                        value_5 = _Cell(value_4)
                        _roots.operands[-1].append(value_5)
                        with _roots.heap.scope_context:
                            try:
                                value_6 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "name", False, False, True, False, False)
                                local_t2p_l10403_dd2f040a5b_6 = _roots.bind(_Cell(value_6))
                            finally:
                                _roots.heap.poll()
                            value_8 = _roots.keep(local_t2p_l10403_dd2f040a5b_6)
                            value_9 = _roots.keep(value_8)
                        value_10 = _Cell(value_9)
                        _roots.operands[-1].append(value_10)
                        with _roots.heap.scope_context:
                            try:
                                value_11 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "prototype", False, False, False, True, False)
                                local_t2p_l10404_c0483294ba_11 = _roots.bind(_Cell(value_11))
                            finally:
                                _roots.heap.poll()
                            value_13 = _roots.keep(local_t2p_l10404_c0483294ba_11)
                            value_14 = _roots.keep(value_13)
                        value_15 = _Cell(value_14)
                        _roots.operands[-1].append(value_15)
                        with _roots.heap.scope_context:
                            try:
                                value_16 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "addAbortListener", False, True, True, True, False)
                                local_t2p_l10405_c358231cd5_16 = _roots.bind(_Cell(value_16))
                            finally:
                                _roots.heap.poll()
                            value_18 = _roots.keep(local_t2p_l10405_c358231cd5_16)
                            value_19 = _roots.keep(value_18)
                        value_20 = _Cell(value_19)
                        _roots.operands[-1].append(value_20)
                        with _roots.heap.scope_context:
                            try:
                                value_21 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "once", False, True, True, True, False)
                                local_t2p_l10406_02e259d711_21 = _roots.bind(_Cell(value_21))
                            finally:
                                _roots.heap.poll()
                            value_23 = _roots.keep(local_t2p_l10406_02e259d711_21)
                            value_24 = _roots.keep(value_23)
                        value_25 = _Cell(value_24)
                        _roots.operands[-1].append(value_25)
                        with _roots.heap.scope_context:
                            try:
                                value_26 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "on", False, True, True, True, False)
                                local_t2p_l10407_6fd7b3f2a8_26 = _roots.bind(_Cell(value_26))
                            finally:
                                _roots.heap.poll()
                            value_28 = _roots.keep(local_t2p_l10407_6fd7b3f2a8_26)
                            value_29 = _roots.keep(value_28)
                        value_30 = _Cell(value_29)
                        _roots.operands[-1].append(value_30)
                        with _roots.heap.scope_context:
                            try:
                                value_31 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "getEventListeners", False, True, True, True, False)
                                local_t2p_l10408_ed0d9dc26c_31 = _roots.bind(_Cell(value_31))
                            finally:
                                _roots.heap.poll()
                            value_33 = _roots.keep(local_t2p_l10408_ed0d9dc26c_31)
                            value_34 = _roots.keep(value_33)
                        value_35 = _Cell(value_34)
                        _roots.operands[-1].append(value_35)
                        with _roots.heap.scope_context:
                            try:
                                value_36 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "getMaxListeners", False, True, True, True, False)
                                local_t2p_l10409_4ba10ebdfd_36 = _roots.bind(_Cell(value_36))
                            finally:
                                _roots.heap.poll()
                            value_38 = _roots.keep(local_t2p_l10409_4ba10ebdfd_36)
                            value_39 = _roots.keep(value_38)
                        value_40 = _Cell(value_39)
                        _roots.operands[-1].append(value_40)
                        with _roots.heap.scope_context:
                            try:
                                value_41 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "listenerCount", False, True, True, True, False)
                                local_t2p_l10410_6ee3a07730_41 = _roots.bind(_Cell(value_41))
                            finally:
                                _roots.heap.poll()
                            value_43 = _roots.keep(local_t2p_l10410_6ee3a07730_41)
                            value_44 = _roots.keep(value_43)
                        value_45 = _Cell(value_44)
                        _roots.operands[-1].append(value_45)
                        with _roots.heap.scope_context:
                            try:
                                value_46 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "EventEmitter", False, True, True, True, False)
                                local_t2p_l10411_4c44d386e7_46 = _roots.bind(_Cell(value_46))
                            finally:
                                _roots.heap.poll()
                            value_48 = _roots.keep(local_t2p_l10411_4c44d386e7_46)
                            value_49 = _roots.keep(value_48)
                        value_50 = _Cell(value_49)
                        _roots.operands[-1].append(value_50)
                        with _roots.heap.scope_context:
                            try:
                                value_51 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "usingDomains", False, True, True, True, False)
                                local_t2p_l10412_5f43685bd9_51 = _roots.bind(_Cell(value_51))
                            finally:
                                _roots.heap.poll()
                            value_53 = _roots.keep(local_t2p_l10412_5f43685bd9_51)
                            value_54 = _roots.keep(value_53)
                        value_55 = _Cell(value_54)
                        _roots.operands[-1].append(value_55)
                        with _roots.heap.scope_context:
                            try:
                                value_56 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "captureRejectionSymbol", False, True, True, True, False)
                                local_t2p_l10413_e02c12ac4a_56 = _roots.bind(_Cell(value_56))
                            finally:
                                _roots.heap.poll()
                            value_58 = _roots.keep(local_t2p_l10413_e02c12ac4a_56)
                            value_59 = _roots.keep(value_58)
                        value_60 = _Cell(value_59)
                        _roots.operands[-1].append(value_60)
                        with _roots.heap.scope_context:
                            try:
                                value_61 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "captureRejections", False, True, False, False, True)
                                local_t2p_l10414_31c774f799_61 = _roots.bind(_Cell(value_61))
                            finally:
                                _roots.heap.poll()
                            value_63 = _roots.keep(local_t2p_l10414_31c774f799_61)
                            value_64 = _roots.keep(value_63)
                        value_65 = _Cell(value_64)
                        _roots.operands[-1].append(value_65)
                        with _roots.heap.scope_context:
                            try:
                                value_66 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "EventEmitterAsyncResource", False, True, True, False, True)
                                local_t2p_l10415_077874bbf4_66 = _roots.bind(_Cell(value_66))
                            finally:
                                _roots.heap.poll()
                            value_68 = _roots.keep(local_t2p_l10415_077874bbf4_66)
                            value_69 = _roots.keep(value_68)
                        value_70 = _Cell(value_69)
                        _roots.operands[-1].append(value_70)
                        with _roots.heap.scope_context:
                            try:
                                value_71 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "errorMonitor", False, True, True, True, False)
                                local_t2p_l10416_5f695f13c1_71 = _roots.bind(_Cell(value_71))
                            finally:
                                _roots.heap.poll()
                            value_73 = _roots.keep(local_t2p_l10416_5f695f13c1_71)
                            value_74 = _roots.keep(value_73)
                        value_75 = _Cell(value_74)
                        _roots.operands[-1].append(value_75)
                        with _roots.heap.scope_context:
                            try:
                                value_76 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "defaultMaxListeners", False, True, False, False, True)
                                local_t2p_l10417_14b2db633b_76 = _roots.bind(_Cell(value_76))
                            finally:
                                _roots.heap.poll()
                            value_78 = _roots.keep(local_t2p_l10417_14b2db633b_76)
                            value_79 = _roots.keep(value_78)
                        value_80 = _Cell(value_79)
                        _roots.operands[-1].append(value_80)
                        with _roots.heap.scope_context:
                            try:
                                value_81 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "kMaxEventTargetListeners", False, False, False, False, False)
                                local_t2p_l10418_ec4ad75681_81 = _roots.bind(_Cell(value_81))
                            finally:
                                _roots.heap.poll()
                            value_83 = _roots.keep(local_t2p_l10418_ec4ad75681_81)
                            value_84 = _roots.keep(value_83)
                        value_85 = _Cell(value_84)
                        _roots.operands[-1].append(value_85)
                        with _roots.heap.scope_context:
                            try:
                                value_86 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "kMaxEventTargetListenersWarned", False, False, False, False, False)
                                local_t2p_l10419_5a3491dcdd_86 = _roots.bind(_Cell(value_86))
                            finally:
                                _roots.heap.poll()
                            value_88 = _roots.keep(local_t2p_l10419_5a3491dcdd_86)
                            value_89 = _roots.keep(value_88)
                        value_90 = _Cell(value_89)
                        _roots.operands[-1].append(value_90)
                        with _roots.heap.scope_context:
                            try:
                                value_91 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "setMaxListeners", False, True, True, True, False)
                                local_t2p_l10420_e6ff0cb48c_91 = _roots.bind(_Cell(value_91))
                            finally:
                                _roots.heap.poll()
                            value_93 = _roots.keep(local_t2p_l10420_e6ff0cb48c_91)
                            value_94 = _roots.keep(value_93)
                        value_95 = _Cell(value_94)
                        _roots.operands[-1].append(value_95)
                        with _roots.heap.scope_context:
                            try:
                                value_96 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter", "init", False, True, True, True, False)
                                local_t2p_l10421_701c3cd68c_96 = _roots.bind(_Cell(value_96))
                            finally:
                                _roots.heap.poll()
                            value_98 = _roots.keep(local_t2p_l10421_701c3cd68c_96)
                            value_99 = _roots.keep(value_98)
                        value_100 = _Cell(value_99)
                        _roots.operands[-1].append(value_100)
                        with _roots.heap.scope_context:
                            try:
                                value_101 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "constructor", False, False, True, True, False)
                                local_t2p_l10422_6df1682e16_101 = _roots.bind(_Cell(value_101))
                            finally:
                                _roots.heap.poll()
                            value_103 = _roots.keep(local_t2p_l10422_6df1682e16_101)
                            value_104 = _roots.keep(value_103)
                        value_105 = _Cell(value_104)
                        _roots.operands[-1].append(value_105)
                        with _roots.heap.scope_context:
                            try:
                                value_106 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "_events", False, True, True, True, False)
                                local_t2p_l10423_f90c00af34_106 = _roots.bind(_Cell(value_106))
                            finally:
                                _roots.heap.poll()
                            value_108 = _roots.keep(local_t2p_l10423_f90c00af34_106)
                            value_109 = _roots.keep(value_108)
                        value_110 = _Cell(value_109)
                        _roots.operands[-1].append(value_110)
                        with _roots.heap.scope_context:
                            try:
                                value_111 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "_eventsCount", False, True, True, True, False)
                                local_t2p_l10424_3e78e14657_111 = _roots.bind(_Cell(value_111))
                            finally:
                                _roots.heap.poll()
                            value_113 = _roots.keep(local_t2p_l10424_3e78e14657_111)
                            value_114 = _roots.keep(value_113)
                        value_115 = _Cell(value_114)
                        _roots.operands[-1].append(value_115)
                        with _roots.heap.scope_context:
                            try:
                                value_116 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "_maxListeners", False, True, True, True, False)
                                local_t2p_l10425_848d5c9601_116 = _roots.bind(_Cell(value_116))
                            finally:
                                _roots.heap.poll()
                            value_118 = _roots.keep(local_t2p_l10425_848d5c9601_116)
                            value_119 = _roots.keep(value_118)
                        value_120 = _Cell(value_119)
                        _roots.operands[-1].append(value_120)
                        with _roots.heap.scope_context:
                            try:
                                value_121 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "setMaxListeners", False, True, True, True, False)
                                local_t2p_l10426_509dc4bf1b_121 = _roots.bind(_Cell(value_121))
                            finally:
                                _roots.heap.poll()
                            value_123 = _roots.keep(local_t2p_l10426_509dc4bf1b_121)
                            value_124 = _roots.keep(value_123)
                        value_125 = _Cell(value_124)
                        _roots.operands[-1].append(value_125)
                        with _roots.heap.scope_context:
                            try:
                                value_126 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "getMaxListeners", False, True, True, True, False)
                                local_t2p_l10427_8bea8a8736_126 = _roots.bind(_Cell(value_126))
                            finally:
                                _roots.heap.poll()
                            value_128 = _roots.keep(local_t2p_l10427_8bea8a8736_126)
                            value_129 = _roots.keep(value_128)
                        value_130 = _Cell(value_129)
                        _roots.operands[-1].append(value_130)
                        with _roots.heap.scope_context:
                            try:
                                value_131 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "emit", False, True, True, True, False)
                                local_t2p_l10428_93b826fedc_131 = _roots.bind(_Cell(value_131))
                            finally:
                                _roots.heap.poll()
                            value_133 = _roots.keep(local_t2p_l10428_93b826fedc_131)
                            value_134 = _roots.keep(value_133)
                        value_135 = _Cell(value_134)
                        _roots.operands[-1].append(value_135)
                        with _roots.heap.scope_context:
                            try:
                                value_136 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "addListener", False, True, True, True, False)
                                local_t2p_l10429_d9875622af_136 = _roots.bind(_Cell(value_136))
                            finally:
                                _roots.heap.poll()
                            value_138 = _roots.keep(local_t2p_l10429_d9875622af_136)
                            value_139 = _roots.keep(value_138)
                        value_140 = _Cell(value_139)
                        _roots.operands[-1].append(value_140)
                        with _roots.heap.scope_context:
                            try:
                                value_141 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "on", False, True, True, True, False)
                                local_t2p_l10430_29e97db412_141 = _roots.bind(_Cell(value_141))
                            finally:
                                _roots.heap.poll()
                            value_143 = _roots.keep(local_t2p_l10430_29e97db412_141)
                            value_144 = _roots.keep(value_143)
                        value_145 = _Cell(value_144)
                        _roots.operands[-1].append(value_145)
                        with _roots.heap.scope_context:
                            try:
                                value_146 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "prependListener", False, True, True, True, False)
                                local_t2p_l10431_d7da1daef8_146 = _roots.bind(_Cell(value_146))
                            finally:
                                _roots.heap.poll()
                            value_148 = _roots.keep(local_t2p_l10431_d7da1daef8_146)
                            value_149 = _roots.keep(value_148)
                        value_150 = _Cell(value_149)
                        _roots.operands[-1].append(value_150)
                        with _roots.heap.scope_context:
                            try:
                                value_151 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "once", False, True, True, True, False)
                                local_t2p_l10432_d85bbf9dbf_151 = _roots.bind(_Cell(value_151))
                            finally:
                                _roots.heap.poll()
                            value_153 = _roots.keep(local_t2p_l10432_d85bbf9dbf_151)
                            value_154 = _roots.keep(value_153)
                        value_155 = _Cell(value_154)
                        _roots.operands[-1].append(value_155)
                        with _roots.heap.scope_context:
                            try:
                                value_156 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "prependOnceListener", False, True, True, True, False)
                                local_t2p_l10433_dd24081c9d_156 = _roots.bind(_Cell(value_156))
                            finally:
                                _roots.heap.poll()
                            value_158 = _roots.keep(local_t2p_l10433_dd24081c9d_156)
                            value_159 = _roots.keep(value_158)
                        value_160 = _Cell(value_159)
                        _roots.operands[-1].append(value_160)
                        with _roots.heap.scope_context:
                            try:
                                value_161 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "removeListener", False, True, True, True, False)
                                local_t2p_l10434_446a428019_161 = _roots.bind(_Cell(value_161))
                            finally:
                                _roots.heap.poll()
                            value_163 = _roots.keep(local_t2p_l10434_446a428019_161)
                            value_164 = _roots.keep(value_163)
                        value_165 = _Cell(value_164)
                        _roots.operands[-1].append(value_165)
                        with _roots.heap.scope_context:
                            try:
                                value_166 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "off", False, True, True, True, False)
                                local_t2p_l10435_8b146248e8_166 = _roots.bind(_Cell(value_166))
                            finally:
                                _roots.heap.poll()
                            value_168 = _roots.keep(local_t2p_l10435_8b146248e8_166)
                            value_169 = _roots.keep(value_168)
                        value_170 = _Cell(value_169)
                        _roots.operands[-1].append(value_170)
                        with _roots.heap.scope_context:
                            try:
                                value_171 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "removeAllListeners", False, True, True, True, False)
                                local_t2p_l10436_0fd0454e95_171 = _roots.bind(_Cell(value_171))
                            finally:
                                _roots.heap.poll()
                            value_173 = _roots.keep(local_t2p_l10436_0fd0454e95_171)
                            value_174 = _roots.keep(value_173)
                        value_175 = _Cell(value_174)
                        _roots.operands[-1].append(value_175)
                        with _roots.heap.scope_context:
                            try:
                                value_176 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "listeners", False, True, True, True, False)
                                local_t2p_l10437_5bddddbb0f_176 = _roots.bind(_Cell(value_176))
                            finally:
                                _roots.heap.poll()
                            value_178 = _roots.keep(local_t2p_l10437_5bddddbb0f_176)
                            value_179 = _roots.keep(value_178)
                        value_180 = _Cell(value_179)
                        _roots.operands[-1].append(value_180)
                        with _roots.heap.scope_context:
                            try:
                                value_181 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "rawListeners", False, True, True, True, False)
                                local_t2p_l10438_9801f83fdf_181 = _roots.bind(_Cell(value_181))
                            finally:
                                _roots.heap.poll()
                            value_183 = _roots.keep(local_t2p_l10438_9801f83fdf_181)
                            value_184 = _roots.keep(value_183)
                        value_185 = _Cell(value_184)
                        _roots.operands[-1].append(value_185)
                        with _roots.heap.scope_context:
                            try:
                                value_186 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "listenerCount", False, True, True, True, False)
                                local_t2p_l10439_de79d802e3_186 = _roots.bind(_Cell(value_186))
                            finally:
                                _roots.heap.poll()
                            value_188 = _roots.keep(local_t2p_l10439_de79d802e3_186)
                            value_189 = _roots.keep(value_188)
                        value_190 = _Cell(value_189)
                        _roots.operands[-1].append(value_190)
                        with _roots.heap.scope_context:
                            try:
                                value_191 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "eventNames", False, True, True, True, False)
                                local_t2p_l10440_f0a247f8f1_191 = _roots.bind(_Cell(value_191))
                            finally:
                                _roots.heap.poll()
                            value_193 = _roots.keep(local_t2p_l10440_f0a247f8f1_191)
                            value_194 = _roots.keep(value_193)
                        value_195 = _Cell(value_194)
                        _roots.operands[-1].append(value_195)
                        with _roots.heap.scope_context:
                            try:
                                value_196 = Type_t2p_rt_node24_event_metadata_ts_JsEmitte_231a1b4ce8("EventEmitter.prototype", "kCapture", True, False, False, True, False)
                                local_t2p_l10441_59aad3ba4e_196 = _roots.bind(_Cell(value_196))
                            finally:
                                _roots.heap.poll()
                            value_198 = _roots.keep(local_t2p_l10441_59aad3ba4e_196)
                            value_199 = _roots.keep(value_198)
                        value_200 = _Cell(value_199)
                        _roots.operands[-1].append(value_200)
                        value_201 = _roots.keep(_Vector([value_5, value_10, value_15, value_20, value_25, value_30, value_35, value_40, value_45, value_50, value_55, value_60, value_65, value_70, value_75, value_80, value_85, value_90, value_95, value_100, value_105, value_110, value_115, value_120, value_125, value_130, value_135, value_140, value_145, value_150, value_155, value_160, value_165, value_170, value_175, value_180, value_185, value_190, value_195, value_200], 40))
                        local_t2p_l10442_fb253ba99b_201 = _roots.bind(_Cell(value_201))
                    value_203 = _roots.keep(local_t2p_l10442_fb253ba99b_201)
                    value_204 = _roots.keep(value_203)
                _roots.operands[0].append(value_204)
                return value_204
            with _roots.heap.statement_context:
                raise PortableFault(1, "t2p: control reached the end of a function that returns a value")
            return None
        except _Return as returned:
            return returned.value

def fn_t2p_rt_node24_event_metadata_ts_t2p_iner_13244c6794(state) -> None:
    "Generated function: fn_t2p_rt_node24_event_metadata_ts_t2p_iner_13244c6794"
    with state._heap.frame(state, ()) as _roots:
        try:
            return None
        except _Return as returned:
            return returned.value
