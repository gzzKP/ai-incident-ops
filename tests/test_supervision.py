from ai_incident_ops.supervision import json_validator, hallucination_check, confidence_check


def test_validate_json_good():
    assert json_validator.validate_json('{"a":1}')


def test_validate_json_bad():
    assert not json_validator.validate_json("not json")


def test_hallucination_detected():
    inp = "foo bar baz"
    # make sure there are more than 15 unique additional words
    extra = " ".join(f"word{i}" for i in range(20))
    out = inp + " " + extra
    assert hallucination_check.detect_hallucination(inp, out)


def test_hallucination_not_detected():
    inp = "foo bar"
    out = "foo bar"
    assert not hallucination_check.detect_hallucination(inp, out)


def test_confidence_default():
    assert confidence_check.check_confidence('{"confidence":95}')
    assert not confidence_check.check_confidence('{"confidence":10}')


def test_confidence_threshold():
    assert confidence_check.check_confidence('{"confidence":50}', threshold=40)
    assert not confidence_check.check_confidence('{"confidence":50}', threshold=60)
