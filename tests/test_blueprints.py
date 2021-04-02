"""Basic coverage for the blueprint loader."""

import json
import tempfile
from pathlib import Path

from auroraprompt.blueprints import load_blueprints, sample_blueprint


def test_load_blueprints_returns_list() -> None:
    blueprints = load_blueprints("data/blueprints.json")
    assert isinstance(blueprints, list)
    assert blueprints


def test_sample_blueprint_reads_custom_source() -> None:
    payload = [
        {
            "label": "solo snapshot",
            "domain": "micro SaaS",
            "hook": "test hook",
            "skills": ["sketch", "log"],
        }
    ]
    with tempfile.TemporaryDirectory() as tmp_dir:
        override = Path(tmp_dir) / "blueprints.json"
        override.write_text(json.dumps(payload))
        result = sample_blueprint(override)
    assert "solo snapshot" in result
    assert "Skills:" in result
