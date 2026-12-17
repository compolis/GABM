"""
Health module for GABM.
"""

# Standard library imports
from enum import Enum
import logging
from typing import Dict
# Local imports
from gabm.core.id import GABMID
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

    def __init__(self, health_id: int):
        """
        Initialize
        Args:
            health_id (int): The unique identifier for the health attribute.
        """
        super().__init__(health_id)

class Health(GABMAttribute):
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

class HealthMap(GABMAttributeMap):
    """
    A mapping of HealthIds to Health.

    By default, the map is initialized as follows::

        h0 = HealthID(0)
        h1 = HealthID(1)
        h2 = HealthID(2)
        h3 = HealthID(3)
        h4 = HealthID(4)
        h5 = HealthID(5)
        items: Dict[HealthID, Health] = {
            h0: Health(h0, "unknown"),
            h1: Health(h1, "very good"),
            h2: Health(h2, "good"),
            h3: Health(h3, "fair"),
            h4: Health(h4, "bad"),
            h5: Health(h5, "very bad")
        }
        super().__init__(items)
    """
    def __init__(self):
        h0 = HealthID(0)
        h1 = HealthID(1)
        h2 = HealthID(2)
        h3 = HealthID(3)
        h4 = HealthID(4)
        h5 = HealthID(5)
        items: Dict[HealthID, Health] = {
            h0: Health(h0, "unknown"),
            h1: Health(h1, "very good"),
            h2: Health(h2, "good"),
            h3: Health(h3, "fair"),
            h4: Health(h4, "bad"),
            h5: Health(h5, "very bad")
        }
        super().__init__(items)