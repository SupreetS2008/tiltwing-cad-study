import math
from pathlib import Path
import struct
import unittest

from src.mesh_audit import audit

ROOT = Path(__file__).resolve().parents[1]


def stl(*triangles):
    records = []
    for triangle in triangles:
        points = [coordinate for point in triangle for coordinate in point]
        records.append(struct.pack("<12fH", 0, 0, 1, *points, 0))
    return bytes(80) + struct.pack("<I", len(records)) + b"".join(records)


class MeshAuditTests(unittest.TestCase):
    def test_triangle_metrics(self):
        report = audit(stl(((0, 0, 0), (2, 0, 0), (0, 3, 0))))
        self.assertEqual(report["triangles"], 1)
        self.assertEqual(report["extent"], [2, 3, 0])
        self.assertAlmostEqual(report["surface_area_native_units_squared"], 3)

    def test_degenerate_triangle(self):
        report = audit(stl(((0, 0, 0), (1, 0, 0), (2, 0, 0))))
        self.assertEqual(report["degenerate_triangles"], 1)

    def test_malformed_or_nonfinite_mesh_fails(self):
        with self.assertRaises(ValueError):
            audit(b"bad")
        with self.assertRaises(ValueError):
            audit(stl(((math.nan, 0, 0), (1, 0, 0), (0, 1, 0))))
        with self.assertRaises(ValueError):
            audit(stl(((0, 0, 0), (1, 0, 0), (0, 1, 0)))[:-1])

    def test_published_model(self):
        result = audit((ROOT / "Tiltwing_Study.stl").read_bytes())
        self.assertGreater(result["triangles"], 0)
        self.assertTrue(all(x > 0 for x in result["extent"]))
        self.assertTrue(math.isfinite(result["surface_area_native_units_squared"]))


if __name__ == "__main__":
    unittest.main()
