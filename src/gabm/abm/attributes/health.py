"""
Health module for GABM.
"""

# Standard library imports
from enum import Enum
# Local imports
from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap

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


class Health(GABMAttribute[HealthID]):
    """
    For representing health.

    Attributes:
        id (HealthID): Unique identifier for the health.
        description (str): The description of the health.
    """
    def __init__(self, health_id: HealthID, description: str):
        """
        Initialize
        Args:
            health_id (HealthID): The unique identifier for the self reported health status.
            description (str): The description of the self reported health status.
        """
        super().__init__(health_id, description)

class HealthMap(GABMAttributeMap[HealthID, Health]):
    """A mapping of HealthIds to Health.

    Defaults are defined in ``HEALTH_DESCRIPTIONS``.
    """
    def __init__(self):
        super().__init__({
            health_id: Health(health_id, description)
            for health_id, description in HEALTH_DESCRIPTIONS.items()
        })
