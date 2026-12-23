"""Opinion topics and mutable opinion state.

An opinion is a position or judgment about a topic. It can overlap with a
belief (what an agent takes to be true) or an attitude (an evaluation or
orientation). These are working modelling distinctions, not fixed categories.
The current ``Opinion`` stores a numeric value for a topic; it does not
represent a holder, a subject agent, or recursively nested opinions itself.
"""

from collections.abc import Mapping

from gabm.abm.attribute import GABMAttributeID


class OpinionTopicID(GABMAttributeID):
    """A distinct identifier for an opinion topic."""

    def __init__(self, opinion_topic_id: int):
        super().__init__(opinion_topic_id)


class Opinion:
    """An opinion about a topic, represented by a numeric value."""

    def __init__(self, opinion_topic_id: OpinionTopicID, value: int | float):
        self.id = opinion_topic_id
        self.value = value

    def __str__(self):
        return f"Opinion({self.id}, {self.value})"

    def __repr__(self):
        return self.__str__()

    def get_description(
        self, descriptions: Mapping[int | float, str] | None = None
    ) -> str | None:
        """Return the exact value's description, if one is supplied."""
        return None if descriptions is None else descriptions.get(self.value)

    def get_value(self) -> int | float:
        return self.value

    def set_value(self, value: int | float):
        self.value = value
