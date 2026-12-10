import pytest

from tools_demo import dispatch


def test_count():
    assert dispatch("count_events", {"category": "noise"}) == 2


def test_unknown():
    with pytest.raises(ValueError):
        dispatch("delete_events", {})


def test_invalid():
    with pytest.raises(ValueError):
        dispatch("count_events", {"category": "noise' OR 1=1"})
