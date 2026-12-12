"""The installed composition uses one carrier and default context."""
import pcc_node_runtime as package
import pcc_js as owner
from pcc_node_runtime import _support as local_support
from pcc_js import _support as owner_support
assert local_support._Cell is owner_support._Cell
assert package._default_program.context is owner._default_program.context
assert owner.utf16Length('A😀Z') == 4
print('LINKED_PACKAGE_CONTEXT_OK')
