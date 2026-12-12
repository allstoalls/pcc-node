# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_node_runtime.runtime._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_node_runtime.runtime import _values as _storage
from pcc_js.runtime._support import _Context, _default_context
from pcc_node_runtime.runtime.units.runtime_source import dom_exception_c6b6c2cec5 as unit_096bfca08fbb
from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_6 as unit_096e290c9461
from pcc_node_runtime.runtime.units.runtime_source import console_f4ef688322 as unit_0f4a46721635
from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_80a8d06d19 as unit_14470ab0363c
from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_a as unit_185e9c8d77cf
from pcc_node_runtime.runtime.units.runtime_source import node_fs_observe_metadata_a0c81c114b as unit_1a29f43084bd
from pcc_node_runtime.runtime.units.runtime_source import commonjs_esm_30b3ad5308 as unit_1c928faf94e1
from pcc_node_runtime.runtime.units.runtime_source import node_timers_metadata_37494edc89 as unit_201b5cbcfa51
from pcc_node_runtime.runtime.units.runtime_source import node_mkdir_metadata_b6da5da600 as unit_258601f4c19b
from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_3 as unit_2c36b8fe5c96
from pcc_node_runtime.runtime.units.runtime_source import node_child_tasks_575ab070fe as unit_3003be1928d5
from pcc_node_runtime.runtime.units.runtime_source import import_node_ace490778a as unit_38d1973faafe
from pcc_node_runtime.runtime.units.runtime_source import node_rm_metadata_d64216be16 as unit_38d48aa66776
from pcc_node_runtime.runtime.units.runtime_source import node_path_metadata_c42f35b660 as unit_4064865d87da
from pcc_node_runtime.runtime.units.runtime_source import node_tasks_e5eba7bcc1 as unit_40e26e1aaafd
from pcc_node_runtime.runtime.units.runtime_source import node_fileapi_metadata_28f5c047c5 as unit_4128d6039985
from pcc_node_runtime.runtime.units.runtime_source import node_rename_metadata_cdb1f820db as unit_4140921543a1
from pcc_node_runtime.runtime.units.runtime_source import node_fs_stats_metadata_c20f4c4aeb as unit_44155e0f5133
from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_4 as unit_444c7d4cf45a
from pcc_node_runtime.runtime.units.runtime_source import node_rm_2e30c2922d as unit_44b38b5183ab
from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_f as unit_486070e8a68f
from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_3 as unit_49f9072a3d15
from pcc_node_runtime.runtime.units.runtime_source import node_fs_stats_5a9926b478 as unit_4f3e60b91c08
from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_9 as unit_5beee6dedeb2
from pcc_node_runtime.runtime.units.runtime_source import node_fs_append_metadata_501b35bf14 as unit_61740b3cc901
from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_5 as unit_6a3c49a34b26
from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_tasks_f2ec4899b8 as unit_6b7758a62fb4
from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_f as unit_6cb9d543971e
from pcc_node_runtime.runtime.units.runtime_source import node_session_f4c2cc06d6 as unit_6f99ff2b8ed8
from pcc_node_runtime.runtime.units.runtime_source import node_fs_constants_metadata_4276c3269e as unit_7b64de4abed1
from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_1 as unit_85937ab24578
from pcc_node_runtime.runtime.units.runtime_source import node_fs_sync_820cbae931 as unit_872ba09b85dd
from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_8 as unit_8927ce87390f
from pcc_node_runtime.runtime.units.runtime_source import node_realpath_459e418249 as unit_8ab35e16a526
from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_e as unit_97bdf51e12f3
from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_c as unit_a0fc78906119
from pcc_node_runtime.runtime.units.runtime_source import event_target_249e26df3a as unit_a298ed1acb5f
from pcc_node_runtime.runtime.units.runtime_source import node_timers_1c3a539749 as unit_a3368f93cc37
from pcc_node_runtime.runtime.units.public_source import posix_path_166cf4811f as unit_a37178fe3610
from pcc_node_runtime.runtime.units.runtime_source import node_os_a549db95c3 as unit_a7f968ac3c00
from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_2 as unit_a8e4c996daa3
from pcc_node_runtime.runtime.units.runtime_source import node_performance_1871400775 as unit_a8ed0ec34860
from pcc_node_runtime.runtime.units.runtime_source import node_fs_sync_metadata_aab6bb9ff4 as unit_ad166812bac0
from pcc_node_runtime.runtime.units.runtime_source import node_errors_e6b6096a33 as unit_b469c5e5fcf3
from pcc_node_runtime.runtime.units.runtime_source import node_tty_4b99e9589b as unit_b5f6d84dcf7e
from pcc_node_runtime.runtime.units.runtime_source import node_timers_promises_a4df475cba as unit_bb4a4d0a2641
from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_be1e21d1ef0d
from pcc_node_runtime.runtime.units.runtime_source import node_filesystem_metadata_6bc1da8b8e as unit_bfd4cc96ab69
from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_9 as unit_c5b759cbee62
from pcc_node_runtime.runtime.units.runtime_source import node_path_b18b561cee as unit_c81cdb2f98dd
from pcc_node_runtime.runtime.units.runtime_source.node_events_7ce8bac5f3.functions import part_f as unit_cd8d29bd7b3f
from pcc_node_runtime.runtime.units.runtime_source import node_rename_f971f75d42 as unit_d6b4aabc186f
from pcc_node_runtime.runtime.units.runtime_source import bundler_esm_b39d427346 as unit_dc27a9ed85a5
from pcc_node_runtime.runtime.units.runtime_source import node_ticks_205d504076 as unit_e17f2f9c3af6
from pcc_node_runtime.runtime.units.runtime_source import node_tty_deferred_c200b9c20f as unit_e31e2a4966d0
from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_0 as unit_e68cf73bed47
from pcc_node_runtime.runtime.units.runtime_source import node_mkdir_351712caea as unit_e92b6b7da90d
from pcc_node_runtime.runtime.units.runtime_source.event_values_aeb48106d1.functions import part_4 as unit_ea26b4595e7f
from pcc_node_runtime.runtime.units.runtime_source.port_objects_7185edf7a0.functions import part_7 as unit_ecda88bc8b37
from pcc_node_runtime.runtime.units.runtime_source import node_tty_colors_441a862e85 as unit_f1dcc79a71db
from pcc_node_runtime.runtime.units.runtime_source import node_process_b9b1ec8d20 as unit_f65b274fe43f
from pcc_node_runtime.runtime.units.runtime_source import commonjs_843e2d6de5 as unit_fd4c3d38e002
from pcc_js.runtime._program import _initialize as initialize_pcc_js
def _initialize_globals(state):
    with state._heap.frame(state, ()) as _roots:
        pass
        value_1 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4 = _Cell(value_1, True)
        state._global_roots.append(state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4)
        value_2 = _roots.keep(None)
        state.global_t2p_rt_node_errors_ts_prototypes_649____5d76db7935 = _Cell(value_2, True)
        state._global_roots.append(state.global_t2p_rt_node_errors_ts_prototypes_649____5d76db7935)
        value_3 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_errors_ts_systemErrorPrototy_4bc5330f83 = _Cell(value_3, True)
        state._global_roots.append(state.global_t2p_rt_node_errors_ts_systemErrorPrototy_4bc5330f83)
        value_4 = _roots.keep(None)
        state.global_t2p_rt_node_errors_ts_systemErrorKeys_68_da29a67cdc = _Cell(value_4, True)
        state._global_roots.append(state.global_t2p_rt_node_errors_ts_systemErrorKeys_68_da29a67cdc)
        value_5 = _roots.keep(None)
        state.global_t2p_rt_node_process_ts_state_1171____8c584727c4 = _Cell(value_5, True)
        state._global_roots.append(state.global_t2p_rt_node_process_ts_state_1171____8c584727c4)
        value_6 = _roots.keep(None)
        state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c = _Cell(value_6, True)
        state._global_roots.append(state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c)
        value_7 = _roots.keep(0.0)
        state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377 = _Cell(value_7, True)
        state._global_roots.append(state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377)
        value_8 = _roots.keep(False)
        state.global_t2p_rt_node_ticks_ts_running_311____aff500215d = _Cell(value_8, True)
        state._global_roots.append(state.global_t2p_rt_node_ticks_ts_running_311____aff500215d)
        value_9 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_events_ts_nativePassiveKey_9_d1a60dd720 = _Cell(value_9, True)
        state._global_roots.append(state.global_t2p_rt_node_events_ts_nativePassiveKey_9_d1a60dd720)
        value_10 = _roots.keep(None)
        state.global_t2p_rt_node_events_ts_events_2557____a4d3817152 = _Cell(value_10, True)
        state._global_roots.append(state.global_t2p_rt_node_events_ts_events_2557____a4d3817152)
        value_11 = _roots.keep(None)
        state.global_t2p_rt_event_values_ts_views_1988____b23d2a1022 = _Cell(value_11, True)
        state._global_roots.append(state.global_t2p_rt_event_values_ts_views_1988____b23d2a1022)
        value_12 = _roots.keep(None)
        state.global_t2p_rt_event_values_ts_symbolValues_2045_7111d644ce = _Cell(value_12, True)
        state._global_roots.append(state.global_t2p_rt_event_values_ts_symbolValues_2045_7111d644ce)
        value_13 = _roots.keep(None)
        state.global_t2p_rt_event_values_ts_symbolDescription_50a08b2517 = _Cell(value_13, True)
        state._global_roots.append(state.global_t2p_rt_event_values_ts_symbolDescription_50a08b2517)
        value_14 = _roots.keep(None)
        state.global_t2p_rt_event_values_ts_t2p_top_2122_done_2813ad81de = _Cell(value_14, True)
        state._global_roots.append(state.global_t2p_rt_event_values_ts_t2p_top_2122_done_2813ad81de)
        value_15 = _roots.keep(_storage._zero_a23f0f416c0c47())
        state.global_t2p_rt_event_values_ts_slots_2808____6ddfb193dd = _Cell(value_15, True)
        state._global_roots.append(state.global_t2p_rt_event_values_ts_slots_2808____6ddfb193dd)
        value_16 = _roots.keep(None)
        state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f = _Cell(value_16, True)
        state._global_roots.append(state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f)
        value_17 = _roots.keep(None)
        state.global_t2p_rt_event_values_ts_customPrototype_3_d37f40539e = _Cell(value_17, True)
        state._global_roots.append(state.global_t2p_rt_event_values_ts_customPrototype_3_d37f40539e)
        value_18 = _roots.keep(None)
        state.global_t2p_rt_event_values_ts_messagePrototype__12f112e264 = _Cell(value_18, True)
        state._global_roots.append(state.global_t2p_rt_event_values_ts_messagePrototype__12f112e264)
        value_19 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_event_values_ts_eventConstructor__21ab92bf53 = _Cell(value_19, True)
        state._global_roots.append(state.global_t2p_rt_event_values_ts_eventConstructor__21ab92bf53)
        value_20 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_event_values_ts_customConstructor_979d825701 = _Cell(value_20, True)
        state._global_roots.append(state.global_t2p_rt_event_values_ts_customConstructor_979d825701)
        value_21 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_event_values_ts_messageConstructo_f5be086b71 = _Cell(value_21, True)
        state._global_roots.append(state.global_t2p_rt_event_values_ts_messageConstructo_f5be086b71)
        value_22 = _roots.keep(False)
        state.global_t2p_rt_event_values_ts_installed_3468____02c414a9a3 = _Cell(value_22, True)
        state._global_roots.append(state.global_t2p_rt_event_values_ts_installed_3468____02c414a9a3)
        value_23 = _roots.keep(None)
        state.global_t2p_rt_event_values_ts_emptyView_3763____a84a109566 = _Cell(value_23, True)
        state._global_roots.append(state.global_t2p_rt_event_values_ts_emptyView_3763____a84a109566)
        value_24 = _roots.keep(None)
        state.global_t2p_rt_dom_exception_ts_states_1059____846c2a5a9e = _Cell(value_24, True)
        state._global_roots.append(state.global_t2p_rt_dom_exception_ts_states_1059____846c2a5a9e)
        value_25 = _roots.keep(None)
        state.global_t2p_rt_dom_exception_ts_empty_1113____eea4fdc38b = _Cell(value_25, True)
        state._global_roots.append(state.global_t2p_rt_dom_exception_ts_empty_1113____eea4fdc38b)
        value_26 = _roots.keep(None)
        state.global_t2p_rt_dom_exception_ts_prototype_1155___67c7da2c8a = _Cell(value_26, True)
        state._global_roots.append(state.global_t2p_rt_dom_exception_ts_prototype_1155___67c7da2c8a)
        value_27 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_dom_exception_ts_constructor_1228_301a9ea527 = _Cell(value_27, True)
        state._global_roots.append(state.global_t2p_rt_dom_exception_ts_constructor_1228_301a9ea527)
        value_28 = _roots.keep(None)
        state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a = _Cell(value_28, True)
        state._global_roots.append(state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a)
        value_29 = _roots.keep(None)
        state.global_t2p_rt_node_tasks_ts_closing_1350____f31272ade8 = _Cell(value_29, True)
        state._global_roots.append(state.global_t2p_rt_node_tasks_ts_closing_1350____f31272ade8)
        value_30 = _roots.keep(None)
        state.global_t2p_rt_node_tasks_ts_closingBatch_1380___f0484c4c88 = _Cell(value_30, True)
        state._global_roots.append(state.global_t2p_rt_node_tasks_ts_closingBatch_1380___f0484c4c88)
        value_31 = _roots.keep(0.0)
        state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5 = _Cell(value_31, True)
        state._global_roots.append(state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5)
        value_32 = _roots.keep(0.0)
        state.global_t2p_rt_node_tasks_ts_activeClosing_1437__f7a37783b8 = _Cell(value_32, True)
        state._global_roots.append(state.global_t2p_rt_node_tasks_ts_activeClosing_1437__f7a37783b8)
        value_33 = _roots.keep(_storage._zero_7f7f39e5c9509e())
        state.global_t2p_rt_node_tasks_ts_activeCloseTask_145_bc0104f519 = _Cell(value_33, True)
        state._global_roots.append(state.global_t2p_rt_node_tasks_ts_activeCloseTask_145_bc0104f519)
        value_34 = _roots.keep(False)
        state.global_t2p_rt_node_tasks_ts_running_1510____6658dc486e = _Cell(value_34, True)
        state._global_roots.append(state.global_t2p_rt_node_tasks_ts_running_1510____6658dc486e)
        value_35 = _roots.keep(None)
        state.global_t2p_rt_event_target_ts_targets_1623____58b6f1771f = _Cell(value_35, True)
        state._global_roots.append(state.global_t2p_rt_event_target_ts_targets_1623____58b6f1771f)
        value_36 = _roots.keep(None)
        state.global_t2p_rt_event_target_ts_emptyTarget_1685__33e6aea2a9 = _Cell(value_36, True)
        state._global_roots.append(state.global_t2p_rt_event_target_ts_emptyTarget_1685__33e6aea2a9)
        value_37 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_event_target_ts_emptyOptions_1733_268177ac6b = _Cell(value_37, True)
        state._global_roots.append(state.global_t2p_rt_event_target_ts_emptyOptions_1733_268177ac6b)
        value_38 = _roots.keep(None)
        state.global_t2p_rt_event_target_ts_targetPrototype_1_1533694110 = _Cell(value_38, True)
        state._global_roots.append(state.global_t2p_rt_event_target_ts_targetPrototype_1_1533694110)
        value_39 = _roots.keep(None)
        state.global_t2p_rt_event_target_ts_nodePrototype_189_b6f24438f9 = _Cell(value_39, True)
        state._global_roots.append(state.global_t2p_rt_event_target_ts_nodePrototype_189_b6f24438f9)
        value_40 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_event_target_ts_targetConstructor_6dbf6bcbc0 = _Cell(value_40, True)
        state._global_roots.append(state.global_t2p_rt_event_target_ts_targetConstructor_6dbf6bcbc0)
        value_41 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_event_target_ts_nodeConstructor_2_f476aa9656 = _Cell(value_41, True)
        state._global_roots.append(state.global_t2p_rt_event_target_ts_nodeConstructor_2_f476aa9656)
        value_42 = _roots.keep(False)
        state.global_t2p_rt_event_target_ts_installed_2066____0c42e6ff7a = _Cell(value_42, True)
        state._global_roots.append(state.global_t2p_rt_event_target_ts_installed_2066____0c42e6ff7a)
        value_43 = _roots.keep(None)
        state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178 = _Cell(value_43, True)
        state._global_roots.append(state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178)
        value_44 = _roots.keep(False)
        state.global_t2p_rt_node_filesystem_tasks_ts_configur_7f8224bc30 = _Cell(value_44, True)
        state._global_roots.append(state.global_t2p_rt_node_filesystem_tasks_ts_configur_7f8224bc30)
        value_45 = _roots.keep(False)
        state.global_t2p_rt_node_filesystem_tasks_ts_retired__4c01753528 = _Cell(value_45, True)
        state._global_roots.append(state.global_t2p_rt_node_filesystem_tasks_ts_retired__4c01753528)
        value_46 = _roots.keep(None)
        state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642 = _Cell(value_46, True)
        state._global_roots.append(state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642)
        value_47 = _roots.keep(0.0)
        state.global_t2p_rt_node_timers_ts_nextListId_871____cbba4994a6 = _Cell(value_47, True)
        state._global_roots.append(state.global_t2p_rt_node_timers_ts_nextListId_871____cbba4994a6)
        value_48 = _roots.keep(0.0)
        state.global_t2p_rt_node_timers_ts_referencedCount_89_1d72f24cc8 = _Cell(value_48, True)
        state._global_roots.append(state.global_t2p_rt_node_timers_ts_referencedCount_89_1d72f24cc8)
        value_49 = _roots.keep(0.0)
        state.global_t2p_rt_node_timers_ts_loopNow_914____5e19bef670 = _Cell(value_49, True)
        state._global_roots.append(state.global_t2p_rt_node_timers_ts_loopNow_914____5e19bef670)
        value_50 = _roots.keep(False)
        state.global_t2p_rt_node_timers_ts_updated_930____57d7c41315 = _Cell(value_50, True)
        state._global_roots.append(state.global_t2p_rt_node_timers_ts_updated_930____57d7c41315)
        value_51 = _roots.keep(False)
        state.global_t2p_rt_node_timers_ts_retired_950____514437aec8 = _Cell(value_51, True)
        state._global_roots.append(state.global_t2p_rt_node_timers_ts_retired_950____514437aec8)
        value_52 = _roots.keep(None)
        state.global_t2p_rt_node_child_tasks_ts_owned_644____9715bde504 = _Cell(value_52, True)
        state._global_roots.append(state.global_t2p_rt_node_child_tasks_ts_owned_644____9715bde504)
        value_53 = _roots.keep(False)
        state.global_t2p_rt_node_session_ts_installed_845____9265bd119b = _Cell(value_53, True)
        state._global_roots.append(state.global_t2p_rt_node_session_ts_installed_845____9265bd119b)
        value_54 = _roots.keep(False)
        state.global_t2p_rt_node_session_ts_running_867____27d83f4870 = _Cell(value_54, True)
        state._global_roots.append(state.global_t2p_rt_node_session_ts_running_867____27d83f4870)
        value_55 = _roots.keep(False)
        state.global_t2p_rt_node_session_ts_retired_887____af19988d7c = _Cell(value_55, True)
        state._global_roots.append(state.global_t2p_rt_node_session_ts_retired_887____af19988d7c)
        value_56 = _roots.keep(None)
        state.global_t2p_rt_port_objects_ts_ports_1951____19c1882aaf = _Cell(value_56, True)
        state._global_roots.append(state.global_t2p_rt_port_objects_ts_ports_1951____19c1882aaf)
        value_57 = _roots.keep(None)
        state.global_t2p_rt_port_objects_ts_noPorts_2012____608c1f5d63 = _Cell(value_57, True)
        state._global_roots.append(state.global_t2p_rt_port_objects_ts_noPorts_2012____608c1f5d63)
        value_58 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_port_objects_ts_originalCreateEve_e686e34e2e = _Cell(value_58, True)
        state._global_roots.append(state.global_t2p_rt_port_objects_ts_originalCreateEve_e686e34e2e)
        value_59 = _roots.keep(None)
        state.global_t2p_rt_port_objects_ts_portPrototype_216_3fc349ae17 = _Cell(value_59, True)
        state._global_roots.append(state.global_t2p_rt_port_objects_ts_portPrototype_216_3fc349ae17)
        value_60 = _roots.keep(None)
        state.global_t2p_rt_port_objects_ts_channelPrototype__d9338020b6 = _Cell(value_60, True)
        state._global_roots.append(state.global_t2p_rt_port_objects_ts_channelPrototype__d9338020b6)
        value_61 = _roots.keep(None)
        state.global_t2p_rt_port_objects_ts_closePrototype_23_ed8516c8f4 = _Cell(value_61, True)
        state._global_roots.append(state.global_t2p_rt_port_objects_ts_closePrototype_23_ed8516c8f4)
        value_62 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_port_objects_ts_portConstructor_2_f69504f859 = _Cell(value_62, True)
        state._global_roots.append(state.global_t2p_rt_port_objects_ts_portConstructor_2_f69504f859)
        value_63 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_port_objects_ts_channelConstructo_474e4dcd7e = _Cell(value_63, True)
        state._global_roots.append(state.global_t2p_rt_port_objects_ts_channelConstructo_474e4dcd7e)
        value_64 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_port_objects_ts_closeConstructor__e532cf447b = _Cell(value_64, True)
        state._global_roots.append(state.global_t2p_rt_port_objects_ts_closeConstructor__e532cf447b)
        value_65 = _roots.keep(0.0)
        state.global_t2p_rt_port_objects_ts_outstanding_2550__9a43631abb = _Cell(value_65, True)
        state._global_roots.append(state.global_t2p_rt_port_objects_ts_outstanding_2550__9a43631abb)
        value_66 = _roots.keep(False)
        state.global_t2p_rt_port_objects_ts_installed_2568____1cee24c2a8 = _Cell(value_66, True)
        state._global_roots.append(state.global_t2p_rt_port_objects_ts_installed_2568____1cee24c2a8)
        value_67 = _roots.keep(None)
        state.global_t2p_rt_node_performance_ts_symbols_936___217ded3aac = _Cell(value_67, True)
        state._global_roots.append(state.global_t2p_rt_node_performance_ts_symbols_936___217ded3aac)
        value_68 = _roots.keep(None)
        state.global_t2p_rt_node_performance_ts_definitions_9_dabc298c84 = _Cell(value_68, True)
        state._global_roots.append(state.global_t2p_rt_node_performance_ts_definitions_9_dabc298c84)
        value_69 = _roots.keep(None)
        state.global_t2p_rt_node_performance_ts_t2p_top_1002__474979eb8e = _Cell(value_69, True)
        state._global_roots.append(state.global_t2p_rt_node_performance_ts_t2p_top_1002__474979eb8e)
        value_70 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_performance_ts_brandKey_1426_649d0715a0 = _Cell(value_70, True)
        state._global_roots.append(state.global_t2p_rt_node_performance_ts_brandKey_1426_649d0715a0)
        value_71 = _roots.keep(None)
        state.global_t2p_rt_node_performance_ts_prototype_147_ab2fcecafe = _Cell(value_71, True)
        state._global_roots.append(state.global_t2p_rt_node_performance_ts_prototype_147_ab2fcecafe)
        value_72 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_performance_ts_constructor_1_16874e44d9 = _Cell(value_72, True)
        state._global_roots.append(state.global_t2p_rt_node_performance_ts_constructor_1_16874e44d9)
        value_73 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_performance_ts_performanceVa_81c193ab81 = _Cell(value_73, True)
        state._global_roots.append(state.global_t2p_rt_node_performance_ts_performanceVa_81c193ab81)
        value_74 = _roots.keep(False)
        state.global_t2p_rt_node_performance_ts_installed_163_dce61ab361 = _Cell(value_74, True)
        state._global_roots.append(state.global_t2p_rt_node_performance_ts_installed_163_dce61ab361)
        value_75 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_globals_ts_globalValue_1773____162534d21d = _Cell(value_75, True)
        state._global_roots.append(state.global_t2p_rt_globals_ts_globalValue_1773____162534d21d)
        value_76 = _roots.keep(None)
        state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393 = _Cell(value_76, True)
        state._global_roots.append(state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393)
        value_77 = _roots.keep(None)
        state.global_t2p_rt_globals_ts_accessorSlots_4519____ccf8e087f3 = _Cell(value_77, True)
        state._global_roots.append(state.global_t2p_rt_globals_ts_accessorSlots_4519____ccf8e087f3)
        value_78 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_commonjs_ts_modulePrototype_1317__452a3b3fe1 = _Cell(value_78, True)
        state._global_roots.append(state.global_t2p_rt_commonjs_ts_modulePrototype_1317__452a3b3fe1)
        value_79 = _roots.keep(None)
        state.global_t2p_rt_commonjs_ts_t2p_top_1488_done____23397633a8 = _Cell(value_79, True)
        state._global_roots.append(state.global_t2p_rt_commonjs_ts_t2p_top_1488_done____23397633a8)
        value_80 = _roots.keep(None)
        state.global_t2p_rt_bundler_esm_ts_proxies_671____e3b2de9e19 = _Cell(value_80, True)
        state._global_roots.append(state.global_t2p_rt_bundler_esm_ts_proxies_671____e3b2de9e19)
        value_81 = _roots.keep(None)
        state.global_t2p_rt_commonjs_esm_ts_namespaces_880____985fe0e64c = _Cell(value_81, True)
        state._global_roots.append(state.global_t2p_rt_commonjs_esm_ts_namespaces_880____985fe0e64c)
        value_82 = _roots.keep(None)
        state.global_t2p_rt_node_path_metadata_ts_nodePathMet_a4766a2a16 = _Cell(value_82, True)
        state._global_roots.append(state.global_t2p_rt_node_path_metadata_ts_nodePathMet_a4766a2a16)
        value_83 = _roots.keep(None)
        state.global_t2p_rt_node_path_ts_values_528____6ef50e0d78 = _Cell(value_83, True)
        state._global_roots.append(state.global_t2p_rt_node_path_ts_values_528____6ef50e0d78)
        value_84 = _roots.keep(None)
        state.global_t2p_rt_import_node_ts_jobs_1029____4588f178f4 = _Cell(value_84, True)
        state._global_roots.append(state.global_t2p_rt_import_node_ts_jobs_1029____4588f178f4)
        value_85 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_import_node_ts_none_1053____faeb8a32f1 = _Cell(value_85, True)
        state._global_roots.append(state.global_t2p_rt_import_node_ts_none_1053____faeb8a32f1)
        value_86 = _roots.keep('')
        state.global_t2p_rt_node_filesystem_metadata_ts_nodeF_9870676733 = _Cell(value_86, True)
        state._global_roots.append(state.global_t2p_rt_node_filesystem_metadata_ts_nodeF_9870676733)
        value_87 = _roots.keep('')
        state.global_t2p_rt_node_filesystem_metadata_ts_elect_e8b31892d0 = _Cell(value_87, True)
        state._global_roots.append(state.global_t2p_rt_node_filesystem_metadata_ts_elect_e8b31892d0)
        value_88 = _roots.keep(None)
        state.global_t2p_rt_node_filesystem_metadata_ts_nodeF_3cb28326d4 = _Cell(value_88, True)
        state._global_roots.append(state.global_t2p_rt_node_filesystem_metadata_ts_nodeF_3cb28326d4)
        value_89 = _roots.keep('')
        state.global_t2p_rt_node_fileapi_metadata_ts_nodeRead_99c2702ec4 = _Cell(value_89, True)
        state._global_roots.append(state.global_t2p_rt_node_fileapi_metadata_ts_nodeRead_99c2702ec4)
        value_90 = _roots.keep('')
        state.global_t2p_rt_node_fileapi_metadata_ts_nodeWrit_908d00fbbf = _Cell(value_90, True)
        state._global_roots.append(state.global_t2p_rt_node_fileapi_metadata_ts_nodeWrit_908d00fbbf)
        value_91 = _roots.keep('')
        state.global_t2p_rt_node_fileapi_metadata_ts_electron_3d8c28a37c = _Cell(value_91, True)
        state._global_roots.append(state.global_t2p_rt_node_fileapi_metadata_ts_electron_3d8c28a37c)
        value_92 = _roots.keep('')
        state.global_t2p_rt_node_fileapi_metadata_ts_electron_ae09ff7fbf = _Cell(value_92, True)
        state._global_roots.append(state.global_t2p_rt_node_fileapi_metadata_ts_electron_ae09ff7fbf)
        value_93 = _roots.keep('')
        state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_a86c4f4eb1 = _Cell(value_93, True)
        state._global_roots.append(state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_a86c4f4eb1)
        value_94 = _roots.keep(None)
        state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_31407de557 = _Cell(value_94, True)
        state._global_roots.append(state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_31407de557)
        value_95 = _roots.keep('')
        state.global_t2p_rt_node_mkdir_metadata_ts_nodeMkdirT_117616f9b0 = _Cell(value_95, True)
        state._global_roots.append(state.global_t2p_rt_node_mkdir_metadata_ts_nodeMkdirT_117616f9b0)
        value_96 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_mkdir_ts_mkdirValue_4708____80198adefd = _Cell(value_96, True)
        state._global_roots.append(state.global_t2p_rt_node_mkdir_ts_mkdirValue_4708____80198adefd)
        value_97 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_rename_ts_renameValue_2012___5da2e639c7 = _Cell(value_97, True)
        state._global_roots.append(state.global_t2p_rt_node_rename_ts_renameValue_2012___5da2e639c7)
        value_98 = _roots.keep('')
        state.global_t2p_rt_node_rm_metadata_ts_nodeRmText_99_159894111f = _Cell(value_98, True)
        state._global_roots.append(state.global_t2p_rt_node_rm_metadata_ts_nodeRmText_99_159894111f)
        value_99 = _roots.keep(0.0)
        state.global_t2p_rt_node_rm_metadata_ts_nodeRmDirecto_4ee3faa869 = _Cell(value_99, True)
        state._global_roots.append(state.global_t2p_rt_node_rm_metadata_ts_nodeRmDirecto_4ee3faa869)
        value_100 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_rm_ts_rmValue_7942____f91ae95901 = _Cell(value_100, True)
        state._global_roots.append(state.global_t2p_rt_node_rm_ts_rmValue_7942____f91ae95901)
        value_101 = _roots.keep(False)
        state.global_t2p_rt_node_fs_constants_metadata_ts_nod_d7226cfacb = _Cell(value_101, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_constants_metadata_ts_nod_d7226cfacb)
        value_102 = _roots.keep(None)
        state.global_t2p_rt_node_fs_constants_metadata_ts_nod_3330971c94 = _Cell(value_102, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_constants_metadata_ts_nod_3330971c94)
        value_103 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_filesystem_ts_constantsValue_4acc7991dc = _Cell(value_103, True)
        state._global_roots.append(state.global_t2p_rt_node_filesystem_ts_constantsValue_4acc7991dc)
        value_104 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_filesystem_ts_readValue_3699_654b5810b7 = _Cell(value_104, True)
        state._global_roots.append(state.global_t2p_rt_node_filesystem_ts_readValue_3699_654b5810b7)
        value_105 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_filesystem_ts_writeValue_373_47be0769f3 = _Cell(value_105, True)
        state._global_roots.append(state.global_t2p_rt_node_filesystem_ts_writeValue_373_47be0769f3)
        value_106 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_filesystem_ts_electronReadVa_26dc8e8ef8 = _Cell(value_106, True)
        state._global_roots.append(state.global_t2p_rt_node_filesystem_ts_electronReadVa_26dc8e8ef8)
        value_107 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_filesystem_ts_electronWriteV_7057bd3b9b = _Cell(value_107, True)
        state._global_roots.append(state.global_t2p_rt_node_filesystem_ts_electronWriteV_7057bd3b9b)
        value_108 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_filesystem_ts_accessValue_46_3f07699baf = _Cell(value_108, True)
        state._global_roots.append(state.global_t2p_rt_node_filesystem_ts_accessValue_46_3f07699baf)
        value_109 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_filesystem_ts_electronAccess_803d8ba0c2 = _Cell(value_109, True)
        state._global_roots.append(state.global_t2p_rt_node_filesystem_ts_electronAccess_803d8ba0c2)
        value_110 = _roots.keep('')
        state.global_t2p_rt_node_fs_append_metadata_ts_nodeAp_b7d2c3bf4c = _Cell(value_110, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_append_metadata_ts_nodeAp_b7d2c3bf4c)
        value_111 = _roots.keep(None)
        state.global_t2p_rt_node_fs_observe_metadata_ts_nodeF_49ef5ea943 = _Cell(value_111, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_observe_metadata_ts_nodeF_49ef5ea943)
        value_112 = _roots.keep(None)
        state.global_t2p_rt_node_fs_observe_metadata_ts_elect_9b646d4f2f = _Cell(value_112, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_observe_metadata_ts_elect_9b646d4f2f)
        value_113 = _roots.keep(None)
        state.global_t2p_rt_node_fs_stats_metadata_ts_nodeSta_d53eeea040 = _Cell(value_113, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_metadata_ts_nodeSta_d53eeea040)
        value_114 = _roots.keep(None)
        state.global_t2p_rt_node_fs_stats_metadata_ts_nodeSta_8517d844d0 = _Cell(value_114, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_metadata_ts_nodeSta_8517d844d0)
        value_115 = _roots.keep(None)
        state.global_t2p_rt_node_fs_stats_metadata_ts_nodeSta_68a6d16039 = _Cell(value_115, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_metadata_ts_nodeSta_68a6d16039)
        value_116 = _roots.keep(None)
        state.global_t2p_rt_node_fs_stats_metadata_ts_nodeLst_bc23c19870 = _Cell(value_116, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_metadata_ts_nodeLst_bc23c19870)
        value_117 = _roots.keep(None)
        state.global_t2p_rt_node_fs_stats_metadata_ts_nodeRea_dd43bfdd6c = _Cell(value_117, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_metadata_ts_nodeRea_dd43bfdd6c)
        value_118 = _roots.keep(None)
        state.global_t2p_rt_node_fs_stats_metadata_ts_electro_1a26e47798 = _Cell(value_118, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_metadata_ts_electro_1a26e47798)
        value_119 = _roots.keep(None)
        state.global_t2p_rt_node_fs_stats_metadata_ts_electro_621413a579 = _Cell(value_119, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_metadata_ts_electro_621413a579)
        value_120 = _roots.keep(None)
        state.global_t2p_rt_node_fs_stats_metadata_ts_electro_24ebde79ff = _Cell(value_120, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_metadata_ts_electro_24ebde79ff)
        value_121 = _roots.keep(None)
        state.global_t2p_rt_node_fs_stats_metadata_ts_electro_f8e871624d = _Cell(value_121, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_metadata_ts_electro_f8e871624d)
        value_122 = _roots.keep(None)
        state.global_t2p_rt_node_fs_stats_metadata_ts_electro_dd4253ccc9 = _Cell(value_122, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_metadata_ts_electro_dd4253ccc9)
        value_123 = _roots.keep(0.0)
        state.global_t2p_rt_node_fs_stats_metadata_ts_statsMo_347f9df5a6 = _Cell(value_123, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_metadata_ts_statsMo_347f9df5a6)
        value_124 = _roots.keep(None)
        state.global_t2p_rt_node_fs_stats_metadata_ts_statsKi_ff8069fcde = _Cell(value_124, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_metadata_ts_statsKi_ff8069fcde)
        value_125 = _roots.keep(None)
        state.global_t2p_rt_node_fs_stats_ts_realms_999____3fe997618f = _Cell(value_125, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_ts_realms_999____3fe997618f)
        value_126 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_fs_stats_ts_nodeValue_5555___b43a07f696 = _Cell(value_126, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_ts_nodeValue_5555___b43a07f696)
        value_127 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_fs_stats_ts_electronValue_55_6a63f7a627 = _Cell(value_127, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_stats_ts_electronValue_55_6a63f7a627)
        value_128 = _roots.keep('')
        state.global_t2p_rt_node_fs_sync_metadata_ts_nodeOpen_74664f2039 = _Cell(value_128, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_metadata_ts_nodeOpen_74664f2039)
        value_129 = _roots.keep('')
        state.global_t2p_rt_node_fs_sync_metadata_ts_nodeClos_2d6cac7c07 = _Cell(value_129, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_metadata_ts_nodeClos_2d6cac7c07)
        value_130 = _roots.keep('')
        state.global_t2p_rt_node_fs_sync_metadata_ts_nodeRmSy_cc5c7e6d4f = _Cell(value_130, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_metadata_ts_nodeRmSy_cc5c7e6d4f)
        value_131 = _roots.keep('')
        state.global_t2p_rt_node_fs_sync_metadata_ts_electron_ce1edd3e4b = _Cell(value_131, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_metadata_ts_electron_ce1edd3e4b)
        value_132 = _roots.keep('')
        state.global_t2p_rt_node_fs_sync_metadata_ts_electron_cbc7a6ac4c = _Cell(value_132, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_metadata_ts_electron_cbc7a6ac4c)
        value_133 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_realpath_ts_cacheSymbol_1253_d389f58ff1 = _Cell(value_133, True)
        state._global_roots.append(state.global_t2p_rt_node_realpath_ts_cacheSymbol_1253_d389f58ff1)
        value_134 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_realpath_ts_nodeValue_1279___0c86a90b7e = _Cell(value_134, True)
        state._global_roots.append(state.global_t2p_rt_node_realpath_ts_nodeValue_1279___0c86a90b7e)
        value_135 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_realpath_ts_electronValue_13_31055ff9fe = _Cell(value_135, True)
        state._global_roots.append(state.global_t2p_rt_node_realpath_ts_electronValue_13_31055ff9fe)
        value_136 = _roots.keep(None)
        state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047 = _Cell(value_136, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047)
        value_137 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_fs_sync_ts_electronOpenValue_7eb1913524 = _Cell(value_137, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_ts_electronOpenValue_7eb1913524)
        value_138 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_fs_sync_ts_electronRmValue_1_eff1563172 = _Cell(value_138, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_ts_electronRmValue_1_eff1563172)
        value_139 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_fs_sync_ts_openValue_11460___c9acb86ee2 = _Cell(value_139, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_ts_openValue_11460___c9acb86ee2)
        value_140 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_fs_sync_ts_closeValue_11496__3daedec2fc = _Cell(value_140, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_ts_closeValue_11496__3daedec2fc)
        value_141 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_fs_sync_ts_rmValue_11533____945a578d43 = _Cell(value_141, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_ts_rmValue_11533____945a578d43)
        value_142 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_fs_sync_ts_appendValue_19560_196f5efff6 = _Cell(value_142, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_ts_appendValue_19560_196f5efff6)
        value_143 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_fs_sync_ts_electronAppendVal_7be6379d83 = _Cell(value_143, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_ts_electronAppendVal_7be6379d83)
        value_144 = _roots.keep(None)
        state.global_t2p_rt_node_fs_sync_ts_observedValues_20_523b4be406 = _Cell(value_144, True)
        state._global_roots.append(state.global_t2p_rt_node_fs_sync_ts_observedValues_20_523b4be406)
        value_145 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_os_ts_moduleValue_570____a9b5445a1d = _Cell(value_145, True)
        state._global_roots.append(state.global_t2p_rt_node_os_ts_moduleValue_570____a9b5445a1d)
        value_146 = _roots.keep('')
        state.global_t2p_rt_node_timers_metadata_ts_nodeTimer_7f59b93d5d = _Cell(value_146, True)
        state._global_roots.append(state.global_t2p_rt_node_timers_metadata_ts_nodeTimer_7f59b93d5d)
        value_147 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_timers_promises_ts_setTimeou_970c8bd8b6 = _Cell(value_147, True)
        state._global_roots.append(state.global_t2p_rt_node_timers_promises_ts_setTimeou_970c8bd8b6)
        value_148 = _roots.keep('')
        state.global_t2p_rt_node_tty_colors_ts_getColorDepthS_f0dc0883a0 = _Cell(value_148, True)
        state._global_roots.append(state.global_t2p_rt_node_tty_colors_ts_getColorDepthS_f0dc0883a0)
        value_149 = _roots.keep('')
        state.global_t2p_rt_node_tty_colors_ts_hasColorsSourc_d679b7d81e = _Cell(value_149, True)
        state._global_roots.append(state.global_t2p_rt_node_tty_colors_ts_hasColorsSourc_d679b7d81e)
        value_150 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_tty_ts_colors_208____5a2124f0cd = _Cell(value_150, True)
        state._global_roots.append(state.global_t2p_rt_node_tty_ts_colors_208____5a2124f0cd)
        value_151 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_tty_deferred_ts_moduleValue__c7e91df409 = _Cell(value_151, True)
        state._global_roots.append(state.global_t2p_rt_node_tty_deferred_ts_moduleValue__c7e91df409)
        value_152 = _roots.keep(_storage._zero_37f69ecb266d05())
        state.global_t2p_rt_node_tty_deferred_ts_namespaceVal_aea7c10522 = _Cell(value_152, True)
        state._global_roots.append(state.global_t2p_rt_node_tty_deferred_ts_namespaceVal_aea7c10522)
        value_153 = _roots.keep('')
        state.global_t2p_rt_node_tty_deferred_ts_registeredGr_e7773a0aca = _Cell(value_153, True)
        state._global_roots.append(state.global_t2p_rt_node_tty_deferred_ts_registeredGr_e7773a0aca)
        value_154 = _roots.keep(None)
        state.global_t2p_rt_node_tty_deferred_ts_registeredPr_b992a25dfb = _Cell(value_154, True)
        state._global_roots.append(state.global_t2p_rt_node_tty_deferred_ts_registeredPr_b992a25dfb)
        value_155 = unit_0f4a46721635.fn_t2p_rt_console_ts_t2p_u7432705f72745f636_23f6b90740(state)
        _roots.operands[-1].append(value_155)
        state.global_t2p_rt_console_ts_consoleValue_7785____b5a42ca4c4.value = value_155
        value_156 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_t2p_u7432705f72745_89493df3c9(state)
        _roots.operands[-1].append(value_156)
        state.global_t2p_rt_node_errors_ts_prototypes_649____5d76db7935.value = value_156
        value_157 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_t2p_u7432705f72745_38c43c7ac2(state)
        _roots.operands[-1].append(value_157)
        state.global_t2p_rt_node_errors_ts_systemErrorPrototy_4bc5330f83.value = value_157
        value_158 = unit_b469c5e5fcf3.fn_t2p_rt_node_errors_ts_t2p_u7432705f72745_0dc5c4bf4b(state)
        _roots.operands[-1].append(value_158)
        state.global_t2p_rt_node_errors_ts_systemErrorKeys_68_da29a67cdc.value = value_158
        value_159 = unit_f65b274fe43f.fn_t2p_rt_node_process_ts_t2p_u7432705f7274_b78d7e9001(state)
        _roots.operands[-1].append(value_159)
        state.global_t2p_rt_node_process_ts_state_1171____8c584727c4.value = value_159
        value_160 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_t2p_u7432705f72745f_73e85b966d(state)
        _roots.operands[-1].append(value_160)
        state.global_t2p_rt_node_ticks_ts_ticks_272____ed9e20704c.value = value_160
        value_161 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_t2p_u7432705f72745f_ab132a327d(state)
        state.global_t2p_rt_node_ticks_ts_cursor_296____79dfecf377.value = value_161
        value_162 = unit_e17f2f9c3af6.fn_t2p_rt_node_ticks_ts_t2p_u7432705f72745f_26a3b5be46(state)
        state.global_t2p_rt_node_ticks_ts_running_311____aff500215d.value = value_162
        value_163 = unit_c5b759cbee62.fn_t2p_rt_node_events_ts_t2p_u7432705f72745_4ac712e009(state)
        _roots.operands[-1].append(value_163)
        state.global_t2p_rt_node_events_ts_nativePassiveKey_9_d1a60dd720.value = value_163
        value_164 = unit_cd8d29bd7b3f.fn_t2p_rt_node_events_ts_t2p_u7432705f72745_819f4cd21f(state)
        _roots.operands[-1].append(value_164)
        state.global_t2p_rt_node_events_ts_events_2557____a4d3817152.value = value_164
        value_165 = unit_85937ab24578.fn_t2p_rt_event_values_ts_t2p_u7432705f7274_6d886ba412(state)
        _roots.operands[-1].append(value_165)
        state.global_t2p_rt_event_values_ts_views_1988____b23d2a1022.value = value_165
        value_166 = unit_6cb9d543971e.fn_t2p_rt_event_values_ts_t2p_u7432705f7274_b01cc29376(state)
        _roots.operands[-1].append(value_166)
        state.global_t2p_rt_event_values_ts_symbolValues_2045_7111d644ce.value = value_166
        value_167 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_t2p_u7432705f7274_330138aabc(state)
        _roots.operands[-1].append(value_167)
        state.global_t2p_rt_event_values_ts_symbolDescription_50a08b2517.value = value_167
        value_168 = unit_49f9072a3d15.fn_t2p_rt_event_values_ts_t2p_u7432705f7274_51cdd23604(state)
        state.global_t2p_rt_event_values_ts_t2p_top_2122_done_2813ad81de.value = value_168
        value_169 = unit_096e290c9461.fn_t2p_rt_event_values_ts_t2p_u7432705f7274_c30f59324c(state)
        _roots.operands[-1].append(value_169)
        state.global_t2p_rt_event_values_ts_slots_2808____6ddfb193dd.value = value_169
        value_170 = unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_t2p_u7432705f7274_21d0d19882(state)
        _roots.operands[-1].append(value_170)
        state.global_t2p_rt_event_values_ts_eventPrototype_30_3973002b0f.value = value_170
        value_171 = unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_t2p_u7432705f7274_2ec890a352(state)
        _roots.operands[-1].append(value_171)
        state.global_t2p_rt_event_values_ts_customPrototype_3_d37f40539e.value = value_171
        value_172 = unit_5beee6dedeb2.fn_t2p_rt_event_values_ts_t2p_u7432705f7274_feb15dd399(state)
        _roots.operands[-1].append(value_172)
        state.global_t2p_rt_event_values_ts_messagePrototype__12f112e264.value = value_172
        value_173 = unit_6a3c49a34b26.fn_t2p_rt_event_values_ts_t2p_u7432705f7274_0d35358028(state)
        _roots.operands[-1].append(value_173)
        state.global_t2p_rt_event_values_ts_eventConstructor__21ab92bf53.value = value_173
        value_174 = unit_ea26b4595e7f.fn_t2p_rt_event_values_ts_t2p_u7432705f7274_a5b2464999(state)
        _roots.operands[-1].append(value_174)
        state.global_t2p_rt_event_values_ts_customConstructor_979d825701.value = value_174
        value_175 = unit_85937ab24578.fn_t2p_rt_event_values_ts_t2p_u7432705f7274_dae92ed17f(state)
        _roots.operands[-1].append(value_175)
        state.global_t2p_rt_event_values_ts_messageConstructo_f5be086b71.value = value_175
        value_176 = unit_97bdf51e12f3.fn_t2p_rt_event_values_ts_t2p_u7432705f7274_ffcc6b7def(state)
        state.global_t2p_rt_event_values_ts_installed_3468____02c414a9a3.value = value_176
        value_177 = unit_096e290c9461.fn_t2p_rt_event_values_ts_t2p_u7432705f7274_23ebb0b769(state)
        _roots.operands[-1].append(value_177)
        state.global_t2p_rt_event_values_ts_emptyView_3763____a84a109566.value = value_177
        value_178 = unit_096bfca08fbb.fn_t2p_rt_dom_exception_ts_t2p_u7432705f727_bf11a9ad04(state)
        _roots.operands[-1].append(value_178)
        state.global_t2p_rt_dom_exception_ts_states_1059____846c2a5a9e.value = value_178
        value_179 = unit_096bfca08fbb.fn_t2p_rt_dom_exception_ts_t2p_u7432705f727_fb7d6b0905(state)
        _roots.operands[-1].append(value_179)
        state.global_t2p_rt_dom_exception_ts_empty_1113____eea4fdc38b.value = value_179
        value_180 = unit_096bfca08fbb.fn_t2p_rt_dom_exception_ts_t2p_u7432705f727_417c6739e4(state)
        _roots.operands[-1].append(value_180)
        state.global_t2p_rt_dom_exception_ts_prototype_1155___67c7da2c8a.value = value_180
        value_181 = unit_096bfca08fbb.fn_t2p_rt_dom_exception_ts_t2p_u7432705f727_e5f607e4ae(state)
        _roots.operands[-1].append(value_181)
        state.global_t2p_rt_dom_exception_ts_constructor_1228_301a9ea527.value = value_181
        value_182 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_31e81dae6a(state)
        _roots.operands[-1].append(value_182)
        state.global_t2p_rt_node_tasks_ts_sources_1186____5d9f40140a.value = value_182
        value_183 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_d943813e84(state)
        _roots.operands[-1].append(value_183)
        state.global_t2p_rt_node_tasks_ts_closing_1350____f31272ade8.value = value_183
        value_184 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_5589e1ce3b(state)
        _roots.operands[-1].append(value_184)
        state.global_t2p_rt_node_tasks_ts_closingBatch_1380___f0484c4c88.value = value_184
        value_185 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_b0dd8a668b(state)
        state.global_t2p_rt_node_tasks_ts_closingIndex_1415___385b68daa5.value = value_185
        value_186 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_22f0a36fdd(state)
        state.global_t2p_rt_node_tasks_ts_activeClosing_1437__f7a37783b8.value = value_186
        value_187 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_0a2c67002a(state)
        _roots.operands[-1].append(value_187)
        state.global_t2p_rt_node_tasks_ts_activeCloseTask_145_bc0104f519.value = value_187
        value_188 = unit_40e26e1aaafd.fn_t2p_rt_node_tasks_ts_t2p_u7432705f72745f_5b3e853593(state)
        state.global_t2p_rt_node_tasks_ts_running_1510____6658dc486e.value = value_188
        value_189 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_t2p_u7432705f7274_2d05b54b8f(state)
        _roots.operands[-1].append(value_189)
        state.global_t2p_rt_event_target_ts_targets_1623____58b6f1771f.value = value_189
        value_190 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_t2p_u7432705f7274_00f568c6df(state)
        _roots.operands[-1].append(value_190)
        state.global_t2p_rt_event_target_ts_emptyTarget_1685__33e6aea2a9.value = value_190
        value_191 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_t2p_u7432705f7274_929c646166(state)
        _roots.operands[-1].append(value_191)
        state.global_t2p_rt_event_target_ts_emptyOptions_1733_268177ac6b.value = value_191
        value_192 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_t2p_u7432705f7274_78d8d89f7f(state)
        _roots.operands[-1].append(value_192)
        state.global_t2p_rt_event_target_ts_targetPrototype_1_1533694110.value = value_192
        value_193 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_t2p_u7432705f7274_45b1f682fc(state)
        _roots.operands[-1].append(value_193)
        state.global_t2p_rt_event_target_ts_nodePrototype_189_b6f24438f9.value = value_193
        value_194 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_t2p_u7432705f7274_48479d5bc2(state)
        _roots.operands[-1].append(value_194)
        state.global_t2p_rt_event_target_ts_targetConstructor_6dbf6bcbc0.value = value_194
        value_195 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_t2p_u7432705f7274_aca1205ceb(state)
        _roots.operands[-1].append(value_195)
        state.global_t2p_rt_event_target_ts_nodeConstructor_2_f476aa9656.value = value_195
        value_196 = unit_a298ed1acb5f.fn_t2p_rt_event_target_ts_t2p_u7432705f7274_ee1f6aca10(state)
        state.global_t2p_rt_event_target_ts_installed_2066____0c42e6ff7a.value = value_196
        value_197 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_t2p_u743_d68a725621(state)
        _roots.operands[-1].append(value_197)
        state.global_t2p_rt_node_filesystem_tasks_ts_pending__20ee414178.value = value_197
        value_198 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_t2p_u743_6e1f90661b(state)
        state.global_t2p_rt_node_filesystem_tasks_ts_configur_7f8224bc30.value = value_198
        value_199 = unit_6b7758a62fb4.fn_t2p_rt_node_filesystem_tasks_ts_t2p_u743_6fcc69db48(state)
        state.global_t2p_rt_node_filesystem_tasks_ts_retired__4c01753528.value = value_199
        value_200 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_6dade91713(state)
        _roots.operands[-1].append(value_200)
        state.global_t2p_rt_node_timers_ts_queue_843____6fc092e642.value = value_200
        value_201 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_d5e7ac4065(state)
        state.global_t2p_rt_node_timers_ts_nextListId_871____cbba4994a6.value = value_201
        value_202 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_5acd1f0116(state)
        state.global_t2p_rt_node_timers_ts_referencedCount_89_1d72f24cc8.value = value_202
        value_203 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_c0a315e168(state)
        state.global_t2p_rt_node_timers_ts_loopNow_914____5e19bef670.value = value_203
        value_204 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_55b56240f8(state)
        state.global_t2p_rt_node_timers_ts_updated_930____57d7c41315.value = value_204
        value_205 = unit_a3368f93cc37.fn_t2p_rt_node_timers_ts_t2p_u7432705f72745_b7efe7cbad(state)
        state.global_t2p_rt_node_timers_ts_retired_950____514437aec8.value = value_205
        value_206 = unit_3003be1928d5.fn_t2p_rt_node_child_tasks_ts_t2p_u7432705f_833cf4837a(state)
        _roots.operands[-1].append(value_206)
        state.global_t2p_rt_node_child_tasks_ts_owned_644____9715bde504.value = value_206
        value_207 = unit_6f99ff2b8ed8.fn_t2p_rt_node_session_ts_t2p_u7432705f7274_f33a809af7(state)
        state.global_t2p_rt_node_session_ts_installed_845____9265bd119b.value = value_207
        value_208 = unit_6f99ff2b8ed8.fn_t2p_rt_node_session_ts_t2p_u7432705f7274_c0c21ad7f1(state)
        state.global_t2p_rt_node_session_ts_running_867____27d83f4870.value = value_208
        value_209 = unit_6f99ff2b8ed8.fn_t2p_rt_node_session_ts_t2p_u7432705f7274_536e29298e(state)
        state.global_t2p_rt_node_session_ts_retired_887____af19988d7c.value = value_209
        value_210 = unit_444c7d4cf45a.fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_e84fd6fc6b(state)
        _roots.operands[-1].append(value_210)
        state.global_t2p_rt_port_objects_ts_ports_1951____19c1882aaf.value = value_210
        value_211 = unit_a0fc78906119.fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_8038b11e85(state)
        _roots.operands[-1].append(value_211)
        state.global_t2p_rt_port_objects_ts_noPorts_2012____608c1f5d63.value = value_211
        value_212 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_aff8b93aa6(state)
        _roots.operands[-1].append(value_212)
        state.global_t2p_rt_port_objects_ts_originalCreateEve_e686e34e2e.value = value_212
        value_213 = unit_e68cf73bed47.fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_539e54b285(state)
        _roots.operands[-1].append(value_213)
        state.global_t2p_rt_port_objects_ts_portPrototype_216_3fc349ae17.value = value_213
        value_214 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_f9d00d4d2e(state)
        _roots.operands[-1].append(value_214)
        state.global_t2p_rt_port_objects_ts_channelPrototype__d9338020b6.value = value_214
        value_215 = unit_ecda88bc8b37.fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_3aeff50998(state)
        _roots.operands[-1].append(value_215)
        state.global_t2p_rt_port_objects_ts_closePrototype_23_ed8516c8f4.value = value_215
        value_216 = unit_a8e4c996daa3.fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_fba649dd7a(state)
        _roots.operands[-1].append(value_216)
        state.global_t2p_rt_port_objects_ts_portConstructor_2_f69504f859.value = value_216
        value_217 = unit_486070e8a68f.fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_907550a9e4(state)
        _roots.operands[-1].append(value_217)
        state.global_t2p_rt_port_objects_ts_channelConstructo_474e4dcd7e.value = value_217
        value_218 = unit_8927ce87390f.fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_f4d3f00b34(state)
        _roots.operands[-1].append(value_218)
        state.global_t2p_rt_port_objects_ts_closeConstructor__e532cf447b.value = value_218
        value_219 = unit_185e9c8d77cf.fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_15df64181d(state)
        state.global_t2p_rt_port_objects_ts_outstanding_2550__9a43631abb.value = value_219
        value_220 = unit_2c36b8fe5c96.fn_t2p_rt_port_objects_ts_t2p_u7432705f7274_a82995d885(state)
        state.global_t2p_rt_port_objects_ts_installed_2568____1cee24c2a8.value = value_220
        value_221 = unit_a8ed0ec34860.fn_t2p_rt_node_performance_ts_t2p_u7432705f_5b450a8b0c(state)
        _roots.operands[-1].append(value_221)
        state.global_t2p_rt_node_performance_ts_symbols_936___217ded3aac.value = value_221
        value_222 = unit_a8ed0ec34860.fn_t2p_rt_node_performance_ts_t2p_u7432705f_5a0d507b20(state)
        _roots.operands[-1].append(value_222)
        state.global_t2p_rt_node_performance_ts_definitions_9_dabc298c84.value = value_222
        value_223 = unit_a8ed0ec34860.fn_t2p_rt_node_performance_ts_t2p_u7432705f_9da1496fef(state)
        state.global_t2p_rt_node_performance_ts_t2p_top_1002__474979eb8e.value = value_223
        value_224 = unit_a8ed0ec34860.fn_t2p_rt_node_performance_ts_t2p_u7432705f_a12817711d(state)
        _roots.operands[-1].append(value_224)
        state.global_t2p_rt_node_performance_ts_brandKey_1426_649d0715a0.value = value_224
        value_225 = unit_a8ed0ec34860.fn_t2p_rt_node_performance_ts_t2p_u7432705f_0b1c6fe107(state)
        _roots.operands[-1].append(value_225)
        state.global_t2p_rt_node_performance_ts_prototype_147_ab2fcecafe.value = value_225
        value_226 = unit_a8ed0ec34860.fn_t2p_rt_node_performance_ts_t2p_u7432705f_a6ad5b714f(state)
        _roots.operands[-1].append(value_226)
        state.global_t2p_rt_node_performance_ts_constructor_1_16874e44d9.value = value_226
        value_227 = unit_a8ed0ec34860.fn_t2p_rt_node_performance_ts_t2p_u7432705f_646a5c323d(state)
        _roots.operands[-1].append(value_227)
        state.global_t2p_rt_node_performance_ts_performanceVa_81c193ab81.value = value_227
        value_228 = unit_a8ed0ec34860.fn_t2p_rt_node_performance_ts_t2p_u7432705f_c113770704(state)
        state.global_t2p_rt_node_performance_ts_installed_163_dce61ab361.value = value_228
        value_229 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_t2p_u7432705f72745f676_375c257c71(state)
        _roots.operands[-1].append(value_229)
        state.global_t2p_rt_globals_ts_globalValue_1773____162534d21d.value = value_229
        value_230 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_t2p_u7432705f72745f676_bdbd5de692(state)
        _roots.operands[-1].append(value_230)
        state.global_t2p_rt_globals_ts_browserScopes_1816____81eac58393.value = value_230
        value_231 = unit_be1e21d1ef0d.fn_t2p_rt_globals_ts_t2p_u7432705f72745f676_f37aec8a28(state)
        _roots.operands[-1].append(value_231)
        state.global_t2p_rt_globals_ts_accessorSlots_4519____ccf8e087f3.value = value_231
        value_232 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_t2p_u7432705f72745f63_9a7b9bd448(state)
        _roots.operands[-1].append(value_232)
        state.global_t2p_rt_commonjs_ts_modulePrototype_1317__452a3b3fe1.value = value_232
        value_233 = unit_fd4c3d38e002.fn_t2p_rt_commonjs_ts_t2p_u7432705f72745f63_817368ea22(state)
        state.global_t2p_rt_commonjs_ts_t2p_top_1488_done____23397633a8.value = value_233
        value_234 = unit_dc27a9ed85a5.fn_t2p_rt_bundler_esm_ts_t2p_u7432705f72745_5b5e48e3bd(state)
        _roots.operands[-1].append(value_234)
        state.global_t2p_rt_bundler_esm_ts_proxies_671____e3b2de9e19.value = value_234
        value_235 = unit_1c928faf94e1.fn_t2p_rt_commonjs_esm_ts_t2p_u7432705f7274_836a027cd6(state)
        _roots.operands[-1].append(value_235)
        state.global_t2p_rt_commonjs_esm_ts_namespaces_880____985fe0e64c.value = value_235
        value_236 = unit_4064865d87da.fn_t2p_rt_node_path_metadata_ts_t2p_u743270_8fb6ede993(state)
        _roots.operands[-1].append(value_236)
        state.global_t2p_rt_node_path_metadata_ts_nodePathMet_a4766a2a16.value = value_236
        value_237 = unit_c81cdb2f98dd.fn_t2p_rt_node_path_ts_t2p_u7432705f72745f6_b5dd755da3(state)
        _roots.operands[-1].append(value_237)
        state.global_t2p_rt_node_path_ts_values_528____6ef50e0d78.value = value_237
        value_238 = unit_38d1973faafe.fn_t2p_rt_import_node_ts_t2p_u7432705f72745_209c61c25d(state)
        _roots.operands[-1].append(value_238)
        state.global_t2p_rt_import_node_ts_jobs_1029____4588f178f4.value = value_238
        value_239 = unit_38d1973faafe.fn_t2p_rt_import_node_ts_t2p_u7432705f72745_bff2907383(state)
        _roots.operands[-1].append(value_239)
        state.global_t2p_rt_import_node_ts_none_1053____faeb8a32f1.value = value_239
        value_240 = unit_bfd4cc96ab69.fn_t2p_rt_node_filesystem_metadata_ts_t2p_u_80ba904ba2(state)
        state.global_t2p_rt_node_filesystem_metadata_ts_nodeF_9870676733.value = value_240
        value_241 = unit_bfd4cc96ab69.fn_t2p_rt_node_filesystem_metadata_ts_t2p_u_ac9e7f4f5d(state)
        state.global_t2p_rt_node_filesystem_metadata_ts_elect_e8b31892d0.value = value_241
        value_242 = unit_bfd4cc96ab69.fn_t2p_rt_node_filesystem_metadata_ts_t2p_u_0f39d7dece(state)
        _roots.operands[-1].append(value_242)
        state.global_t2p_rt_node_filesystem_metadata_ts_nodeF_3cb28326d4.value = value_242
        value_243 = unit_4128d6039985.fn_t2p_rt_node_fileapi_metadata_ts_t2p_u743_16ea44b316(state)
        state.global_t2p_rt_node_fileapi_metadata_ts_nodeRead_99c2702ec4.value = value_243
        value_244 = unit_4128d6039985.fn_t2p_rt_node_fileapi_metadata_ts_t2p_u743_50d85006c9(state)
        state.global_t2p_rt_node_fileapi_metadata_ts_nodeWrit_908d00fbbf.value = value_244
        value_245 = unit_4128d6039985.fn_t2p_rt_node_fileapi_metadata_ts_t2p_u743_e143f64787(state)
        state.global_t2p_rt_node_fileapi_metadata_ts_electron_3d8c28a37c.value = value_245
        value_246 = unit_4128d6039985.fn_t2p_rt_node_fileapi_metadata_ts_t2p_u743_b79422d911(state)
        state.global_t2p_rt_node_fileapi_metadata_ts_electron_ae09ff7fbf.value = value_246
        value_247 = unit_4140921543a1.fn_t2p_rt_node_rename_metadata_ts_t2p_u7432_308e3fc40f(state)
        state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_a86c4f4eb1.value = value_247
        value_248 = unit_4140921543a1.fn_t2p_rt_node_rename_metadata_ts_t2p_u7432_de0747519f(state)
        _roots.operands[-1].append(value_248)
        state.global_t2p_rt_node_rename_metadata_ts_nodeRenam_31407de557.value = value_248
        value_249 = unit_258601f4c19b.fn_t2p_rt_node_mkdir_metadata_ts_t2p_u74327_50843e6c9d(state)
        state.global_t2p_rt_node_mkdir_metadata_ts_nodeMkdirT_117616f9b0.value = value_249
        value_250 = unit_e92b6b7da90d.fn_t2p_rt_node_mkdir_ts_t2p_u7432705f72745f_a44c693020(state)
        _roots.operands[-1].append(value_250)
        state.global_t2p_rt_node_mkdir_ts_mkdirValue_4708____80198adefd.value = value_250
        value_251 = unit_d6b4aabc186f.fn_t2p_rt_node_rename_ts_t2p_u7432705f72745_f22d4e49f6(state)
        _roots.operands[-1].append(value_251)
        state.global_t2p_rt_node_rename_ts_renameValue_2012___5da2e639c7.value = value_251
        value_252 = unit_38d48aa66776.fn_t2p_rt_node_rm_metadata_ts_t2p_u7432705f_d00baabd7f(state)
        state.global_t2p_rt_node_rm_metadata_ts_nodeRmText_99_159894111f.value = value_252
        value_253 = unit_38d48aa66776.fn_t2p_rt_node_rm_metadata_ts_t2p_u7432705f_fdad429220(state)
        state.global_t2p_rt_node_rm_metadata_ts_nodeRmDirecto_4ee3faa869.value = value_253
        value_254 = unit_44b38b5183ab.fn_t2p_rt_node_rm_ts_t2p_u7432705f72745f6e6_52876994c6(state)
        _roots.operands[-1].append(value_254)
        state.global_t2p_rt_node_rm_ts_rmValue_7942____f91ae95901.value = value_254
        value_255 = unit_7b64de4abed1.fn_t2p_rt_node_fs_constants_metadata_ts_t2p_fc29feda3c(state)
        state.global_t2p_rt_node_fs_constants_metadata_ts_nod_d7226cfacb.value = value_255
        value_256 = unit_7b64de4abed1.fn_t2p_rt_node_fs_constants_metadata_ts_t2p_78f00a5df9(state)
        _roots.operands[-1].append(value_256)
        state.global_t2p_rt_node_fs_constants_metadata_ts_nod_3330971c94.value = value_256
        value_257 = unit_14470ab0363c.fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_ea7c1ff855(state)
        _roots.operands[-1].append(value_257)
        state.global_t2p_rt_node_filesystem_ts_constantsValue_4acc7991dc.value = value_257
        value_258 = unit_14470ab0363c.fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_31e8aa0ff5(state)
        _roots.operands[-1].append(value_258)
        state.global_t2p_rt_node_filesystem_ts_readValue_3699_654b5810b7.value = value_258
        value_259 = unit_14470ab0363c.fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_7dd9380ee8(state)
        _roots.operands[-1].append(value_259)
        state.global_t2p_rt_node_filesystem_ts_writeValue_373_47be0769f3.value = value_259
        value_260 = unit_14470ab0363c.fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_fcc42304ec(state)
        _roots.operands[-1].append(value_260)
        state.global_t2p_rt_node_filesystem_ts_electronReadVa_26dc8e8ef8.value = value_260
        value_261 = unit_14470ab0363c.fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_0ac14901fd(state)
        _roots.operands[-1].append(value_261)
        state.global_t2p_rt_node_filesystem_ts_electronWriteV_7057bd3b9b.value = value_261
        value_262 = unit_14470ab0363c.fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_4922fca7aa(state)
        _roots.operands[-1].append(value_262)
        state.global_t2p_rt_node_filesystem_ts_accessValue_46_3f07699baf.value = value_262
        value_263 = unit_14470ab0363c.fn_t2p_rt_node_filesystem_ts_t2p_u7432705f7_080187355f(state)
        _roots.operands[-1].append(value_263)
        state.global_t2p_rt_node_filesystem_ts_electronAccess_803d8ba0c2.value = value_263
        value_264 = unit_61740b3cc901.fn_t2p_rt_node_fs_append_metadata_ts_t2p_u7_02dd23f828(state)
        state.global_t2p_rt_node_fs_append_metadata_ts_nodeAp_b7d2c3bf4c.value = value_264
        value_265 = unit_1a29f43084bd.fn_t2p_rt_node_fs_observe_metadata_ts_t2p_u_63d950585f(state)
        _roots.operands[-1].append(value_265)
        state.global_t2p_rt_node_fs_observe_metadata_ts_nodeF_49ef5ea943.value = value_265
        value_266 = unit_1a29f43084bd.fn_t2p_rt_node_fs_observe_metadata_ts_t2p_u_0e54412859(state)
        _roots.operands[-1].append(value_266)
        state.global_t2p_rt_node_fs_observe_metadata_ts_elect_9b646d4f2f.value = value_266
        value_267 = unit_44155e0f5133.fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_34ee7c3c86(state)
        _roots.operands[-1].append(value_267)
        state.global_t2p_rt_node_fs_stats_metadata_ts_nodeSta_d53eeea040.value = value_267
        value_268 = unit_44155e0f5133.fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_bf0d1da949(state)
        _roots.operands[-1].append(value_268)
        state.global_t2p_rt_node_fs_stats_metadata_ts_nodeSta_8517d844d0.value = value_268
        value_269 = unit_44155e0f5133.fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_4106dc31a7(state)
        _roots.operands[-1].append(value_269)
        state.global_t2p_rt_node_fs_stats_metadata_ts_nodeSta_68a6d16039.value = value_269
        value_270 = unit_44155e0f5133.fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_23b4c59593(state)
        _roots.operands[-1].append(value_270)
        state.global_t2p_rt_node_fs_stats_metadata_ts_nodeLst_bc23c19870.value = value_270
        value_271 = unit_44155e0f5133.fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_490323b89c(state)
        _roots.operands[-1].append(value_271)
        state.global_t2p_rt_node_fs_stats_metadata_ts_nodeRea_dd43bfdd6c.value = value_271
        value_272 = unit_44155e0f5133.fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_19c0b38409(state)
        _roots.operands[-1].append(value_272)
        state.global_t2p_rt_node_fs_stats_metadata_ts_electro_1a26e47798.value = value_272
        value_273 = unit_44155e0f5133.fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_2e34ae0fb0(state)
        _roots.operands[-1].append(value_273)
        state.global_t2p_rt_node_fs_stats_metadata_ts_electro_621413a579.value = value_273
        value_274 = unit_44155e0f5133.fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_03fad32ba2(state)
        _roots.operands[-1].append(value_274)
        state.global_t2p_rt_node_fs_stats_metadata_ts_electro_24ebde79ff.value = value_274
        value_275 = unit_44155e0f5133.fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_9cfa332a1f(state)
        _roots.operands[-1].append(value_275)
        state.global_t2p_rt_node_fs_stats_metadata_ts_electro_f8e871624d.value = value_275
        value_276 = unit_44155e0f5133.fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_2d732dcafb(state)
        _roots.operands[-1].append(value_276)
        state.global_t2p_rt_node_fs_stats_metadata_ts_electro_dd4253ccc9.value = value_276
        value_277 = unit_44155e0f5133.fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_3a1fe3d3a2(state)
        state.global_t2p_rt_node_fs_stats_metadata_ts_statsMo_347f9df5a6.value = value_277
        value_278 = unit_44155e0f5133.fn_t2p_rt_node_fs_stats_metadata_ts_t2p_u74_506cb90771(state)
        _roots.operands[-1].append(value_278)
        state.global_t2p_rt_node_fs_stats_metadata_ts_statsKi_ff8069fcde.value = value_278
        value_279 = unit_4f3e60b91c08.fn_t2p_rt_node_fs_stats_ts_t2p_u7432705f727_43a2865270(state)
        _roots.operands[-1].append(value_279)
        state.global_t2p_rt_node_fs_stats_ts_realms_999____3fe997618f.value = value_279
        value_280 = unit_4f3e60b91c08.fn_t2p_rt_node_fs_stats_ts_t2p_u7432705f727_8c65f32a5e(state)
        _roots.operands[-1].append(value_280)
        state.global_t2p_rt_node_fs_stats_ts_nodeValue_5555___b43a07f696.value = value_280
        value_281 = unit_4f3e60b91c08.fn_t2p_rt_node_fs_stats_ts_t2p_u7432705f727_a8a35726ad(state)
        _roots.operands[-1].append(value_281)
        state.global_t2p_rt_node_fs_stats_ts_electronValue_55_6a63f7a627.value = value_281
        value_282 = unit_ad166812bac0.fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_169112718c(state)
        state.global_t2p_rt_node_fs_sync_metadata_ts_nodeOpen_74664f2039.value = value_282
        value_283 = unit_ad166812bac0.fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_350da02744(state)
        state.global_t2p_rt_node_fs_sync_metadata_ts_nodeClos_2d6cac7c07.value = value_283
        value_284 = unit_ad166812bac0.fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_0dddb25d13(state)
        state.global_t2p_rt_node_fs_sync_metadata_ts_nodeRmSy_cc5c7e6d4f.value = value_284
        value_285 = unit_ad166812bac0.fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_5b03a80d84(state)
        state.global_t2p_rt_node_fs_sync_metadata_ts_electron_ce1edd3e4b.value = value_285
        value_286 = unit_ad166812bac0.fn_t2p_rt_node_fs_sync_metadata_ts_t2p_u743_4d5ff2e391(state)
        state.global_t2p_rt_node_fs_sync_metadata_ts_electron_cbc7a6ac4c.value = value_286
        value_287 = unit_8ab35e16a526.fn_t2p_rt_node_realpath_ts_t2p_u7432705f727_c5b2863e8e(state)
        _roots.operands[-1].append(value_287)
        state.global_t2p_rt_node_realpath_ts_cacheSymbol_1253_d389f58ff1.value = value_287
        value_288 = unit_8ab35e16a526.fn_t2p_rt_node_realpath_ts_t2p_u7432705f727_4aa270d907(state)
        _roots.operands[-1].append(value_288)
        state.global_t2p_rt_node_realpath_ts_nodeValue_1279___0c86a90b7e.value = value_288
        value_289 = unit_8ab35e16a526.fn_t2p_rt_node_realpath_ts_t2p_u7432705f727_c7304e9ddb(state)
        _roots.operands[-1].append(value_289)
        state.global_t2p_rt_node_realpath_ts_electronValue_13_31055ff9fe.value = value_289
        value_290 = unit_872ba09b85dd.fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_460cbad57e(state)
        _roots.operands[-1].append(value_290)
        state.global_t2p_rt_node_fs_sync_ts_descriptors_2572__3d001da047.value = value_290
        value_291 = unit_872ba09b85dd.fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_3f7831b26f(state)
        _roots.operands[-1].append(value_291)
        state.global_t2p_rt_node_fs_sync_ts_electronOpenValue_7eb1913524.value = value_291
        value_292 = unit_872ba09b85dd.fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_c02878e90d(state)
        _roots.operands[-1].append(value_292)
        state.global_t2p_rt_node_fs_sync_ts_electronRmValue_1_eff1563172.value = value_292
        value_293 = unit_872ba09b85dd.fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_e0cc425fba(state)
        _roots.operands[-1].append(value_293)
        state.global_t2p_rt_node_fs_sync_ts_openValue_11460___c9acb86ee2.value = value_293
        value_294 = unit_872ba09b85dd.fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_68986ed6a5(state)
        _roots.operands[-1].append(value_294)
        state.global_t2p_rt_node_fs_sync_ts_closeValue_11496__3daedec2fc.value = value_294
        value_295 = unit_872ba09b85dd.fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_da03e2f501(state)
        _roots.operands[-1].append(value_295)
        state.global_t2p_rt_node_fs_sync_ts_rmValue_11533____945a578d43.value = value_295
        value_296 = unit_872ba09b85dd.fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_c5d8382c18(state)
        _roots.operands[-1].append(value_296)
        state.global_t2p_rt_node_fs_sync_ts_appendValue_19560_196f5efff6.value = value_296
        value_297 = unit_872ba09b85dd.fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_512a4b5efe(state)
        _roots.operands[-1].append(value_297)
        state.global_t2p_rt_node_fs_sync_ts_electronAppendVal_7be6379d83.value = value_297
        value_298 = unit_872ba09b85dd.fn_t2p_rt_node_fs_sync_ts_t2p_u7432705f7274_1bc2c1308d(state)
        _roots.operands[-1].append(value_298)
        state.global_t2p_rt_node_fs_sync_ts_observedValues_20_523b4be406.value = value_298
        value_299 = unit_a7f968ac3c00.fn_t2p_rt_node_os_ts_t2p_u7432705f72745f6e6_4019b6c3a4(state)
        _roots.operands[-1].append(value_299)
        state.global_t2p_rt_node_os_ts_moduleValue_570____a9b5445a1d.value = value_299
        value_300 = unit_201b5cbcfa51.fn_t2p_rt_node_timers_metadata_ts_t2p_u7432_a1cc9638e3(state)
        state.global_t2p_rt_node_timers_metadata_ts_nodeTimer_7f59b93d5d.value = value_300
        value_301 = unit_bb4a4d0a2641.fn_t2p_rt_node_timers_promises_ts_t2p_u7432_99c60ebda9(state)
        _roots.operands[-1].append(value_301)
        state.global_t2p_rt_node_timers_promises_ts_setTimeou_970c8bd8b6.value = value_301
        value_302 = unit_f1dcc79a71db.fn_t2p_rt_node_tty_colors_ts_t2p_u7432705f7_8ca3a1f954(state)
        state.global_t2p_rt_node_tty_colors_ts_getColorDepthS_f0dc0883a0.value = value_302
        value_303 = unit_f1dcc79a71db.fn_t2p_rt_node_tty_colors_ts_t2p_u7432705f7_e93a59709d(state)
        state.global_t2p_rt_node_tty_colors_ts_hasColorsSourc_d679b7d81e.value = value_303
        value_304 = unit_b5f6d84dcf7e.fn_t2p_rt_node_tty_ts_t2p_u7432705f72745f6e_624542cab5(state)
        _roots.operands[-1].append(value_304)
        state.global_t2p_rt_node_tty_ts_colors_208____5a2124f0cd.value = value_304
        value_305 = unit_e31e2a4966d0.fn_t2p_rt_node_tty_deferred_ts_t2p_u7432705_50670cade9(state)
        _roots.operands[-1].append(value_305)
        state.global_t2p_rt_node_tty_deferred_ts_moduleValue__c7e91df409.value = value_305
        value_306 = unit_e31e2a4966d0.fn_t2p_rt_node_tty_deferred_ts_t2p_u7432705_a2d94fe367(state)
        _roots.operands[-1].append(value_306)
        state.global_t2p_rt_node_tty_deferred_ts_namespaceVal_aea7c10522.value = value_306
        value_307 = unit_e31e2a4966d0.fn_t2p_rt_node_tty_deferred_ts_t2p_u7432705_9aae1e9e3a(state)
        state.global_t2p_rt_node_tty_deferred_ts_registeredGr_e7773a0aca.value = value_307
        value_308 = unit_e31e2a4966d0.fn_t2p_rt_node_tty_deferred_ts_t2p_u7432705_c84a1785b2(state)
        _roots.operands[-1].append(value_308)
        state.global_t2p_rt_node_tty_deferred_ts_registeredPr_b992a25dfb.value = value_308

