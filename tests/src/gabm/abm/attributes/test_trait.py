"""Tests for trait topics, descriptions and state."""

import random

import pytest

from gabm.abm.attributes.gender import GenderID
from gabm.abm.attributes.trait import (
    TRAIT_TOPIC_DESCRIPTIONS,
    TRAIT_TOPIC_NAMES,
    TRAIT_VALUE_DESCRIPTIONS,
    Trait,
    TraitTopicID,
)
from gabm.core.id import GABMID


def test_trait_topic_id():
    topic = TraitTopicID(0)
    assert str(topic) == "TraitTopicID(0)"
    assert topic == TraitTopicID(0)
    assert topic != TraitTopicID(1)
    assert topic != GenderID(0)
    assert topic != GABMID(0)


def test_default_topic_catalogs():
    assert [topic.id for topic in TRAIT_TOPIC_NAMES] == [0, 1, 2, 3, 4]
    assert list(TRAIT_TOPIC_NAMES) == list(TRAIT_TOPIC_DESCRIPTIONS)
    assert list(TRAIT_TOPIC_NAMES.values()) == [
        "Openness to experience", "Conscientiousness", "Extraversion",
        "Agreeableness", "Neuroticism",
    ]
    assert list(TRAIT_TOPIC_DESCRIPTIONS.values()) == [
        "A trait featuring imagination, curiosity, and broad interests.",
        "A trait featuring organization, self-discipline, and goal-directed behavior.",
        "A trait featuring sociability, assertiveness, and positive emotionality.",
        "A trait featuring cooperation, trust, and empathy toward others.",
        "A trait featuring emotional instability, anxiety, and mood variability.",
    ]


def test_trait_numeric_values_and_external_descriptions():
    trait = Trait(TraitTopicID(0), 2)
    assert trait.get_value() == 2
    assert trait.get_description() is None
    assert trait.get_description(TRAIT_VALUE_DESCRIPTIONS) == "very high"
    trait.set_value(1.5)
    assert trait.get_description(TRAIT_VALUE_DESCRIPTIONS) is None
    custom = {1.5: "custom"}
    assert trait.get_description(custom) == "custom"
    custom[1.5] = "changed"
    assert trait.get_description(custom) == "changed"
    trait.set_value(-9)
    assert trait.get_value() == -9
    assert trait.get_description(custom) is None
    assert str(trait) == repr(trait)


def test_random_profile_preserves_seeded_values_and_order():
    profile = Trait.random_profile(seed=2026)
    assert [(topic.id, trait.value) for topic, trait in profile.items()] == [
        (0, -2), (1, 0), (2, 2), (3, 2), (4, -2),
    ]
    custom = Trait.random_profile(
        seed=42, topic_ids=[TraitTopicID(101), TraitTopicID(103)],
        value_choices=[-4, 0, 7],
    )
    assert [(topic.id, trait.value) for topic, trait in custom.items()] == [
        (101, 7), (103, -4),
    ]
    assert custom[TraitTopicID(101)].get_description(TRAIT_VALUE_DESCRIPTIONS) is None


def test_random_profile_uses_global_rng_and_rejects_empty_choices():
    state = random.getstate()
    try:
        random.seed(42)
        first = [trait.value for trait in Trait.random_profile().values()]
        random.seed(42)
        assert [trait.value for trait in Trait.random_profile().values()] == first
    finally:
        random.setstate(state)
    with pytest.raises(IndexError):
        Trait.random_profile(seed=1, value_choices=[])
