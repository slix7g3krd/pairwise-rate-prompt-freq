import pytest
import mobile.rateprompt as mod

CASES = [
    ("rpf_cooldown", (1,)),
    ("rpf_persist_counter", (1,)),
    ("rpf_later_window", (1,)),
    ("rpf_return_state", (1,)),
    ("rpf_offline_guard", (1,)),
    ("rpf_trigger_gate", (1,)),
    ("load_rateprompt", (1,)),
    ("build_rateprompt", (1,)),
    ("render_rateprompt", (1,)),
    ("validate_rateprompt", (1,)),
    ("metrics_rateprompt", (1,)),
    ("audit_rateprompt", (1,)),
    ("fallback_rateprompt", (1,)),
    ("determinism_rateprompt", (1,)),
    ("replay_rateprompt", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
