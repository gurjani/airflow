import os

import pendulum


def _env_candidates(key: str) -> list[str]:
    normalized = key.upper()
    return [normalized, f"AIRFLOW_VAR_{normalized}"]


def _get_env_value(key: str) -> str | None:
    for candidate in _env_candidates(key):
        value = os.getenv(candidate)
        if value is not None and value != "":
            return value
    return None


def get_string(key: str, default: str | None = None) -> str | None:
    raw_value = _get_env_value(key)
    return raw_value if raw_value is not None else default


def get_int(key: str, default: int) -> int:
    raw_value = _get_env_value(key)
    if raw_value is None:
        return default
    try:
        return int(raw_value)
    except (TypeError, ValueError):
        return default


def get_datetime(key: str) -> pendulum.DateTime | None:
    raw_value = _get_env_value(key)
    if not raw_value:
        return None
    try:
        return pendulum.parse(raw_value)
    except (TypeError, ValueError):
        return None


def get_csv_list(key: str, default: list[str]) -> list[str]:
    raw_value = _get_env_value(key)
    values = default if raw_value is None else raw_value.split(",")
    parsed = [value.strip().lower() for value in values if value and value.strip()]
    return parsed or default
