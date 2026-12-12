'use t2 static'
// Electron 44.7.0 running as Node 24.21.0, Function.prototype.toString.
export const nodeStructuredCloneText="function structuredClone(value, options) {\n  if (arguments.length === 0) {\n    throw new ERR_MISSING_ARGS('The value argument must be specified');\n  }\n\n  const idlOptions = webidl.converters.StructuredSerializeOptions(\n    options,\n    {\n      __proto__: null,\n      prefix: \"Failed to execute 'structuredClone'\",\n      context: 'Options',\n    },\n  );\n\n  const serializedData = nativeStructuredClone(value, idlOptions);\n  return serializedData;\n}"
