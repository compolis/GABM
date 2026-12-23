"""
Tests for income module.
"""

# Third-party imports
import pytest
# Local imports
from gabm.abm.attributes.income import INCOME_DESCRIPTIONS, IncomeID
from gabm.abm.attributes.education import EducationID
from gabm.abm.attributes.gender import GenderID
from gabm.core.id import GABMID

def test_income_id():
    """
    Test the IncomeID class.
    """
    iid0 = IncomeID(0)
    iid1 = IncomeID(1)
    iid00 = IncomeID(0)
    eid0 = GenderID(0)
    gid0 = GABMID(0)
    assert str(iid0) == "IncomeID(0)"
    assert str(iid1) == "IncomeID(1)"
    assert iid0 == iid00
    assert iid0 != iid1
    assert iid0 != eid0
    assert iid0 != gid0

def test_income_descriptions():
    assert [(member.name, member.id, INCOME_DESCRIPTIONS[member])
            for member in IncomeID] == [
        ("UNKNOWN", 0, "unknown"),
        ("ZERO_TO_Q1", 1, "zero to q1"),
        ("Q1_TO_MEDIAN", 2, "q1 to median"),
        ("MEDIAN_TO_Q3", 3, "median to q3"),
        ("Q3_TO_TOP_10", 4, "q3 to top 10%"),
        ("TOP_10_TO_TOP_1", 5, "top 10% to top 1%"),
        ("TOP_1_TO_TOP_0_1", 6, "top 1% to top 0.1%"),
        ("TOP_0_1_TO_TOP_0_01", 7, "top 0.1% to top 0.01%"),
        ("TOP_0_01_TO_TOP_0_001", 8, "top 0.01% to top 0.001%"),
        ("TOP_0_001", 9, "top 0.001%"),
    ]
    assert list(INCOME_DESCRIPTIONS) == list(IncomeID)
    undefined = IncomeID(999)
    assert undefined.id == 999
    assert undefined.name is None
    with pytest.raises(KeyError):
        INCOME_DESCRIPTIONS[undefined]
    with pytest.raises(KeyError):
        INCOME_DESCRIPTIONS[EducationID.UNKNOWN]
