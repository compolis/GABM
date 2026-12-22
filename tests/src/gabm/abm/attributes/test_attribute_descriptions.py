"""Compatibility tests for the default categorical attribute descriptions."""

import pytest

from gabm.abm.attributes.education import EDUCATION_DESCRIPTIONS, EducationID, EducationMap
from gabm.abm.attributes.employment import EMPLOYMENT_DESCRIPTIONS, EmploymentID, EmploymentMap
from gabm.abm.attributes.gender import GENDER_DESCRIPTIONS, GenderID, GenderMap
from gabm.abm.attributes.health import HEALTH_DESCRIPTIONS, HealthID, HealthMap
from gabm.abm.attributes.income import INCOME_DESCRIPTIONS, IncomeID, IncomeMap
from gabm.abm.attributes.region import REGION_DESCRIPTIONS, RegionID, RegionMap
from gabm.abm.attributes.wealth import WEALTH_DESCRIPTIONS, WealthID, WealthMap


@pytest.mark.parametrize(
    ("id_type", "descriptions", "map_type", "expected"),
    [
        (EducationID, EDUCATION_DESCRIPTIONS, EducationMap, [
            ("UNKNOWN", "unknown"), ("PRIMARY", "primary"), ("SECONDARY", "secondary"),
            ("COLLEGE", "college"), ("UNIVERSITY", "university"), ("DOCTORATE", "doctorate"),
        ]),
        (EmploymentID, EMPLOYMENT_DESCRIPTIONS, EmploymentMap, [
            ("UNKNOWN", "unknown"), ("EMPLOYED_FULL_TIME", "employed full time"),
            ("EMPLOYED_PART_TIME", "employed part time"), ("UNEMPLOYED", "unemployed"),
            ("STUDENT", "student"), ("RETIRED", "retired"),
            ("ECONOMICALLY_INACTIVE", "economically inactive"),
        ]),
        (GenderID, GENDER_DESCRIPTIONS, GenderMap, [
            ("UNKNOWN", "unknown"), ("FEMALE", "female"), ("MALE", "male"),
            ("NON_BINARY", "non-binary"),
        ]),
        (HealthID, HEALTH_DESCRIPTIONS, HealthMap, [
            ("UNKNOWN", "unknown"), ("VERY_GOOD", "very good"), ("GOOD", "good"),
            ("FAIR", "fair"), ("BAD", "bad"), ("VERY_BAD", "very bad"),
        ]),
        (IncomeID, INCOME_DESCRIPTIONS, IncomeMap, [
            ("UNKNOWN", "unknown"), ("ZERO_TO_Q1", "zero to q1"),
            ("Q1_TO_MEDIAN", "q1 to median"), ("MEDIAN_TO_Q3", "median to q3"),
            ("Q3_TO_TOP_10", "q3 to top 10%"), ("TOP_10_TO_TOP_1", "top 10% to top 1%"),
            ("TOP_1_TO_TOP_0_1", "top 1% to top 0.1%"),
            ("TOP_0_1_TO_TOP_0_01", "top 0.1% to top 0.01%"),
            ("TOP_0_01_TO_TOP_0_001", "top 0.01% to top 0.001%"),
            ("TOP_0_001", "top 0.001%"),
        ]),
        (RegionID, REGION_DESCRIPTIONS, RegionMap, [
            ("UNKNOWN", "unknown"), ("NORTH_WEST", "north-west"), ("NORTH", "north"),
            ("NORTH_EAST", "north-east"), ("WEST", "west"), ("CENTRAL", "central"),
            ("EAST", "east"), ("SOUTH_WEST", "south-west"), ("SOUTH", "south"),
            ("SOUTH_EAST", "south-east"),
        ]),
        (WealthID, WEALTH_DESCRIPTIONS, WealthMap, [
            ("UNKNOWN", "unknown"), ("NEGATIVE", "negative"), ("ZERO_TO_Q1", "zero to q1"),
            ("Q1_TO_MEDIAN", "q1 to median"), ("MEDIAN_TO_Q3", "median to q3"),
            ("Q3_TO_TOP_10", "q3 to top 10%"), ("TOP_10_TO_TOP_1", "top 10% to top 1%"),
            ("TOP_1_TO_TOP_0_1", "top 1% to top 0.1%"),
            ("TOP_0_1_TO_TOP_0_01", "top 0.1% to top 0.01%"),
            ("TOP_0_01_TO_TOP_0_001", "top 0.01% to top 0.001%"),
            ("TOP_0_001", "top 0.001%"),
        ]),
    ],
)
def test_default_descriptions_preserve_ids_and_entries(id_type, descriptions, map_type, expected):
    members = list(id_type)
    assert [(member.name, member.id) for member in members] == [
        (name, value) for value, (name, _) in enumerate(expected)
    ]
    assert list(descriptions.items()) == [
        (member, description) for member, (_, description) in zip(members, expected)
    ]

    attribute_map = map_type()
    # WealthMap historically exposes wealth_map rather than the base map interface.
    entries = attribute_map.wealth_map if map_type is WealthMap else attribute_map
    assert list(entries.keys()) == members
    for member, (_, description) in zip(members, expected):
        assert entries[member].id is member
        assert entries[member].description == description
        assert id_type(member.id) is member

    another_map = map_type()
    another_entries = another_map.wealth_map if map_type is WealthMap else another_map
    assert entries[members[0]] is not another_entries[members[0]]
    entries[members[0]].description = "changed"
    assert another_entries[members[0]].description == expected[0][1]

    undefined = id_type(999)
    assert undefined.id == 999
    assert undefined.name is None
    assert undefined not in entries


def test_distinct_id_domains_remain_unequal():
    assert EducationID.UNKNOWN != GenderID.UNKNOWN
    assert GenderID.UNKNOWN != EducationID.UNKNOWN
    with pytest.raises(KeyError):
        EducationMap()[GenderID.UNKNOWN]
