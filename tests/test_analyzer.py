import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from comment_analyzer import audit_influencer_authenticity

def test_audit_missing_key():
    # If key missing, returns defaults
    import os
    os.environ["OPENAI_API_KEY"] = ""
    
    mock_data = {
        "captions": ["Post 1"],
        "comments": ["Comment 1"]
    }
    
    res = audit_influencer_authenticity(mock_data, "funny")
    assert res["authenticity_score"] == 50
    assert res["genuine_count"] == 0
