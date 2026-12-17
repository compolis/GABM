"""
Region module for GABM.

For attributing regions to agents, which can influence their behavior and interactions within the simulation.
"""


# Standard library imports
from enum import Enum
import logging
from typing import Dict
# Local imports
from gabm.core.id import GABMID
from gabm.abm.attribute import GABMAttributeID, GABMAttribute, GABMAttributeMap

class RegionID(GABMAttributeID, Enum):
    """
    A unique identifier for a Region attribute.

    Attributes:
        id (int): The unique identifier for the region attribute.
    """
    UNKNOWN = 0
    NORTH_WEST = 1
    NORTH = 2
    NORTH_EAST = 3
    WEST = 4
    CENTRAL = 5
    EAST = 6
    SOUTH_WEST = 7
    SOUTH = 8
    SOUTH_EAST = 9

    def __init__(self, region_id: int):
        """
        Initialize
        Args:
            region_id (int): The unique identifier for the region attribute.
        """
        super().__init__(region_id)

class Region(GABMAttribute):
    """
    A Region.

    Attributes:
        id (RegionID): Unique identifier for the region.
        description (str): The description of the region.
    """
    def __init__(self, region_id: RegionID, description: str):
        """
        Initialize
        Args:
            region_id (RegionID): The unique identifier for the region.
            description (str): The description of the region.
        """
        super().__init__(region_id, description)

class RegionMap(GABMAttributeMap):
    """
    A mapping of RegionIds to Region.

    By default, the map is initialized as follows::

        items: Dict[RegionID, Region] = {
            RegionID.UNKNOWN: Region(RegionID.UNKNOWN, "unknown"),
            RegionID.NORTH_WEST: Region(RegionID.NORTH_WEST, "north-west"),
            RegionID.NORTH: Region(RegionID.NORTH, "north"),
            RegionID.NORTH_EAST: Region(RegionID.NORTH_EAST, "north-east"),
            RegionID.WEST: Region(RegionID.WEST, "west"),
            RegionID.CENTRAL: Region(RegionID.CENTRAL, "central"),
            RegionID.EAST: Region(RegionID.EAST, "east"),
            RegionID.SOUTH_WEST: Region(RegionID.SOUTH_WEST, "south-west"),
            RegionID.SOUTH: Region(RegionID.SOUTH, "south"),
            RegionID.SOUTH_EAST: Region(RegionID.SOUTH_EAST, "south-east")
        }
        super().__init__(items)
    """
    def __init__(self):
        """
        Initialize the Regions object.
        """
        items: Dict[RegionID, Region] = {
            RegionID.UNKNOWN: Region(RegionID.UNKNOWN, "unknown"),
            RegionID.NORTH_WEST: Region(RegionID.NORTH_WEST, "north-west"),
            RegionID.NORTH: Region(RegionID.NORTH, "north"),
            RegionID.NORTH_EAST: Region(RegionID.NORTH_EAST, "north-east"),
            RegionID.WEST: Region(RegionID.WEST, "west"),
            RegionID.CENTRAL: Region(RegionID.CENTRAL, "central"),
            RegionID.EAST: Region(RegionID.EAST, "east"),
            RegionID.SOUTH_WEST: Region(RegionID.SOUTH_WEST, "south-west"),
            RegionID.SOUTH: Region(RegionID.SOUTH, "south"),
            RegionID.SOUTH_EAST: Region(RegionID.SOUTH_EAST, "south-east")
        }
        super().__init__(items)