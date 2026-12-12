'use t2 static'

import { type JsValue } from './core.ts'
import { jsNodeProcess } from './node_process.ts'
import { jsNodeOs } from './node_os.ts'
import { jsNodeTtyColors } from './node_tty_colors.ts'

let colors: JsValue = { kind: 'undefined' }

/** The single internal/tty color-policy instance for this source realm.
 * The future proved tty registrar installs these exact method values on its
 * canonical WriteStream.prototype. This is not the public tty module object.
 * os is acquired lazily by the existing policy's first Windows release path;
 * process.env/platform/emitWarning remain live reads on the real source process.
 * Unimplemented process warnings and stream/device APIs still fault. */
export function jsNodeTtyDefaultColors(): JsValue {
  if (colors.kind === 'undefined') colors = jsNodeTtyColors(jsNodeProcess, jsNodeOs)
  return colors
}
