"""Compatibility tests for the default categorical attribute descriptions."""

import pytest

from gabm.abm.attributes.education import EDUCATION_DESCRIPTIONS, EducationID
from gabm.abm.attributes.employment import EMPLOYMENT_DESCRIPTIONS, EmploymentID, EmploymentMap
from gabm.abm.attributes.gender import GenderID
from gabm.abm.attributes.region import REGION_DESCRIPTIONS, RegionID, RegionMap


@pytest.mark.parametrize(
    ("id_type", "descriptions", "map_type", "expected"),
    [
        (EmploymentID, EMPLOYMENT_DESCRIPTIONS, EmploymentMap, [
            ("UNKNOWN", "unknown"), ("EMPLOYED_FULL_TIME", "employed full time"),
            ("EMPLOYED_PART_TIME", "employed part time"), ("UNEMPLOYED", "unemployed"),
            ("STUDENT", "student"), ("RETIRED", "retired"),
            ("ECONOMICALLY_INACTIVE", "economically inactive"),
        ]),
        (RegionID, REGION_DESCRIPTIONS, RegionMap, [
            ("UNKNOWN", "unknown"), ("NORTH_WEST", "north-west"), ("NORTH", "north"),
            ("NORTH_EAST", "north-east"), ("WEST", "west"), ("CENTRAL", "central"),
            ("EAST", "east"), ("SOUTH_WEST", "south-west"), ("SOUTH", "south"),
            ("SOUTH_EAST", "south-east"),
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

    entries = map_type()
    assert list(entries.keys()) == members
    for member, (_, description) in zip(members, expected):
        assert entries[member].id is member
        assert entries[member].description == description
        assert id_type(member.id) is member

    another_entries = map_type()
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
        EDUCATION_DESCRIPTIONS[GenderID.UNKNOWN]
