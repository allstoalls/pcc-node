# pcc-node

The public API implements six POSIX path operations on strings. It leaves the filesystem untouched. The repository is named pcc-node. Install pcc-node-runtime and use the pcc_node_runtime import to avoid a naming conflict with an unrelated package.

## Try it

Use Python 3.11 or later. Install the matching alpha release with
`python -m pip install pcc-node-runtime==0.1.0a0`.

```python
from pcc_node_runtime import posixNormalize

assert posixNormalize("a/../b/") == "b/"
```

## Runtime and tests

The `pcc_node_runtime.runtime` subpackage contains Python modules for the
[Harness welcome renderer](https://github.com/allstoalls/harness). They share
an execution context provided by `pcc_js.runtime`. The package pins compatible
versions where needed. To isolate applications, create separate `Program()`
instances and pass an explicit context to libraries that should share state.

The wheel includes generated Python, metadata and third-party notices.
Installation and execution require no TypeScript compiler. Source paths in the
debug maps use a logical `/sources/` prefix. This release covers a subset of
the upstream APIs. Native PCC execution has separate qualification requirements.

After installing the wheel, run these checks from the repository root.

```sh
python -I tests/test_direct_semantics.py
python -I tests/test_linked_context.py
```

## Source and license

The repository includes TypeScript source under `semantics/` and the
generated Python library. The scalar entry points and dependencies are
listed in `translation/composition.json`. The translation toolchain is
maintained separately. Building a wheel uses the checked-in Python files.
Both the wheel and the Python source distribution exclude TypeScript.

The 126 TypeScript files under `semantics/tag-runtime/` implement Node
behaviors such as filesystem operations, timers and event handling.
They are inputs to the translator and use host bindings supplied at
translation time. The welcome renderer uses a subset of those behaviors.
The source inventory and the installed Python API have different coverage.
See `pcc_node_runtime/runtime/_source_map.json` for the Python symbol map.

The project's own code is available under the MIT license. Third-party
components retain their original terms. Their notices travel with the
runtime under `runtime/licenses/`.
