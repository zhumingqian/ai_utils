from app.services.tool_service import tool_service


def test_json_format() -> None:
    result = tool_service.json_format('{"a":1}')
    assert result.result == '{\n  "a": 1\n}'


def test_json_compress() -> None:
    result = tool_service.json_compress('{"a":1, "b":2}')
    assert result.result == '{"a":1,"b":2}'


def test_json_validate_valid() -> None:
    result = tool_service.json_validate('{"a":1}')
    assert result.result == "valid"


def test_json_validate_invalid() -> None:
    result = tool_service.json_validate('{a:1}')
    assert result.result == "invalid"


def test_base64_encode_decode() -> None:
    encoded = tool_service.base64_encode("hello")
    decoded = tool_service.base64_decode(encoded.result)
    assert decoded.result == "hello"
