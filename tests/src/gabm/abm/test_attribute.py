"""
Tests for generic attribute base classes.
"""

from typing import TYPE_CHECKING, assert_type

import pytest

from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap
from gabm.abm.attributes.education import Education, EducationID, EducationMap
from gabm.abm.attributes.gender import Gender, GenderID
from gabm.abm.attributes.wealth import Wealth, WealthID, WealthMap


class DemoAttributeID(GABMAttributeID):
    """Concrete attribute ID for tests."""


class DemoAttribute(GABMAttribute):
    """Concrete attribute for tests."""


if TYPE_CHECKING:
    education_map = EducationMap()
    assert_type(education_map[EducationID.PRIMARY], Education[EducationID])
    assert_type(education_map[EducationID.PRIMARY].id, EducationID)
    assert_type(education_map.get(EducationID.PRIMARY), Education[EducationID] | None)
    assert_type(Education(DemoAttributeID(1), "demo").id, DemoAttributeID)


def test_attribute_map_basic_access_and_iteration():
    """
    Test basic access and iteration of GABMAttributeMap.
    """
    did = DemoAttributeID(1)
    dattr = DemoAttribute(did, "demo")
    amap = GABMAttributeMap({did: dattr})

    assert len(amap) == 1
    assert did in amap
    assert amap[did] == dattr
    assert amap.get(did) == dattr
    assert list(amap.keys()) == [did]
    assert list(amap.values()) == [dattr]
    assert list(amap.items()) == [(did, dattr)]
    assert list(amap) == [dattr]


def test_attribute_map_type_checks_for_lookup_and_add():
    """
    Test that GABMAttributeMap raises TypeError for invalid types in lookup and add operations.
    """
    did = DemoAttributeID(1)
    dattr = DemoAttribute(did, "demo")
    amap = GABMAttributeMap({did: dattr})

    with pytest.raises(TypeError):
        _ = amap[1]

    with pytest.raises(TypeError):
        _ = amap.get(1)

    with pytest.raises(TypeError):
        amap.add("not-an-attribute")

    class BadAttr:
        def __init__(self):
            self.id = 1

    with pytest.raises(TypeError):
        amap.add(BadAttr())


def test_attribute_map_add_valid_attribute():
    """
    Test adding a valid attribute to the GABMAttributeMap.
    """
    did1 = DemoAttributeID(1)
    did2 = DemoAttributeID(2)
    dattr1 = DemoAttribute(did1, "one")
    dattr2 = DemoAttribute(did2, "two")
    amap = GABMAttributeMap({did1: dattr1})

    amap.add(dattr2)
    assert len(amap) == 2
    assert amap[did2] == dattr2


def test_attribute_map_preserves_lookup_and_iteration_contract():
    first = DemoAttributeID(1)
    second = DemoAttributeID(2)
    values = {first: DemoAttribute(first, "one")}
    amap = GABMAttributeMap(values)

    assert 1 not in amap
    assert list(amap) == [values[first]]
    assert amap.get(second) is None
    with pytest.raises(KeyError):
        _ = amap[second]
    with pytest.raises(TypeError):
        _ = amap[1]

    values[second] = DemoAttribute(second, "two")
    assert amap[second] is values[second]
    assert EducationMap().get(GenderID.UNKNOWN) is None
    education_map = EducationMap()
    gender = Gender(GenderID.FEMALE, "female")
    education_map.add(gender)
    assert education_map[GenderID.FEMALE] is gender


def test_wealth_map_legacy_and_inherited_interfaces_share_storage():
    wealth_map = WealthMap()
    assert wealth_map[WealthID.UNKNOWN] is wealth_map.wealth_map[WealthID.UNKNOWN]
    assert list(wealth_map) == list(wealth_map.wealth_map.values())

    value = Wealth(WealthID(999), "custom")
    wealth_map.add(value)
    assert wealth_map.wealth_map[value.id] is value

    replacement = {WealthID.UNKNOWN: Wealth(WealthID.UNKNOWN, "replacement")}
    wealth_map.wealth_map = replacement
    assert wealth_map[WealthID.UNKNOWN] is replacement[WealthID.UNKNOWN]
    assert len(wealth_map) == 1


def test_undefined_enum_id_retains_existing_behavior():
    undefined = EducationID(999)
    assert undefined is EducationID(999)
    assert undefined.id == 999
    assert undefined.value == 999
    assert undefined.name is None
    assert undefined not in list(EducationID)
    assert undefined not in EducationMap()
    with pytest.raises(ValueError):
        EducationID("not an integer")
