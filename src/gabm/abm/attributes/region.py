"""
Region module for GABM.

For attributing regions to agents, which can influence their behavior and interactions within the simulation.
"""


# Standard library imports
from enum import Enum
from typing import TypeVar
# Local imports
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

# Descriptions for each region
REGION_DESCRIPTIONS: dict[RegionID, str] = {
    RegionID.UNKNOWN: "unknown",
    RegionID.NORTH_WEST: "north-west",
    RegionID.NORTH: "north",
    RegionID.NORTH_EAST: "north-east",
    RegionID.WEST: "west",
    RegionID.CENTRAL: "central",
    RegionID.EAST: "east",
    RegionID.SOUTH_WEST: "south-west",
    RegionID.SOUTH: "south",
    RegionID.SOUTH_EAST: "south-east",
}


RegionIDType = TypeVar("RegionIDType", bound=GABMAttributeID)


class Region(GABMAttribute[RegionIDType]):
    """
    A Region.

    Attributes:
        id (RegionID): Unique identifier for the region.
        description (str): The description of the region.
    """
    def __init__(self, region_id: RegionIDType, description: str):
        """
        Initialize
        Args:
            region_id (RegionID): The unique identifier for the region.
            description (str): The description of the region.
        """
        super().__init__(region_id, description)

class RegionMap(GABMAttributeMap[RegionID, Region[RegionID]]):
    """A mapping of RegionIds to Region.

    Defaults are defined in ``REGION_DESCRIPTIONS``.
    """
    def __init__(self):
        super().__init__({
            region_id: Region(region_id, description)
            for region_id, description in REGION_DESCRIPTIONS.items()
        })
