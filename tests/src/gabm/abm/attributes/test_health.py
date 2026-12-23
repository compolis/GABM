"""
Tests for health module.
"""

# Third-party imports
import pytest
# Local imports
from gabm.abm.attributes.health import HEALTH_DESCRIPTIONS, HealthID
from gabm.abm.attributes.wealth import WealthID
from gabm.core.id import GABMID

def test_health_id():
    """
    Test the HealthID class.
    """
    hid0 = HealthID(0)
    hid1 = HealthID(1)
    hid00 = HealthID(0)
    gabmid0 = GABMID(0)
    assert str(hid0) == "HealthID(0)"
    assert str(hid1) == "HealthID(1)"
    assert hid0 == hid00
    assert hid0 != hid1
    assert hid0 != gabmid0

def test_health_descriptions():
    assert [(member.name, member.id, HEALTH_DESCRIPTIONS[member])
            for member in HealthID] == [
        ("UNKNOWN", 0, "unknown"),
        ("VERY_GOOD", 1, "very good"),
        ("GOOD", 2, "good"),
        ("FAIR", 3, "fair"),
        ("BAD", 4, "bad"),
        ("VERY_BAD", 5, "very bad"),
    ]
    assert list(HEALTH_DESCRIPTIONS) == list(HealthID)
    undefined = HealthID(999)
    assert undefined.id == 999
    assert undefined.name is None
    assert HealthID(999) is undefined
    with pytest.raises(KeyError):
        HEALTH_DESCRIPTIONS[undefined]
    with pytest.raises(KeyError):
        HEALTH_DESCRIPTIONS[WealthID.UNKNOWN]
