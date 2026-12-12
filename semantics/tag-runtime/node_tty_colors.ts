'use t2 static'

// Node 22.22.3 internal/tty color policy, expressed through the shared source
// value runtime. The builtin module supplies its actual process/os objects;
// this component does not invent environment or platform observations.
// Original algorithm: MIT License, Copyright (c) Sindre Sorhus
// <sindresorhus@gmail.com> (sindresorhus.com).
// Permission is hereby granted, free of charge, to any person obtaining a copy
// of this software and associated documentation files (the "Software"), to deal
// in the Software without restriction, including without limitation the rights
// to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
// copies of the Software, and to permit persons to whom the Software is
// furnished to do so, subject to the following conditions:
// The above copyright notice and this permission notice shall be included in
// all copies or substantial portions of the Software.
// THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
// IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
// FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
// AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
// LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
// OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN
// THE SOFTWARE.

import { type JsValue, type JsCall, jsUndefined, jsNumber, jsString, jsBoolean, jsArg,
  jsGet, jsDefine, jsObjectNew, jsIn, jsTruthy, jsTypeof, jsToString, jsToNumber,
  jsHasOwnProperty, jsStringLowerCaseBuiltin, jsStringSplitBuiltin, jsSourceHostFunction,
  defineData, jsCallMember, jsFault } from './core.ts'
import { jsRegExpNew, regExpExec } from './regexp.ts'
import { jsNodeValidateInteger } from './node_errors.ts'

// Exact original Node 22.22.3 wrapper text, observable via Function.toString.
const getColorDepthSource = "function getColorDepth(env = process.env) {\n  // Use level 0-3 to support the same levels as `chalk` does. This is done for\n  // consistency throughout the ecosystem.\n  if (env.FORCE_COLOR !== undefined) {\n    switch (env.FORCE_COLOR) {\n      case '':\n      case '1':\n      case 'true':\n        warnOnDeactivatedColors(env);\n        return COLORS_16;\n      case '2':\n        warnOnDeactivatedColors(env);\n        return COLORS_256;\n      case '3':\n        warnOnDeactivatedColors(env);\n        return COLORS_16m;\n      default:\n        return COLORS_2;\n    }\n  }\n\n  if (env.NODE_DISABLE_COLORS !== undefined ||\n      // See https://no-color.org/\n      env.NO_COLOR !== undefined ||\n      // The \"dumb\" special terminal, as defined by terminfo, doesn't support\n      // ANSI color control codes.\n      // See https://invisible-island.net/ncurses/terminfo.ti.html#toc-_Specials\n      env.TERM === 'dumb') {\n    return COLORS_2;\n  }\n\n  if (process.platform === 'win32') {\n    // Lazy load for startup performance.\n    if (OSRelease === undefined) {\n      const { release } = require('os');\n      OSRelease = StringPrototypeSplit(release(), '.', 3);\n    }\n    // Windows 10 build 10586 is the first Windows release that supports 256\n    // colors. Windows 10 build 14931 is the first release that supports\n    // 16m/TrueColor.\n    if (+OSRelease[0] >= 10) {\n      const build = +OSRelease[2];\n      if (build >= 14931)\n        return COLORS_16m;\n      if (build >= 10586)\n        return COLORS_256;\n    }\n\n    return COLORS_16;\n  }\n\n  if (env.TMUX) {\n    return COLORS_16m;\n  }\n\n  // Azure DevOps\n  if (hasOwn(env, 'TF_BUILD') && hasOwn(env, 'AGENT_NAME')) {\n    return COLORS_16;\n  }\n\n  if (hasOwn(env, 'CI')) {\n    for (const { 0: envName, 1: colors } of CI_ENVS_MAP) {\n      if (hasOwn(env, envName)) {\n        return colors;\n      }\n    }\n    if (env.CI_NAME === 'codeship') {\n      return COLORS_256;\n    }\n    return COLORS_2;\n  }\n\n  if ('TEAMCITY_VERSION' in env) {\n    return RegExpPrototypeExec(/^(9\\.(0*[1-9]\\d*)\\.|\\d{2,}\\.)/, env.TEAMCITY_VERSION) !== null ?\n      COLORS_16 : COLORS_2;\n  }\n\n  switch (env.TERM_PROGRAM) {\n    case 'iTerm.app':\n      if (!env.TERM_PROGRAM_VERSION ||\n        RegExpPrototypeExec(/^[0-2]\\./, env.TERM_PROGRAM_VERSION) !== null\n      ) {\n        return COLORS_256;\n      }\n      return COLORS_16m;\n    case 'HyperTerm':\n    case 'MacTerm':\n      return COLORS_16m;\n    case 'Apple_Terminal':\n      return COLORS_256;\n  }\n\n  if (env.COLORTERM === 'truecolor' || env.COLORTERM === '24bit') {\n    return COLORS_16m;\n  }\n\n  if (env.TERM) {\n    if (RegExpPrototypeExec(/truecolor/, env.TERM) !== null) {\n      return COLORS_16m;\n    }\n\n    if (RegExpPrototypeExec(/^xterm-256/, env.TERM) !== null) {\n      return COLORS_256;\n    }\n\n    const termEnv = StringPrototypeToLowerCase(env.TERM);\n\n    if (TERM_ENVS[termEnv]) {\n      return TERM_ENVS[termEnv];\n    }\n    if (ArrayPrototypeSome(TERM_ENVS_REG_EXP,\n                           (term) => RegExpPrototypeExec(term, termEnv) !== null)) {\n      return COLORS_16;\n    }\n  }\n  // Move 16 color COLORTERM below 16m and 256\n  if (env.COLORTERM) {\n    return COLORS_16;\n  }\n  return COLORS_2;\n}"
const hasColorsSource = "function hasColors(count, env) {\n  if (env === undefined &&\n      (count === undefined || (typeof count === 'object' && count !== null))) {\n    env = count;\n    count = 16;\n  } else {\n    validateInteger(count, 'count', 2);\n  }\n\n  return count <= 2 ** getColorDepth(env);\n}"

