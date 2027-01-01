"""The release check rejects packages that carry files outside the allowlist."""

import importlib.util
import io
import tarfile
import zipfile
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location(
    "verify_dist", Path(__file__).resolve().parents[1] / "scripts" / "verify_dist.py"
)
verify_dist = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(verify_dist)


def _sdist(tmp_path: Path, names: list[str]) -> Path:
    path = tmp_path / "pkg-1.0.tar.gz"
    with tarfile.open(path, "w:gz") as tar:
        for name in names:
            data = b"x"
            info = tarfile.TarInfo(f"pkg-1.0/{name}")
            info.size = len(data)
            tar.addfile(info, io.BytesIO(data))
    return path


def _wheel(tmp_path: Path, names: list[str]) -> Path:
    path = tmp_path / "pkg-1.0-py3-none-any.whl"
    with zipfile.ZipFile(path, "w") as whl:
        for name in names:
            whl.writestr(name, "x")
    return path


def test_clean_packages_pass(tmp_path):
    sdist = _sdist(tmp_path, ["src/responsibleai/__init__.py", "README.md", "PKG-INFO"])
    wheel = _wheel(tmp_path, ["responsibleai/__init__.py", "pkg-1.0.dist-info/METADATA"])
    assert verify_dist.main([str(sdist), str(wheel)]) == 0


def test_file_outside_allowlist_is_rejected(tmp_path):
    sdist = _sdist(tmp_path, ["src/responsibleai/__init__.py", "docs/plan.md"])
    assert verify_dist.main([str(sdist)]) == 1


def test_restricted_name_inside_allowed_path_is_rejected(tmp_path):
    wheel = _wheel(tmp_path, ["responsibleai/FOUNDER_NOTES.md"])
    assert verify_dist.main([str(wheel)]) == 1


def test_env_file_is_rejected(tmp_path):
    sdist = _sdist(tmp_path, ["src/.env"])
    assert verify_dist.main([str(sdist)]) == 1


def test_code_file_with_a_listed_word_passes(tmp_path):
    sdist = _sdist(tmp_path, ["tests/test_cost_pricing.py"])
    assert verify_dist.main([str(sdist)]) == 0
