"""
Tests for gender module.
"""

# Third-party imports
import pytest
# Local imports
from gabm.abm.attributes.gender import GENDER_DESCRIPTIONS, GenderID
from gabm.abm.attributes.education import EducationID
from gabm.core.id import GABMID

def test_gender_id():
    """
    Test the GenderID class.
    """
    gid0 = GenderID(0)
    gid1 = GenderID(1)
    gid00 = GenderID(0)
    eid0 = EducationID(0)
    gabmid0 = GABMID(0)
    assert str(gid0) == "GenderID(0)"
    assert str(gid1) == "GenderID(1)"
    assert gid0 == gid00
    assert gid0 != gid1
    assert gid0 != eid0
    assert gid0 != gabmid0

def test_gender_descriptions():
    assert [(member.name, member.id, GENDER_DESCRIPTIONS[member])
            for member in GenderID] == [
        ("UNKNOWN", 0, "unknown"),
        ("FEMALE", 1, "female"),
        ("MALE", 2, "male"),
        ("NON_BINARY", 3, "non-binary"),
    ]
    assert list(GENDER_DESCRIPTIONS) == list(GenderID)
    undefined = GenderID(999)
    assert undefined.name is None
    with pytest.raises(KeyError):
        GENDER_DESCRIPTIONS[undefined]
    with pytest.raises(KeyError):
        GENDER_DESCRIPTIONS[EducationID.UNKNOWN]

if __name__ == "__main__":
    pytest.main([__file__])
