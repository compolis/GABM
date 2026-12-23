"""Trait topics, descriptive catalogs and mutable trait state.

Traits are relatively stable dispositional tendencies, distinct from values
(priorities) and interests (topics of engagement). Stability is a modelling
assumption, not immutability: a person's base traits can change. A person's
perception of a trait is separate from the represented trait itself.
"""

from collections.abc import Mapping
import random

from gabm.abm.attribute import GABMAttributeID


class TraitTopicID(GABMAttributeID):
    """A distinct identifier for a trait topic."""

    def __init__(self, trait_id: int):
        super().__init__(trait_id)


TRAIT_TOPIC_NAMES: dict[TraitTopicID, str] = {
    TraitTopicID(0): "Openness to experience",
    TraitTopicID(1): "Conscientiousness",
    TraitTopicID(2): "Extraversion",
    TraitTopicID(3): "Agreeableness",
    TraitTopicID(4): "Neuroticism",
}

TRAIT_TOPIC_DESCRIPTIONS: dict[TraitTopicID, str] = {
    TraitTopicID(0): "A trait featuring imagination, curiosity, and broad interests.",
    TraitTopicID(1): "A trait featuring organization, self-discipline, and goal-directed behavior.",
    TraitTopicID(2): "A trait featuring sociability, assertiveness, and positive emotionality.",
    TraitTopicID(3): "A trait featuring cooperation, trust, and empathy toward others.",
    TraitTopicID(4): "A trait featuring emotional instability, anxiety, and mood variability.",
}

TRAIT_VALUE_DESCRIPTIONS: dict[int | float, str] = {
    -2: "very low",
    -1: "low",
    0: "neither high nor low",
    1: "high",
    2: "very high",
}


class Trait:
    """A trait about a topic, represented by a numeric value."""

    def __init__(self, trait_topic_id: TraitTopicID, value: int | float):
        self.id = trait_topic_id
        self.value = value

    def __str__(self):
        return f"Trait({self.id}, {self.value})"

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

    @classmethod
    def random_profile(
        cls,
        seed: int | None = None,
        topic_ids: list[TraitTopicID] | None = None,
        value_choices: list[int] | None = None,
    ) -> dict[TraitTopicID, "Trait"]:
        """Generate a reproducible profile, using Big Five topics by default."""
        rng = random if seed is None else random.Random(seed)
        topic_ids = (
            [TraitTopicID(topic_id) for topic_id in range(5)]
            if topic_ids is None else list(topic_ids)
        )
        value_choices = [-2, -1, 0, 1, 2] if value_choices is None else list(value_choices)
        return {topic_id: cls(topic_id, rng.choice(value_choices)) for topic_id in topic_ids}
