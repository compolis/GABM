"""
Education module for GABM.

For attributing education levels to people, which can influence their behavior and interactions within the simulation.
"""

# Standard library imports
from enum import Enum
from typing import TypeVar
# Local imports
from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap

class EducationID(GABMAttributeID, Enum):
    """
    Identifier for Education attributes.

    Attributes:
        id (int): The unique identifier.
    """
    UNKNOWN = 0
    PRIMARY = 1
    SECONDARY = 2
    COLLEGE = 3
    UNIVERSITY = 4
    DOCTORATE = 5

# Descriptions for each education level
EDUCATION_DESCRIPTIONS: dict[EducationID, str] = {
    EducationID.UNKNOWN: "unknown",
    EducationID.PRIMARY: "primary",
    EducationID.SECONDARY: "secondary",
    EducationID.COLLEGE: "college",
    EducationID.UNIVERSITY: "university",
    EducationID.DOCTORATE: "doctorate",
}


EducationIDType = TypeVar("EducationIDType", bound=GABMAttributeID)


class Education(GABMAttribute[EducationIDType]):
    """
    For representing education attributes.

    Attributes:
        id (EducationID): Unique identifier for the education attribute.
        description (str): The description of the education attribute.
    """
    def __init__(self, education_id: EducationIDType, description: str):
        """
        Initialize
        Args:
            education_id (EducationID): The unique identifier for the education attribute.
            description (str): The description of the education attribute.
        """
        super().__init__(education_id, description)

class EducationMap(GABMAttributeMap[EducationID, Education[EducationID]]):
    """
    A mapping of EducationIDs to Education.

    Defaults are defined in ``EDUCATION_DESCRIPTIONS``.
    """
    def __init__(self):
        super().__init__({
            education_id: Education(education_id, description)
            for education_id, description in EDUCATION_DESCRIPTIONS.items()
        })