interface ColorState {
  process: () => JsValue
  os: () => JsValue
  warned: boolean
  release: JsValue
  terminals: JsValue
}

function ordinary(name: string, arity: number, call: JsCall): JsValue {
  const value = jsSourceHostFunction(name, arity, call, call, name === 'getColorDepth' ? getColorDepthSource : hasColorsSource)
  const prototype = jsObjectNew()
  if (value.kind !== 'object' || prototype.kind !== 'object') return jsFault('t2p: missing Node color function')
  defineData(value.value, 'prototype', prototype, false, true, false)
  defineData(prototype.value, 'constructor', value, false, true, true)
  return value
}

function equalText(value: JsValue, text: string): boolean {
  return value.kind === 'string' && value.value === text
}

function matches(pattern: string, value: JsValue): boolean {
  // RegExpPrototypeExec, not a lookup of the public exec/test methods.
  const expression = jsRegExpNew(pattern, '')
  return regExpExec(expression, jsToString(value)).kind !== 'null'
}

function warnOnDeactivatedColors(state: ColorState, env: JsValue): void {
  if (state.warned) return
  let name = ''
  if (jsGet(env, 'NODE_DISABLE_COLORS').kind !== 'undefined') name = 'NODE_DISABLE_COLORS'
  if (jsGet(env, 'NO_COLOR').kind !== 'undefined') {
    if (name !== '') name += "' and '"
    name += 'NO_COLOR'
  }
  if (name !== '') {
    const process = state.process()
    jsCallMember(jsGet(process, 'emitWarning'), process, 'emitWarning', [jsString(`The '${name}' env is ignored due to the 'FORCE_COLOR' env being set.`), jsString('Warning')])
    // A throwing or reentrant public emitWarning observes the old flag.
    state.warned = true
  }
}

