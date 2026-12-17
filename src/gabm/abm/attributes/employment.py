"""
Employment module for GABM.

For attributing employment status to people, which can influence their behavior and interactions within the simulation.
"""

# Standard library imports
from enum import Enum
import logging
from typing import Dict
# Local imports
from gabm.core.id import GABMID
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

    def __init__(self, employment_id: int):
        """
        Initialize
        Args:
            employment_id (int): The unique identifier for the employment class instance.
        """
        super().__init__(employment_id)

class Employment(GABMAttribute):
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

class EmploymentMap(GABMAttributeMap):
    """
    A mapping of EmploymentIds to Employment.

    By default, the map is initialized as follows::

        items = {
            EmploymentID.UNKNOWN: Employment(EmploymentID.UNKNOWN, "unknown"),
            EmploymentID.EMPLOYED_FULL_TIME: Employment(EmploymentID.EMPLOYED_FULL_TIME, "employed full time"),
            EmploymentID.EMPLOYED_PART_TIME: Employment(EmploymentID.EMPLOYED_PART_TIME, "employed part time"),
            EmploymentID.UNEMPLOYED: Employment(EmploymentID.UNEMPLOYED, "unemployed"),
            EmploymentID.STUDENT: Employment(EmploymentID.STUDENT, "student"),
            EmploymentID.RETIRED: Employment(EmploymentID.RETIRED, "retired"),
            EmploymentID.ECONOMICALLY_INACTIVE: Employment(EmploymentID.ECONOMICALLY_INACTIVE, "economically inactive")
        }
        super().__init__(items)

    """
    def __init__(self):
        items = {
            EmploymentID.UNKNOWN: Employment(EmploymentID.UNKNOWN, "unknown"),
            EmploymentID.EMPLOYED_FULL_TIME: Employment(EmploymentID.EMPLOYED_FULL_TIME, "employed full time"),
            EmploymentID.EMPLOYED_PART_TIME: Employment(EmploymentID.EMPLOYED_PART_TIME, "employed part time"),
            EmploymentID.UNEMPLOYED: Employment(EmploymentID.UNEMPLOYED, "unemployed"),
            EmploymentID.STUDENT: Employment(EmploymentID.STUDENT, "student"),
            EmploymentID.RETIRED: Employment(EmploymentID.RETIRED, "retired"),
            EmploymentID.ECONOMICALLY_INACTIVE: Employment(EmploymentID.ECONOMICALLY_INACTIVE, "economically inactive")
        }
        super().__init__(items)