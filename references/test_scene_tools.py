import copy
import json
from pathlib import Path
import tempfile
import unittest

from audit_scene import audit
from to_obsidian import build, remap_ids
import verify_geometry


class SceneToolsTests(unittest.TestCase):
    def test_converter_preserves_frame_text_and_arrow_relationships(self):
        doc = {"elements": [
            {"id": "domain-frame", "type": "frame", "frameId": None},
            {"id": "source-node", "type": "rectangle", "frameId": "domain-frame",
             "boundElements": [{"id": "node-label", "type": "text"}]},
            {"id": "node-label", "type": "text", "text": "指标｜计算口径〔切片〕",
             "containerId": "source-node", "frameId": "domain-frame"},
            {"id": "target-node", "type": "rectangle", "frameId": "domain-frame"},
            {"id": "flow-arrow", "type": "arrow", "frameId": "domain-frame",
             "startBinding": {"elementId": "source-node", "focus": 0, "gap": 10},
             "endBinding": {"elementId": "target-node", "focus": 0, "gap": 10}},
        ]}
        original = copy.deepcopy(doc)
        mapping = remap_ids(doc, 42)
        self.assertEqual(audit(doc, original, True)["errors"], [])
        arrow = doc["elements"][-1]
        self.assertEqual(arrow["startBinding"]["elementId"], mapping["source-node"])
        self.assertEqual(arrow["endBinding"]["elementId"], mapping["target-node"])
        self.assertEqual(arrow["frameId"], mapping["domain-frame"])
        self.assertEqual(arrow["startBinding"]["gap"], 10)
        body, count = build(doc)  # includes a real compression/decompression equality check
        self.assertEqual(count, 1)
        self.assertIn(" ^" + mapping["node-label"], body)

    def test_coverage_ignores_wrapping_but_requires_duplicate_occurrences(self):
        source = {"elements": [{"id": str(i), "type": "text", "text": "Recall｜相关 / 全部〔租户〕"} for i in range(2)]}
        target = copy.deepcopy(source)
        target["elements"][0]["text"] = "Recall｜\n相关 / 全部〔租户〕"
        self.assertEqual(audit(target, source)["retainedTexts"], 2)
        target["elements"].pop()
        report = audit(target, source)
        self.assertEqual(report["retainedTexts"], 1)
        self.assertTrue(report["errors"])

    def test_invalid_references_and_native_frame_nesting_fail(self):
        scene = {"elements": [
            {"id": "frame001", "type": "frame", "frameId": None},
            {"id": "frame002", "type": "frame", "frameId": "frame001"},
            {"id": "arrow001", "type": "arrow", "frameId": "missing",
             "endBinding": {"elementId": "gone"}},
        ]}
        errors = audit(scene)["errors"]
        self.assertTrue(any("nested" in e for e in errors))
        self.assertTrue(any("invalid frame" in e for e in errors))
        self.assertTrue(any("dangling" in e for e in errors))

    def test_geometry_keeps_near_path_detection_with_far_path_early_exit(self):
        scene = {"elements": [
            {"id": "label001", "type": "text", "x": 100, "y": 100, "width": 70,
             "height": 25, "fontSize": 20, "text": "label", "textAlign": "left"},
            {"id": "nearpath", "type": "line", "x": 0, "y": 110, "width": 200,
             "height": 0, "points": [[0, 0], [200, 0]]},
            {"id": "farpath1", "type": "line", "x": 0, "y": 9000, "width": 200,
             "height": 0, "points": [[0, 0], [200, 0]]},
        ]}
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "fixture.json"
            path.write_text(json.dumps(scene))
            errors = verify_geometry.audit(verify_geometry.load(path))
        self.assertTrue(any("nearpath" in e and "PATH" in e for e in errors))
        self.assertFalse(any("farpath1" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
