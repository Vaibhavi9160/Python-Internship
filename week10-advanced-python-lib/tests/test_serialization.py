from advanced_python_lib.serialization.serializer import from_json, to_json


def test_serialization_roundtrip():
    obj = {"a": 1}
    s = to_json(obj)
    assert from_json(s) == obj
