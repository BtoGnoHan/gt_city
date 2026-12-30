"""Generic, safe configuration loading: YAML file -> validated Pydantic model.

Core layer: knows nothing about specific game settings.
Security: only yaml.safe_load is used, so files cannot create Python objects.
"""

from __future__ import annotations

from pathlib import Path


import yaml
from pydantic import BaseModel, ValidationError

YamlMapping = dict[str, object]


class ConfigError(Exception):
    """Raised when a configuration file is missing, malformed or invalid."""


def load_yaml_mapping(path: Path) -> YamlMapping:
    """Read a YAML file whose top level is a mapping. An empty file gives {}."""
    if not path.is_file():
        raise ConfigError(f"Configuration file not found: {path}")
    try:
        text = path.read_text(encoding="utf-8")
        data = yaml.safe_load(text)
    except yaml.YAMLError as exc:
        raise ConfigError(f"Invalid YAML in {path}: {exc}") from exc
    except OSError as exc:
        raise ConfigError(f"Cannot read {path}: {exc}") from exc

    if data is None:
        return {}
    if not isinstance(data, dict):
        raise ConfigError(
            f"Top level of {path} must be a mapping (key: value), got {type(data).__name__}"
        )
    return {str(key): value for key, value in data.items()}


def _format_validation_error(path: Path, exc: ValidationError) -> str:
    lines = [f"Invalid configuration in {path}:"]
    for error in exc.errors():
        location = ".".join(str(part) for part in error["loc"]) or "(root)"
        lines.append(f"  - {location}: {error['msg']}")
    return "\n".join(lines)


def load_model[ModelT: BaseModel](path: Path, model_type: type[ModelT]) -> ModelT:
    """Load a YAML file and validate it into an instance of model_type."""
    data = load_yaml_mapping(path)
    try:
        return model_type.model_validate(data)
    except ValidationError as exc:
        raise ConfigError(_format_validation_error(path, exc)) from exc
