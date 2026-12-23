"""
Wealth module for GABM.
"""

# Standard library imports
from enum import Enum
# Local imports
from gabm.abm.attribute import GABMAttributeID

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
