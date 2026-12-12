'use t2 static'
// Inert native callable and errno observations; no application code.
export const nodeRmText="async function rm(path, options) {\n  path = getValidatedPath(path);\n  options = await validateRmOptionsPromise(path, options, false);\n  return lazyRimRaf()(path, options);\n}"
export const nodeRmDirectoryErrno=21
