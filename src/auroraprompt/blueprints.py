"""Load blueprint ideas to inspire prompt combinations."""

from __future__ import annotations

import json
import random
from pathlib import Path
from typing import Mapping, Sequence, Union


def load_blueprints(path: Union[Path, str] = "data/blueprints.json") -> Sequence[Mapping[str, Union[str, Sequence[str]]]]:
    raw = Path(path).read_text()
    return json.loads(raw)


def sample_blueprint(path: Union[Path, str] = "data/blueprints.json") -> str:
    blueprints = load_blueprints(path)
    if not blueprints:
        return "No blueprints loaded"
    blueprint = random.choice(blueprints)
    skills = ", ".join(blueprint.get("skills", []))
    return (
        f"{blueprint.get('label')} ({blueprint.get('domain')}): {blueprint.get('hook')}\n"
        f"Skills: {skills}"
    )
