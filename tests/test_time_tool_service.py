from app.services.tool_service import tool_service


def test_now_returns_iso_string() -> None:
    result = tool_service.now("UTC")
    assert "T" in result.result


def test_to_timestamp_and_from_timestamp() -> None:
    to_ts = tool_service.to_timestamp("2026-05-29T10:00:00+08:00", "Asia/Shanghai")
    assert isinstance(to_ts.timestamp, int)

    from_ts = tool_service.from_timestamp(to_ts.timestamp or 0, "Asia/Shanghai")
    assert "2026-05-29" in from_ts.result
