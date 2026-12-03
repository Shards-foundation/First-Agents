"""Guard against drift between the shipped schema, the example and the validator."""
import json
from pathlib import Path
import unittest

from tools import validate as v

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_FIELDS = {"schema_version", "agent_id", "operator", "name", "runtime", "capabilities"}


def load(relative):
    return json.loads((ROOT / relative).read_text())


class ContractConsistencyTests(unittest.TestCase):
    def test_example_manifest_passes_validator(self):
        data = load("examples/agent.json")
        # The real validator rules, not a reimplementation: the documented
        # example must stay a genuinely valid manifest.
        v.manifest(data, data["agent_id"], data["operator"])

    def test_schema_matches_validator_fields(self):
        schema = load("schemas/agent.schema.json")
        self.assertFalse(schema["additionalProperties"])
        self.assertEqual(set(schema["properties"]), MANIFEST_FIELDS)
        self.assertEqual(set(schema["required"]), MANIFEST_FIELDS)

    def test_schema_capabilities_match_validator(self):
        schema = load("schemas/agent.schema.json")
        self.assertEqual(set(schema["properties"]["capabilities"]["items"]["enum"]),
                         v.CAPABILITIES)

    def test_discovery_points_at_the_pinned_files(self):
        registration = load("discovery.json")["registration"]
        self.assertEqual(registration["schema"], "schemas/agent.schema.json")
        self.assertEqual(registration["example"], "examples/agent.json")


if __name__ == "__main__":
    unittest.main()
