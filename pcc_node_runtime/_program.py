# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _reference_identity, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding
from pcc_node_runtime import _values as _storage
from pcc_js._support import _Context, _default_context
from pcc_node_runtime.units import posix_path as unit_d9bb888dc43d
from pcc_js._program import _initialize as initialize_pcc_js
def _initialize_globals(state):
    pass

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_node_runtime" in state._packages: return
        if "pcc_node_runtime" in state._package_errors: raise state._package_errors["pcc_node_runtime"]
        initialize_pcc_js(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_node_runtime"] = error
            raise
        state._packages.add("pcc_node_runtime")

class Program:
    def __init__(self, context=None):
        self.context = _Context() if context is None else context
        if not isinstance(self.context, _Context): raise TypeError('incompatible execution context')
        _initialize(self.context)

    def close(self):
        self.context.close()

    def __enter__(self):
        self.context._require_open()
        return self

    def __exit__(self, *ignored):
        self.close()

    def call(self, name, *args):
        state = self.context
        with state._lock:
            state._require_open()
            if name == "posixBasename":
                if len(args) != 2: raise TypeError('direct function argument count')
                try:
                    value = unit_d9bb888dc43d.fn_pcc_node_semantics_posix_path_ts_posixBa_84f7642a27(state, _Cell(args[0]), _Cell(args[1]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "posixDirname":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_d9bb888dc43d.fn_pcc_node_semantics_posix_path_ts_posixDi_df32d30816(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "posixExtname":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_d9bb888dc43d.fn_pcc_node_semantics_posix_path_ts_posixEx_63eab7f275(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "posixIsAbsolute":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_d9bb888dc43d.fn_pcc_node_semantics_posix_path_ts_posixIs_5798740f39(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "posixNormalize":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_d9bb888dc43d.fn_pcc_node_semantics_posix_path_ts_posixNo_0450e7f737(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "posixResolvedPath":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_d9bb888dc43d.fn_pcc_node_semantics_posix_path_ts_posixRe_4b49cc0296(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            raise KeyError(name)

    def run(self):
        return None
