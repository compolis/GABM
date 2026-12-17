"""
Generic attribute base classes for GABM.
"""

# Standard library imports
import logging
from typing import Dict, TypeVar, Generic
# Local imports
from gabm.core.id import GABMID

class GABMAttributeID(GABMID):
    """
    Identifier for GABM attributes.

    Attributes:
        id (int): The unique identifier.
    """
    def __init__(self, attribute_id: int):
        """
        Initialize.

        Args:
            attribute_id:
                Unique identifier value for the attribute.
        """
        super().__init__(attribute_id)

    def __str__(self):
        """
        Return:
            A string representation.
        """
        return f"{self.__class__.__name__}({self.id})"

    @classmethod
    def _missing_(cls, value):
        """
        Support enum-backed subclasses with ad hoc integer IDs.

        For Enum subclasses of this base class, this preserves historic behavior
        where calling ``SomeID(n)`` for an undefined ``n`` still returns a valid
        identifier object instead of raising ``ValueError``.
        """
        if not isinstance(value, int):
            return None

        member = object.__new__(cls)
        member._name_ = None
        member._value_ = value
        member.id = value
        cls._value2member_map_[value] = member
        return member

class GABMAttribute:
    """
    Generic base class for attributes (e.g., Gender, Health).

    Attributes:
        id: Unique identifier object (e.g., GenderID, HealthID).
        description (str): Description of the attribute.
    """
    def __init__(self, id: GABMID, description: str):
        self.id = id
        self.description = description

    def __str__(self):
        """
        Return:
            A string representation.
        """
        return f"{self.__class__.__name__}(id={self.id}, description='{self.description}')"

    def __repr__(self):
        """
        Return:
            Official string representation.
        """
        return self.__str__()

class GABMAttributeMap:
    """
    Generic base class for attribute maps (e.g., GenderMap, HealthMap).

    Attributes:
        _map (dict): Mapping from ID objects to attribute instances.
    """
    def __init__(self, items: dict[GABMID, GABMAttribute]):
        """
        Initialize.
        
        Args:
            items (dict[GABMID, GABMAttribute]): A dictionary mapping GABMID objects to GABMAttribute instances.
        """
        self._map: Dict[GABMID, T] = items

    T = TypeVar('T', bound=GABMAttribute)

    def __str__(self):
        """
        Return:
            A string representation.
        """
        return f"{self.__class__.__name__}({self._map})"

    def __repr__(self):
        """
        Return:
            A string representation.
        """
        return self.__str__()

    def __iter__(self):
        """
        Return:
            An iterator over the attribute instances in the map.
        """
        return iter(self._map.values())

    def __len__(self):
        """
        Return:
            The number of attributes in the map.
        """
        return len(self._map)

    def __contains__(self, id_obj):
        """
        Return True if the ID object is a key in the map.
        """
        return id_obj in self._map

    def __getitem__(self, id_obj):
        """
        Override the [] operator to allow direct access to attributes by their ID objects.
        
        Return:
            The attribute instance for the given ID object.
        
        Raises:
            KeyError: If the ID object is not found in the map.
        
        """
        if not isinstance(id_obj, GABMID):
            raise TypeError(f"Key must be a GABMID, got {type(id_obj)}")
        return self._map[id_obj]

    def keys(self):
        """
        Return:
            An iterable of the ID objects in the map.
        """
        return self._map.keys()

    def values(self):
        """
        Return:
            An iterable of the attribute instances in the map.
        """
        return self._map.values()

    def items(self):
        """
        Return:
            An iterable of (ID object, attribute instance) pairs in the map.
        """
        return self._map.items()

    def get(self, id: GABMID):
        """
        Return:
            The attribute instance for the given ID object, or None if not found.
        """
        if not isinstance(id, GABMID):
            raise TypeError(f"Key must be a GABMID, got {type(id)}")
        return self._map.get(id)

    def add(self, attr: GABMAttribute):
        """
        Add an attribute to the map.

        Args:
            attr: An instance of an attribute (e.g., Gender, Health).
        """
        if not isinstance(attr, GABMAttribute):
            raise TypeError(f"Value must be an GABMAttribute, got {type(attr)}")
        if not isinstance(attr.id, GABMID):
            raise TypeError(f"Attribute id must be a GABMID, got {type(attr.id)}")
        self._map[attr.id] = attr
