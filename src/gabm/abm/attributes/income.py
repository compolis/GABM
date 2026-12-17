"""
Income module for GABM.
"""

# Standard library imports
from enum import Enum
import logging
from typing import Dict
# Local imports
from gabm.core.id import GABMID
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

    def __init__(self, income_id: int):
        """
        Initialize
        Args:
            income_id (int): The unique identifier for the income.
        """
        super().__init__(income_id)

class Income(GABMAttribute):
    """
    For representing income.

    Attributes:
        id (IncomeID): Unique identifier for the income.
        description (str): The description of the income.
    """
    def __init__(self, income_id: IncomeID, description: str):
        """
        Initialize
        Args:
            income_id (IncomeID): The unique identifier for the income.
            description (str): The description of the income.
        """
        super().__init__(income_id, description)

class IncomeMap(GABMAttributeMap):
    """
    A mapping of IncomeIds to Income.

    By default, the map is initialized as follows::

        items: Dict[IncomeID, Income] = {
            IncomeID.UNKNOWN: Income(IncomeID.UNKNOWN, "unknown"),
            IncomeID.ZERO_TO_Q1: Income(IncomeID.ZERO_TO_Q1, "zero to q1"),
            IncomeID.Q1_TO_MEDIAN: Income(IncomeID.Q1_TO_MEDIAN, "q1 to median"),
            IncomeID.MEDIAN_TO_Q3: Income(IncomeID.MEDIAN_TO_Q3, "median to q3"),
            IncomeID.Q3_TO_TOP_10: Income(IncomeID.Q3_TO_TOP_10, "q3 to top 10%"),
            IncomeID.TOP_10_TO_TOP_1: Income(IncomeID.TOP_10_TO_TOP_1, "top 10% to top 1%"),
            IncomeID.TOP_1_TO_TOP_0_1: Income(IncomeID.TOP_1_TO_TOP_0_1, "top 1% to top 0.1%"),
            IncomeID.TOP_0_1_TO_TOP_0_01: Income(IncomeID.TOP_0_1_TO_TOP_0_01, "top 0.1% to top 0.01%"),
            IncomeID.TOP_0_01_TO_TOP_0_001: Income(IncomeID.TOP_0_01_TO_TOP_0_001, "top 0.01% to top 0.001%"),
            IncomeID.TOP_0_001: Income(IncomeID.TOP_0_001, "top 0.001%")
        }
    """
    def __init__(self):
        """
        Initialize the IncomeMap object.
        """
        items: Dict[IncomeID, Income] = {
            IncomeID.UNKNOWN: Income(IncomeID.UNKNOWN, "unknown"),
            IncomeID.ZERO_TO_Q1: Income(IncomeID.ZERO_TO_Q1, "zero to q1"),
            IncomeID.Q1_TO_MEDIAN: Income(IncomeID.Q1_TO_MEDIAN, "q1 to median"),
            IncomeID.MEDIAN_TO_Q3: Income(IncomeID.MEDIAN_TO_Q3, "median to q3"),
            IncomeID.Q3_TO_TOP_10: Income(IncomeID.Q3_TO_TOP_10, "q3 to top 10%"),
            IncomeID.TOP_10_TO_TOP_1: Income(IncomeID.TOP_10_TO_TOP_1, "top 10% to top 1%"),
            IncomeID.TOP_1_TO_TOP_0_1: Income(IncomeID.TOP_1_TO_TOP_0_1, "top 1% to top 0.1%"),
            IncomeID.TOP_0_1_TO_TOP_0_01: Income(IncomeID.TOP_0_1_TO_TOP_0_01, "top 0.1% to top 0.01%"),
            IncomeID.TOP_0_01_TO_TOP_0_001: Income(IncomeID.TOP_0_01_TO_TOP_0_001, "top 0.01% to top 0.001%"),
            IncomeID.TOP_0_001: Income(IncomeID.TOP_0_001, "top 0.001%")
        }
        super().__init__(items)