"""
Tests for education module.
"""

# Local imports
import pytest

from gabm.abm.attributes.education import EDUCATION_DESCRIPTIONS, EducationID
from gabm.abm.attributes.gender import GenderID
from gabm.core.id import GABMID


def test_education_id():
    """
    Test the EducationID class.
    """
    eid0 = EducationID(0)
    eid1 = EducationID(1)
    eid00 = EducationID(0)
    gid0 = GenderID(0)
    gabmid0 = GABMID(0)

    assert str(eid0) == "EducationID(0)"
    assert str(eid1) == "EducationID(1)"
    assert eid0 == eid00
    assert eid0 != eid1
    assert eid0 != gid0
    assert eid0 != gabmid0


def test_education_descriptions():
    assert [(member.name, member.id, EDUCATION_DESCRIPTIONS[member])
            for member in EducationID] == [
        ("UNKNOWN", 0, "unknown"),
        ("PRIMARY", 1, "primary"),
        ("SECONDARY", 2, "secondary"),
        ("COLLEGE", 3, "college"),
        ("UNIVERSITY", 4, "university"),
        ("DOCTORATE", 5, "doctorate"),
    ]
    assert list(EDUCATION_DESCRIPTIONS) == list(EducationID)
    with pytest.raises(KeyError):
        EDUCATION_DESCRIPTIONS[EducationID(999)]
