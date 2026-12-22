#!/usr/bin/env python3
"""Generate protocol schemas and TypeScript declarations from Pydantic models."""

import json
import sys
import argparse
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "engine" / "src"))

from easywork.ipc.models import (  # noqa: E402
    CameraListResult, DiagnosticsResult, EmptyParams, Event, GestureModeResult, HelloResult,
    PreviewFrameData, PreviewResult,
    Request, Response,
)


def ts_type(schema: dict[str, Any]) -> str:
    if "$ref" in schema:
        return schema["$ref"].rsplit("/", 1)[-1]
    if "const" in schema:
        return json.dumps(schema["const"])
    if "anyOf" in schema:
        return " | ".join(ts_type(item) for item in schema["anyOf"])
    if "prefixItems" in schema:
        return "[" + ", ".join(ts_type(item) for item in schema["prefixItems"]) + "]"
    kind = schema.get("type")
    if kind == "array":
        return f"Array<{ts_type(schema.get('items', {}))}>"
    if kind == "object":
        value = schema.get("additionalProperties")
        return f"Record<string, {ts_type(value) if isinstance(value, dict) else 'unknown'}>"
    return {"string": "string", "integer": "number", "number": "number", "boolean": "boolean", "null": "null"}.get(kind, "unknown")


def declaration(name: str, schema: dict[str, Any]) -> str:
    required = set(schema.get("required", []))
    fields = [f"  {field}{'' if field in required else '?'}: {ts_type(value)};"
              for field, value in schema.get("properties", {}).items()]
    return f"export interface {name} {{\n" + "\n".join(fields) + "\n}\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail if generated files differ")
    args = parser.parse_args()
    models = (Request, Response, Event, EmptyParams, HelloResult, GestureModeResult,
              PreviewResult, PreviewFrameData, CameraListResult, DiagnosticsResult)
    schemas = {model.__name__: model.model_json_schema() for model in models}
    schema_dir = ROOT / "contracts" / "schema"
    ts_dir = ROOT / "contracts" / "ts"
    outputs: dict[Path, str] = {}
    for name, schema in schemas.items():
        outputs[schema_dir / f"{name}.json"] = json.dumps(schema, indent=2) + "\n"
    definitions: dict[str, Any] = {}
    for schema in schemas.values():
        definitions.update(schema.get("$defs", {}))
    declarations = [declaration(name, schema) for name, schema in definitions.items()]
    declarations.extend(declaration(name, schema) for name, schema in schemas.items())
    outputs[ts_dir / "protocol.ts"] = "\n".join(declarations)
    for path, content in outputs.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Generated contract is out of date: {path}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
