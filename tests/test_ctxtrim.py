import pytest
import ai.ctxtrim as mod

CASES = [
    ("ctx_token_budget", (1,)),
    ("ctx_semantic_anchor", (1,)),
    ("ctx_stable_id", (1,)),
    ("ctx_content_hash", (1,)),
    ("ctx_summary_gate", (1,)),
    ("ctx_degrade_retry", (1,)),
    ("load_ctxtrim", (1,)),
    ("build_ctxtrim", (1,)),
    ("render_ctxtrim", (1,)),
    ("validate_ctxtrim", (1,)),
    ("metrics_ctxtrim", (1,)),
    ("audit_ctxtrim", (1,)),
    ("fallback_ctxtrim", (1,)),
    ("determinism_ctxtrim", (1,)),
    ("replay_ctxtrim", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