function depth(state: ColorState, argument: JsValue): JsValue {
  const env = argument.kind === 'undefined' ? jsGet(state.process(), 'env') : argument
  if (jsGet(env, 'FORCE_COLOR').kind !== 'undefined') {
    const force = jsGet(env, 'FORCE_COLOR')
    if (equalText(force, '') || equalText(force, '1') || equalText(force, 'true')) {
      warnOnDeactivatedColors(state, env)
      return jsNumber(4)
    }
    if (equalText(force, '2')) { warnOnDeactivatedColors(state, env); return jsNumber(8) }
    if (equalText(force, '3')) { warnOnDeactivatedColors(state, env); return jsNumber(24) }
    return jsNumber(1)
  }
  if (jsGet(env, 'NODE_DISABLE_COLORS').kind !== 'undefined' ||
      jsGet(env, 'NO_COLOR').kind !== 'undefined' || equalText(jsGet(env, 'TERM'), 'dumb')) return jsNumber(1)
  if (equalText(jsGet(state.process(), 'platform'), 'win32')) {
    if (state.release.kind === 'undefined') {
      const os = state.os()
      // The original destructured release function receives undefined this.
      const release = jsGet(os, 'release')
      const version = jsCallMember(release, jsUndefined(), 'release', [])
      state.release = jsStringSplitBuiltin(version, jsString('.'), jsNumber(3))
    }
    if (jsToNumber(jsGet(state.release, '0')) >= 10) {
      const build = jsToNumber(jsGet(state.release, '2'))
      if (build >= 14931) return jsNumber(24)
      if (build >= 10586) return jsNumber(8)
    }
    return jsNumber(4)
  }
  if (jsTruthy(jsGet(env, 'TMUX'))) return jsNumber(24)
  if (jsHasOwnProperty(env, 'TF_BUILD') && jsHasOwnProperty(env, 'AGENT_NAME')) return jsNumber(4)
  if (jsHasOwnProperty(env, 'CI')) {
    const names: string[] = ['APPVEYOR', 'BUILDKITE', 'CIRCLECI', 'DRONE', 'GITEA_ACTIONS', 'GITHUB_ACTIONS', 'GITLAB_CI', 'TRAVIS']
    const colors: number[] = [8, 8, 24, 8, 24, 24, 8, 8]
    for (let i = 0; i < names.length; i++) if (jsHasOwnProperty(env, names[i])) return jsNumber(colors[i])
    return jsNumber(equalText(jsGet(env, 'CI_NAME'), 'codeship') ? 8 : 1)
  }
  if (jsIn(env, jsString('TEAMCITY_VERSION'))) return jsNumber(matches('^(9\\.(0*[1-9]\\d*)\\.|\\d{2,}\\.)', jsGet(env, 'TEAMCITY_VERSION')) ? 4 : 1)
  const program = jsGet(env, 'TERM_PROGRAM')
  if (equalText(program, 'iTerm.app')) {
    if (!jsTruthy(jsGet(env, 'TERM_PROGRAM_VERSION')) || matches('^[0-2]\\.', jsGet(env, 'TERM_PROGRAM_VERSION'))) return jsNumber(8)
    return jsNumber(24)
  }
  if (equalText(program, 'HyperTerm') || equalText(program, 'MacTerm')) return jsNumber(24)
  if (equalText(program, 'Apple_Terminal')) return jsNumber(8)
  if (equalText(jsGet(env, 'COLORTERM'), 'truecolor') || equalText(jsGet(env, 'COLORTERM'), '24bit')) return jsNumber(24)
  if (jsTruthy(jsGet(env, 'TERM'))) {
    if (matches('truecolor', jsGet(env, 'TERM'))) return jsNumber(24)
    if (matches('^xterm-256', jsGet(env, 'TERM'))) return jsNumber(8)
    const term = jsStringLowerCaseBuiltin(jsGet(env, 'TERM'))
    const key = jsToString(term)
    if (jsTruthy(jsGet(state.terminals, key))) return jsGet(state.terminals, key)
    const patterns: string[] = ['ansi', 'color', 'linux', 'direct', '^con[0-9]*x[0-9]', '^rxvt', '^screen', '^xterm', '^vt100', '^vt220']
    for (let i = 0; i < patterns.length; i++) if (matches(patterns[i], term)) return jsNumber(4)
  }
  if (jsTruthy(jsGet(env, 'COLORTERM'))) return jsNumber(4)
  return jsNumber(1)
}

function colorPower(value: JsValue): number {
  // All original table entries are integral powers of two. Prototype lookup
  // may expose a different source value; preserve its numeric conversion.
  const exponent = jsToNumber(value)
  if (exponent !== exponent) return exponent
  if (exponent >= 1024) return 1 / 0
  if (exponent <= -1075) return 0
  if (exponent % 1 !== 0) {
    jsFault('t2p: fractional Node color depth requires shared floating exponentiation')
    return 0
  }
  let result = 1
  if (exponent >= 0) for (let i = 0; i < exponent; i++) result *= 2
  else for (let i = 0; i > exponent; i--) result /= 2
  return result
}

/** One internal/tty instance: public ordinary functions share warned and the
 * lazy OS release cache. Source builtin registration owns this instance. */
export function jsNodeTtyColors(process: () => JsValue, os: () => JsValue): JsValue {
  const terminals = jsObjectNew()
  // Some entries came from dircolors. Copyright (C) 1996-2016 Free Software
  // Foundation, Inc. Copying and distribution of this file, with or without
  // modification, are permitted provided the copyright notice and this
  // notice are preserved.
  const names: string[] = ['eterm', 'cons25', 'console', 'cygwin', 'dtterm', 'gnome', 'hurd', 'jfbterm', 'konsole', 'kterm', 'mlterm', 'mosh', 'putty', 'st', 'rxvt-unicode-24bit', 'terminator', 'xterm-kitty']
  const colors: number[] = [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 24, 4, 4, 24, 24, 24]
  for (let i = 0; i < names.length; i++) jsDefine(terminals, names[i], jsNumber(colors[i]))
  const state: ColorState = { process, os, warned: false, release: jsUndefined(), terminals }
  const out = jsObjectNew()
  jsDefine(out, 'getColorDepth', ordinary('getColorDepth', 0, (self: JsValue, args: JsValue[]): JsValue => depth(state, jsArg(args, 0))))
  jsDefine(out, 'hasColors', ordinary('hasColors', 2, (self: JsValue, args: JsValue[]): JsValue => {
    let count = jsArg(args, 0)
    let env = jsArg(args, 1)
    if (env.kind === 'undefined' && (count.kind === 'undefined' || (jsTypeof(count) === 'object' && count.kind !== 'null'))) {
      env = count
      count = jsNumber(16)
    } else jsNodeValidateInteger(count, 'count', 2, 9007199254740991)
    const colors = colorPower(depth(state, env))
    return jsBoolean(jsToNumber(count) <= colors)
  }))
  return out
}
