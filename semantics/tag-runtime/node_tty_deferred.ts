'use t2 static'

import { type JsValue, type JsNamespaceBinding, jsFault,
  jsObjectNew, jsObjectValue, objectPrototype, functionPrototype, jsObjectGlobal,
  jsFunctionGlobal, jsSourceHostFunction, jsNamespaceNew, jsGet } from './core.ts'
import { type JsNativeBinding } from './native_identity.ts'
import { type JsDeferredNativeObject,
  type JsDeferredNativeRegistry, jsDeferredNativeRegistry, jsDeferredNativeValue,
  jsPrepareNativeObservations, jsApplyNativeObservations } from './native_deferred.ts'
import { jsNodeTtyDefaultColors } from './node_tty.ts'

/** Input of the separately checked provider/facts profile. Source programs
 * cannot construct this artifact. It is not an import-spelling admission token.
 * tools/t2_node_tty_profile.cjs validates the exact native source, graph and
 * direct anchors before it produces this record. TAG linkage is not enabled. */
export interface JsNodeTtyDeferredProof {
  profile: string
  executableSha256: string
  ttySourceSha256: string
  colorSourceSha256: string
  graphSha256: string
  identities: number[]
  namespace: number
  commonjs: number
  writeStream: number
  writeStreamPrototype: number
  hasColors: number
  getColorDepth: number
  hasColorsPrototype: number
  getColorDepthPrototype: number
  objectPrototype: number
  functionPrototype: number
  objectConstructor: number
  functionConstructor: number
  objects: JsDeferredNativeObject[]
}

let moduleValue: JsValue = { kind: 'undefined' }
let namespaceValue: JsValue = { kind: 'undefined' }
let registeredGraph = ''
const registeredProof: JsNodeTtyDeferredProof[] = []

function observation(proof: JsNodeTtyDeferredProof, identity: number): JsDeferredNativeObject {
  for (let i = 0; i < proof.objects.length; i++) if (proof.objects[i].identity === identity) return proof.objects[i]
  jsFault('t2p: selected tty identity has no complete descriptor observation')
  return { identity, prototype: { kind: 'unobserved' }, extensible: false, properties: [], sourceText: '' }
}

function sameFunctionSource(value: JsValue, source: string): void {
  if (value.kind !== 'object' || value.value.internal.kind !== 'native_function'
    || source === '' || value.value.internal.sourceText !== source)
    jsFault('t2p: tty color body differs from its original source implementation binding')
}

function streamBody(self: JsValue, args: JsValue[]): JsValue {
  return jsFault('t2p: Node tty WriteStream body is unimplemented')
}

function namespaceBinding(registry: JsDeferredNativeRegistry, key: string, identity: number): JsNamespaceBinding {
  return { key, initialized: (): boolean => true,
    read: (): JsValue => jsDeferredNativeValue(registry, identity) }
}

/** Registration constructs only eight source-classified selected values (the
 * two color functions/prototypes already exist). Every other native reference
 * remains an ID behind a named descriptor/prototype boundary. The proved Node
 * source uses a literal CJS export, an ordinary function declaration and its
 * ordinary function prototype; typeof/shape alone would prove none of this. */
