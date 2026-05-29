import base64
import json
from dataclasses import dataclass
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from app.core.exceptions import AppException


@dataclass(slots=True)
class JsonToolResult:
    result: str


@dataclass(slots=True)
class TimeToolResult:
    result: str
    timestamp: int | None = None


@dataclass(slots=True)
class TextToolResult:
    result: str


class ToolService:
    """Pure Python tools without AI dependency."""

    def json_format(self, content: str) -> JsonToolResult:
        try:
            parsed = json.loads(content)
        except json.JSONDecodeError as exc:
            raise AppException(message="invalid json", code=400) from exc
        return JsonToolResult(result=json.dumps(parsed, ensure_ascii=False, indent=2))

    def json_compress(self, content: str) -> JsonToolResult:
        try:
            parsed = json.loads(content)
        except json.JSONDecodeError as exc:
            raise AppException(message="invalid json", code=400) from exc
        return JsonToolResult(result=json.dumps(parsed, ensure_ascii=False, separators=(",", ":")))

    def json_validate(self, content: str) -> JsonToolResult:
        try:
            json.loads(content)
        except json.JSONDecodeError:
            return JsonToolResult(result="invalid")
        return JsonToolResult(result="valid")

    def now(self, timezone_name: str = "UTC") -> TimeToolResult:
        tz = self._get_timezone(timezone_name)
        current = datetime.now(tz=tz)
        return TimeToolResult(result=current.isoformat())

    def to_timestamp(self, datetime_str: str, timezone_name: str = "UTC") -> TimeToolResult:
        tz = self._get_timezone(timezone_name)
        try:
            dt = self._parse_datetime(datetime_str)
        except ValueError as exc:
            raise AppException(message="invalid datetime format", code=400) from exc
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=tz)
        timestamp = int(dt.timestamp())
        return TimeToolResult(result=dt.isoformat(), timestamp=timestamp)

    def from_timestamp(self, timestamp: int, timezone_name: str = "UTC") -> TimeToolResult:
        tz = self._get_timezone(timezone_name)
        dt = datetime.fromtimestamp(timestamp, tz=timezone.utc).astimezone(tz)
        return TimeToolResult(result=dt.isoformat(), timestamp=timestamp)

    def base64_encode(self, content: str) -> TextToolResult:
        encoded = base64.b64encode(content.encode("utf-8")).decode("utf-8")
        return TextToolResult(result=encoded)

    def base64_decode(self, content: str) -> TextToolResult:
        try:
            decoded = base64.b64decode(content.encode("utf-8")).decode("utf-8")
        except Exception as exc:
            raise AppException(message="invalid base64 content", code=400) from exc
        return TextToolResult(result=decoded)

    def _get_timezone(self, timezone_name: str) -> ZoneInfo:
        try:
            return ZoneInfo(timezone_name)
        except Exception as exc:
            raise AppException(message="invalid timezone", code=400) from exc

    def _parse_datetime(self, datetime_str: str) -> datetime:
        normalized = datetime_str.replace("Z", "+00:00")
        return datetime.fromisoformat(normalized)


tool_service = ToolService()
