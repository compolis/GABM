"""Tests for opinion topics and state."""

from gabm.abm.attributes.gender import GenderID
from gabm.abm.attributes.opinion import Opinion, OpinionTopicID
from gabm.core.id import GABMID


def test_opinion_topic_id():
    topic = OpinionTopicID(0)
    assert str(topic) == "OpinionTopicID(0)"
    assert topic == OpinionTopicID(0)
    assert topic != OpinionTopicID(1)
    assert topic != GenderID(0)
    assert topic != GABMID(0)


def test_opinion_values_and_optional_descriptions():
    topic = OpinionTopicID(0)
    opinion = Opinion(topic, 1.5)
    descriptions = {0: "neutral", 2: "support"}
    assert opinion.id == topic
    assert opinion.get_value() == 1.5
    assert opinion.get_description() is None
    assert opinion.get_description(descriptions) is None
    opinion.set_value(2)
    assert opinion.get_value() == 2
    assert opinion.get_description(descriptions) == "support"
    descriptions[2] = "agree"
    assert opinion.get_description(descriptions) == "agree"
    opinion.set_value(-10.25)
    assert opinion.get_description(descriptions) is None
    assert str(opinion) == repr(opinion)
