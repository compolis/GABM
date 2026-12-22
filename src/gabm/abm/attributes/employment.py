"""
Employment module for GABM.

For attributing employment status to people, which can influence their behavior and interactions within the simulation.
"""

# Standard library imports
from enum import Enum
# Local imports
from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap

class EmploymentID(GABMAttributeID, Enum):
    """
    A unique identifier for an Employment attribute.

    Attributes:
        id (int): The unique identifier for the employment class instance.
    """
    UNKNOWN = 0
    EMPLOYED_FULL_TIME = 1
    EMPLOYED_PART_TIME = 2
    UNEMPLOYED = 3
    STUDENT = 4
    RETIRED = 5
    ECONOMICALLY_INACTIVE = 6

# Descriptions for each employment status
EMPLOYMENT_DESCRIPTIONS: dict[EmploymentID, str] = {
    EmploymentID.UNKNOWN: "unknown",
    EmploymentID.EMPLOYED_FULL_TIME: "employed full time",
    EmploymentID.EMPLOYED_PART_TIME: "employed part time",
    EmploymentID.UNEMPLOYED: "unemployed",
    EmploymentID.STUDENT: "student",
    EmploymentID.RETIRED: "retired",
    EmploymentID.ECONOMICALLY_INACTIVE: "economically inactive",
}


class Employment(GABMAttribute[EmploymentID]):
    """
    Employment class.

    Attributes:
        id (EmploymentID): Unique identifier for the employment.
        description (str): The description of the employment.
    """
    def __init__(self, employment_id: EmploymentID, description: str):
        """
        Initialize
        Args:
            employment_id (EmploymentID): The unique identifier for the employment.
            description (str): The description of the employment.
        """
        super().__init__(employment_id, description)

class EmploymentMap(GABMAttributeMap[EmploymentID, Employment]):
    """A mapping of EmploymentIDs to Employment.

    Defaults are defined in ``EMPLOYMENT_DESCRIPTIONS``.
    """
    def __init__(self):
        super().__init__({
            employment_id: Employment(employment_id, description)
            for employment_id, description in EMPLOYMENT_DESCRIPTIONS.items()
        })