export function jsNodeTtyRegisterDeferred(proof: JsNodeTtyDeferredProof): JsValue {
  if (proof.profile !== 'node22-tty-deferred-v1'
    || proof.executableSha256 !== 'e6ec2c188d83d813f81f2de8aea084d74dce603ac1abedd0a30ad941b10087b2'
    || proof.ttySourceSha256 !== '9d05c1f3cbacb47623d49eeb09dd185cca4d80bcdfb4ed769fde90e0535ffe7b'
    || proof.colorSourceSha256 !== '7fd56dd588215eb1e70a29f66101aab58c979fc2f4e86a27ead83c93c142049a'
    || proof.graphSha256.length !== 64 || proof.objects.length !== 8)
    return jsFault('t2p: tty deferred profile lacks its pinned native source proof')
  if (moduleValue.kind !== 'undefined') {
    if (registeredGraph !== proof.graphSha256 || registeredProof[0] !== proof) return jsFault('t2p: tty module already belongs to a different native observation')
    return moduleValue
  }
  const roles = [proof.namespace, proof.commonjs, proof.writeStream, proof.writeStreamPrototype,
    proof.hasColors, proof.getColorDepth, proof.hasColorsPrototype, proof.getColorDepthPrototype,
    proof.objectPrototype, proof.functionPrototype, proof.objectConstructor, proof.functionConstructor]
  for (let i = 0; i < roles.length; i++) for (let j = 0; j < i; j++)
    if (roles[i] === roles[j]) return jsFault('t2p: tty selected roles collapse distinct native identities')
  for (let i = 0; i < proof.objects.length; i++) {
    if (proof.objects[i].identity !== roles[i]) return jsFault('t2p: tty selected observation role differs')
    if (proof.objects[i].prototype.kind === 'unobserved') return jsFault('t2p: tty selected prototype lacks observation')
  }
  const colors = jsNodeTtyDefaultColors()
  const hasColors = jsGet(colors, 'hasColors')
  const getColorDepth = jsGet(colors, 'getColorDepth')
  sameFunctionSource(hasColors, observation(proof, proof.hasColors).sourceText)
  sameFunctionSource(getColorDepth, observation(proof, proof.getColorDepth).sourceText)
  const hasPrototype = jsGet(hasColors, 'prototype')
  const depthPrototype = jsGet(getColorDepth, 'prototype')
  const commonjs = jsObjectNew()
  const write = jsSourceHostFunction('WriteStream', 1, streamBody, streamBody,
    observation(proof, proof.writeStream).sourceText)
  const writePrototype = jsObjectNew()
  const bindings: JsNativeBinding[] = [
    { identity: proof.commonjs, value: commonjs },
    { identity: proof.writeStream, value: write },
    { identity: proof.writeStreamPrototype, value: writePrototype },
    { identity: proof.hasColors, value: hasColors },
    { identity: proof.getColorDepth, value: getColorDepth },
    { identity: proof.hasColorsPrototype, value: hasPrototype },
    { identity: proof.getColorDepthPrototype, value: depthPrototype },
    { identity: proof.objectPrototype, value: jsObjectValue(objectPrototype) },
    { identity: proof.functionPrototype, value: jsObjectValue(functionPrototype) },
    { identity: proof.objectConstructor, value: jsObjectGlobal() },
    { identity: proof.functionConstructor, value: jsFunctionGlobal() }]
  const registry = jsDeferredNativeRegistry(proof.identities, bindings)
  const exports: JsNamespaceBinding[] = []
  const namespaceObservation = observation(proof, proof.namespace)
  for (let i = 0; i < namespaceObservation.properties.length; i++) {
    const property = namespaceObservation.properties[i]
    if (property.key.kind === 'string') {
      if (property.accessor || property.value.kind !== 'reference') return jsFault('t2p: tty namespace export requires a direct identity')
      exports.push(namespaceBinding(registry, property.key.value, property.value.identity))
    }
  }
  const namespace = jsNamespaceNew(exports)
  registry.bindings.push({ identity: proof.namespace, value: namespace })
  const observations: JsDeferredNativeObject[] = []
  // Namespace has its own checked exotic protocol; never install ordinary
  // string descriptors on it. Named exports capture original IDs, not CJS Gets.
  for (let i = 1; i < proof.objects.length; i++) observations.push(proof.objects[i])
  const installations = jsPrepareNativeObservations(registry, observations)
  // ALL validation/preparation precedes mutation of the shared color values.
  jsApplyNativeObservations(installations)
  for (let i = 0; i < bindings.length; i++) {
    const binding = bindings[i]
    if (binding.identity === proof.writeStream || binding.identity === proof.hasColors || binding.identity === proof.getColorDepth) {
      if (binding.value.kind === 'object') binding.value.value.constructBoundary = `Node tty native identity ${binding.identity}`
    }
  }
  registeredProof.push(proof)
  registeredGraph = proof.graphSha256
  namespaceValue = namespace
  moduleValue = commonjs
  return moduleValue
}

/** Canonical caches are shared by future proved bare/prefixed imports. This
 * function does not resolve specifiers or silently enable TAG native admission. */
export function jsNodeTtyDeferredModule(): JsValue {
  if (moduleValue.kind === 'undefined') return jsFault('t2p: Node tty deferred source profile is not registered')
  return moduleValue
}

export function jsNodeTtyDeferredNamespace(): JsValue {
  if (namespaceValue.kind === 'undefined') return jsFault('t2p: Node tty deferred source profile is not registered')
  return namespaceValue
}
