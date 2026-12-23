"""
Gender attribute definitions.
"""

# Standard library imports
from enum import Enum
# Local imports
from gabm.abm.attribute import GABMAttributeID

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