from pcc_node_runtime import posixNormalize
def main():
    from pcc_node_runtime._support import _Cell as LocalCell
    from pcc_js._support import _Cell as SharedCell
    assert LocalCell is SharedCell
    assert posixNormalize("a/../b/")=="b/"
    print("PCC_STANDARD_WHEEL_OK")
main()
