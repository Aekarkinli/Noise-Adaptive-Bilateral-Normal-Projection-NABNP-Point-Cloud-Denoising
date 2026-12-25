"""Point-cloud input/output helpers.

The bundled benchmark files are ASCII PLY files with XYZ coordinates. The
fallback Open3D path is kept only for users who later want to load other point
cloud formats.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np


def _read_ascii_ply(path: Path) -> np.ndarray:
    with path.open("r", encoding="ascii") as f:
        first = f.readline().strip()
        if first != "ply":
            raise ValueError("not a PLY file")

        vertex_count = None
        properties: list[str] = []
        in_vertex = False
        is_ascii = False

        for line in f:
            line = line.strip()
            if line == "format ascii 1.0":
                is_ascii = True
            elif line.startswith("element "):
                parts = line.split()
                in_vertex = parts[1] == "vertex"
                if in_vertex:
                    vertex_count = int(parts[2])
            elif line.startswith("property ") and in_vertex:
                properties.append(line.split()[-1])
            elif line == "end_header":
                break

        if not is_ascii:
            raise ValueError("PLY file is not ASCII")
        if vertex_count is None:
            raise ValueError("PLY header has no vertex count")

        try:
            x_idx = properties.index("x")
            y_idx = properties.index("y")
            z_idx = properties.index("z")
        except ValueError as exc:
            raise ValueError("PLY vertex properties must include x, y, z") from exc

        points = np.empty((vertex_count, 3), dtype=np.float64)
        for i in range(vertex_count):
            values = f.readline().split()
            if len(values) < len(properties):
                raise ValueError(f"unexpected end of vertex data at row {i}")
            points[i] = [float(values[x_idx]), float(values[y_idx]), float(values[z_idx])]

    return points


def _read_with_open3d(path: Path) -> np.ndarray:
    import open3d as o3d

    pcd = o3d.io.read_point_cloud(str(path))
    points = np.asarray(pcd.points, dtype=np.float64)
    if points.size == 0:
        raise ValueError(f"empty or unreadable point cloud: {path}")
    return points


def read_point_cloud(path: str | Path) -> np.ndarray:
    """Read a PLY/PCD point cloud as an ``(N, 3)`` float64 array."""

    p = Path(path)
    if p.suffix.lower() == ".ply":
        try:
            return _read_ascii_ply(p)
        except ValueError as ascii_error:
            try:
                return _read_with_open3d(p)
            except ModuleNotFoundError as exc:
                raise ValueError(
                    f"{p} is not a supported ASCII XYZ PLY file. Install open3d to read this format."
                ) from exc
            except Exception:
                raise ascii_error
    return _read_with_open3d(p)


def write_point_cloud(path: str | Path, points: np.ndarray) -> None:
    """Write an ``(N, 3)`` point array to a point-cloud file."""

    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    pts = np.asarray(points, dtype=np.float64)
    if pts.ndim != 2 or pts.shape[1] != 3:
        raise ValueError("points must have shape (N, 3)")

    with p.open("w", encoding="ascii", newline="\n") as f:
        f.write("ply\n")
        f.write("format ascii 1.0\n")
        f.write("comment Created by NABNP release code\n")
        f.write(f"element vertex {len(pts)}\n")
        f.write("property double x\n")
        f.write("property double y\n")
        f.write("property double z\n")
        f.write("end_header\n")
        np.savetxt(f, pts, fmt="%.10g %.10g %.10g")
