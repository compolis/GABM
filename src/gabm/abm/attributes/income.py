"""
Income module for GABM.
"""

# Standard library imports
from enum import Enum
from typing import TypeVar
# Local imports
from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap

class IncomeID(GABMAttributeID, Enum):
    """
    A unique identifier for an Income attribute.

    Attributes:
        id (int): The unique identifier for the income.
    """
    UNKNOWN = 0
    ZERO_TO_Q1 = 1
    Q1_TO_MEDIAN = 2
    MEDIAN_TO_Q3 = 3
    Q3_TO_TOP_10 = 4
    TOP_10_TO_TOP_1 = 5
    TOP_1_TO_TOP_0_1 = 6
    TOP_0_1_TO_TOP_0_01 = 7
    TOP_0_01_TO_TOP_0_001 = 8
    TOP_0_001 = 9

# Descriptions for each income level
INCOME_DESCRIPTIONS: dict[IncomeID, str] = {
    IncomeID.UNKNOWN: "unknown",
    IncomeID.ZERO_TO_Q1: "zero to q1",
    IncomeID.Q1_TO_MEDIAN: "q1 to median",
    IncomeID.MEDIAN_TO_Q3: "median to q3",
    IncomeID.Q3_TO_TOP_10: "q3 to top 10%",
    IncomeID.TOP_10_TO_TOP_1: "top 10% to top 1%",
    IncomeID.TOP_1_TO_TOP_0_1: "top 1% to top 0.1%",
    IncomeID.TOP_0_1_TO_TOP_0_01: "top 0.1% to top 0.01%",
    IncomeID.TOP_0_01_TO_TOP_0_001: "top 0.01% to top 0.001%",
    IncomeID.TOP_0_001: "top 0.001%",
}


IncomeIDType = TypeVar("IncomeIDType", bound=GABMAttributeID)


class Income(GABMAttribute[IncomeIDType]):
    """
    For representing income.

    Attributes:
        id (IncomeID): Unique identifier for the income.
        description (str): The description of the income.
    """
    def __init__(self, income_id: IncomeIDType, description: str):
        """
        Initialize
        Args:
            income_id (IncomeID): The unique identifier for the income.
            description (str): The description of the income.
        """
        super().__init__(income_id, description)

class IncomeMap(GABMAttributeMap[IncomeID, Income[IncomeID]]):
    """A mapping of IncomeIds to Income.

    Defaults are defined in ``INCOME_DESCRIPTIONS``.
    """
    def __init__(self):
        super().__init__({
            income_id: Income(income_id, description)
            for income_id, description in INCOME_DESCRIPTIONS.items()
        })
