"""
Wealth module for GABM.
"""

# Standard library imports
from enum import Enum
# Local imports
from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap

class WealthID(GABMAttributeID, Enum):
    """
    A unique identifier for a Wealth attribute.

    Attributes:
        wealth_id (int): The unique identifier for the wealth attribute.
    """
    UNKNOWN = 0
    NEGATIVE = 1
    ZERO_TO_Q1 = 2
    Q1_TO_MEDIAN = 3
    MEDIAN_TO_Q3 = 4
    Q3_TO_TOP_10 = 5
    TOP_10_TO_TOP_1 = 6
    TOP_1_TO_TOP_0_1 = 7
    TOP_0_1_TO_TOP_0_01 = 8
    TOP_0_01_TO_TOP_0_001 = 9
    TOP_0_001 = 10

# Descriptions for each wealth level
WEALTH_DESCRIPTIONS: dict[WealthID, str] = {
    WealthID.UNKNOWN: "unknown",
    WealthID.NEGATIVE: "negative",
    WealthID.ZERO_TO_Q1: "zero to q1",
    WealthID.Q1_TO_MEDIAN: "q1 to median",
    WealthID.MEDIAN_TO_Q3: "median to q3",
    WealthID.Q3_TO_TOP_10: "q3 to top 10%",
    WealthID.TOP_10_TO_TOP_1: "top 10% to top 1%",
    WealthID.TOP_1_TO_TOP_0_1: "top 1% to top 0.1%",
    WealthID.TOP_0_1_TO_TOP_0_01: "top 0.1% to top 0.01%",
    WealthID.TOP_0_01_TO_TOP_0_001: "top 0.01% to top 0.001%",
    WealthID.TOP_0_001: "top 0.001%",
}


class Wealth(GABMAttribute[WealthID]):
    """
    For representing wealth.

    Attributes:
        id (WealthID): Unique identifier for the wealth.
        description (str): The description of the wealth.
    """
    def __init__(self, wealth_id: WealthID, description: str):
        """
        Initialize
        Args:
            wealth_id (WealthID): The unique identifier for the wealth.
            description (str): The description of the wealth.
        """
        self.id = wealth_id
        self.description = description

class WealthMap(GABMAttributeMap[WealthID, Wealth]):
    """A mapping of WealthIds to Wealth.

    Defaults are defined in ``WEALTH_DESCRIPTIONS``.
    """
    def __init__(self):
        super().__init__({
            wealth_id: Wealth(wealth_id, description)
            for wealth_id, description in WEALTH_DESCRIPTIONS.items()
        })

    @property
    def wealth_map(self) -> dict[WealthID, Wealth]:
        """The underlying map, retained for compatibility."""
        return self._map

    @wealth_map.setter
    def wealth_map(self, items: dict[WealthID, Wealth]) -> None:
        self._map = items
