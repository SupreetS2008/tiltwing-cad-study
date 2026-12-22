#!/usr/bin/env python3
"""Inspect a binary STL export without third-party dependencies.

Reports geometric checks in the STL's native, unspecified units. This is a
mesh sanity check, not an airworthiness, structural or aerodynamic analysis.
"""
import argparse
import json
import math
import struct
from pathlib import Path

RECORD = struct.Struct("<12fH")


def audit(data: bytes) -> dict:
    if len(data) < 84:
        raise ValueError("Truncated STL header")
    count = struct.unpack_from("<I", data, 80)[0]
    if count == 0 or len(data) != 84 + count * RECORD.size:
        raise ValueError("Invalid binary STL size or empty geometry")

    lows = [math.inf] * 3
    highs = [-math.inf] * 3
    degenerate = 0
    area = 0.0
    for row in RECORD.iter_unpack(data[84:]):
        v = (row[3:6], row[6:9], row[9:12])
        if not all(math.isfinite(x) for point in v for x in point):
            raise ValueError("Non-finite vertex coordinates")
        for point in v:
            for axis in range(3):
                lows[axis] = min(lows[axis], point[axis])
                highs[axis] = max(highs[axis], point[axis])
        a = [v[1][i] - v[0][i] for i in range(3)]
        b = [v[2][i] - v[0][i] for i in range(3)]
        cross = (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
        triangle_area = 0.5 * math.hypot(*cross)
        if triangle_area == 0:
            degenerate += 1
        area += triangle_area

    return {
        "triangles": count,
        "degenerate_triangles": degenerate,
        "bounds_min": lows,
        "bounds_max": highs,
        "extent": [hi-lo for lo, hi in zip(lows, highs)],
        "surface_area_native_units_squared": area,
        "unit_note": "STL does not store units; values use the export's native units.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path, help="binary STL file")
    args = parser.parse_args()
    try:
        result = audit(args.model.read_bytes())
    except (OSError, ValueError) as exc:
        parser.exit(2, f"Mesh audit failed: {exc}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
