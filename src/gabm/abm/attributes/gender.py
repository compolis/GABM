"""
Gender module for GABM.
"""


# Standard library imports
from enum import Enum
# Local imports
from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap

class GenderID(GABMAttributeID, Enum):
    """
    A unique identifier for a Gender attribute.

    Attributes:
        id (int): The unique identifier for the gender.
    """
    UNKNOWN = 0
    FEMALE = 1
    MALE = 2
    NON_BINARY = 3

# Descriptions for each gender
GENDER_DESCRIPTIONS: dict[GenderID, str] = {
    GenderID.UNKNOWN: "unknown",
    GenderID.FEMALE: "female",
    GenderID.MALE: "male",
    GenderID.NON_BINARY: "non-binary",
}


class Gender(GABMAttribute[GenderID]):
    """
    A Gender.

    Attributes:
        id (GenderID): Unique identifier for the gender.
        description (str): The description of the gender.
    """
    def __init__(self, gender_id: GenderID, description: str):
        """
        Initialize
        Args:
            gender_id (GenderID): The unique identifier for the gender.
            description (str): The description of the gender.
        """
        super().__init__(gender_id, description)

class GenderMap(GABMAttributeMap[GenderID, Gender]):
    """A mapping of GenderIds to Genders.

    Defaults are defined in ``GENDER_DESCRIPTIONS``.
    """
    def __init__(self):
        super().__init__({
            gender_id: Gender(gender_id, description)
            for gender_id, description in GENDER_DESCRIPTIONS.items()
        })
    