def _initialize(state):
    with state._lock:
        state._require_open()
        if "pcc_node_runtime.runtime" in state._packages: return
        if "pcc_node_runtime.runtime" in state._package_errors: raise state._package_errors["pcc_node_runtime.runtime"]
        initialize_pcc_js(state)
        try:
            _initialize_globals(state)
        except BaseException as error:
            state._package_errors["pcc_node_runtime.runtime"] = error
            raise
        state._packages.add("pcc_node_runtime.runtime")

class Program:
    def __init__(self, context=None, *, entry_mode=None):
        self.context = _Context(False if entry_mode is None else entry_mode) if context is None else context
        if not isinstance(self.context, _Context): raise TypeError('incompatible execution context')
        if entry_mode is not None and self.context._entry_mode != entry_mode: raise ValueError('context entry role differs')
        with self.context._lock:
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
                    value = unit_a37178fe3610.fn_pcc_node_semantics_posix_path_ts_posixBa_84f7642a27(state, _Cell(args[0]), _Cell(args[1]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "posixDirname":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_a37178fe3610.fn_pcc_node_semantics_posix_path_ts_posixDi_df32d30816(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "posixExtname":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_a37178fe3610.fn_pcc_node_semantics_posix_path_ts_posixEx_63eab7f275(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "posixIsAbsolute":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_a37178fe3610.fn_pcc_node_semantics_posix_path_ts_posixIs_5798740f39(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "posixNormalize":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_a37178fe3610.fn_pcc_node_semantics_posix_path_ts_posixNo_0450e7f737(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            if name == "posixResolvedPath":
                if len(args) != 1: raise TypeError('direct function argument count')
                try:
                    value = unit_a37178fe3610.fn_pcc_node_semantics_posix_path_ts_posixRe_4b49cc0296(state, _Cell(args[0]))
                except _Thrown as error:
                    if error.managed: error.value = state._export(error.value, error.type_key)
                    raise
                return value
            raise KeyError(name)

    def run(self):
        return None
