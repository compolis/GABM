"""
Education module for GABM.

For attributing education levels to people, which can influence their behavior and interactions within the simulation.
"""

# Standard library imports
from enum import Enum
# Local imports
from gabm.abm.attribute import GABMAttributeID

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
