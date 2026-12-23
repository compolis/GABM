"""
Tests for wealth module.
"""

# Third-party imports
import pytest
# Local imports
from gabm.abm.attributes.wealth import WEALTH_DESCRIPTIONS, WealthID
from gabm.abm.attributes.gender import GenderID
from gabm.core.id import GABMID

def test_wealth_id():
    """
    Test the WealthID class.
    """
    wid0 = WealthID(0)
    wid1 = WealthID(1)
    wid00 = WealthID(0)
    gid0 = GenderID(0)
    gabmid0 = GABMID(0)
    assert str(wid0) == "WealthID(0)"
    assert str(wid1) == "WealthID(1)"
    assert wid0 == wid00
    assert wid0 != wid1
    assert wid0 != gid0
    assert wid0 != gabmid0

def test_wealth_descriptions():
    assert [(member.name, member.id, WEALTH_DESCRIPTIONS[member])
            for member in WealthID] == [
        ("UNKNOWN", 0, "unknown"),
        ("NEGATIVE", 1, "negative"),
        ("ZERO_TO_Q1", 2, "zero to q1"),
        ("Q1_TO_MEDIAN", 3, "q1 to median"),
        ("MEDIAN_TO_Q3", 4, "median to q3"),
        ("Q3_TO_TOP_10", 5, "q3 to top 10%"),
        ("TOP_10_TO_TOP_1", 6, "top 10% to top 1%"),
        ("TOP_1_TO_TOP_0_1", 7, "top 1% to top 0.1%"),
        ("TOP_0_1_TO_TOP_0_01", 8, "top 0.1% to top 0.01%"),
        ("TOP_0_01_TO_TOP_0_001", 9, "top 0.01% to top 0.001%"),
        ("TOP_0_001", 10, "top 0.001%"),
    ]
    assert list(WEALTH_DESCRIPTIONS) == list(WealthID)
    undefined = WealthID(999)
    assert undefined.id == 999
    assert undefined.name is None
    assert WealthID(999) is undefined
    with pytest.raises(KeyError):
        WEALTH_DESCRIPTIONS[undefined]
    with pytest.raises(KeyError):
        WEALTH_DESCRIPTIONS[GenderID.UNKNOWN]
