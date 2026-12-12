'use t2 static'
// Inert native observations of Node 24.21's node:os (Electron 44.7.0 run as Node); no application code.
// homedir is getCheckedFunction(getHomeDirectory): hideStackFrames' wrappedFn over checkError.
export const nodeOsHomedirText="function wrappedFn(...args) {\n    try {\n      return ReflectApply(fn, this, args);\n    } catch (error) {\n      Error.stackTraceLimit && ErrorCaptureStackTrace(error, wrappedFn);\n      throw error;\n    }\n  }"
export const nodeOsHomedirCheckText="function checkError() {\n    const ctx = {};\n    const ret = fn(ctx);\n    if (ret === undefined) {\n      throw new ERR_SYSTEM_ERROR.HideStackFramesError(ctx);\n    }\n    return ret;\n  }"
export const nodeOsHomedirPrimitiveText="() => getHomeDirectory()"
export const nodeOsTypeText="() => type"
export const nodeOsTypePrimitiveText="() => getOSType()"
