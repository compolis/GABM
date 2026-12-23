"""
Health attribute definitions.
"""

# Standard library imports
from enum import Enum
# Local imports
from gabm.abm.attribute import GABMAttributeID

class HealthID(GABMAttributeID, Enum):
    """
    A unique identifier for a Health attribute.

    Attributes:
        id (int): The unique identifier for the health attribute.
    """
    UNKNOWN = 0
    VERY_GOOD = 1
    GOOD = 2
    FAIR = 3
    BAD = 4
    VERY_BAD = 5

# Descriptions for each health status
HEALTH_DESCRIPTIONS: dict[HealthID, str] = {
    HealthID.UNKNOWN: "unknown",
    HealthID.VERY_GOOD: "very good",
    HealthID.GOOD: "good",
    HealthID.FAIR: "fair",
    HealthID.BAD: "bad",
    HealthID.VERY_BAD: "very bad",
}
