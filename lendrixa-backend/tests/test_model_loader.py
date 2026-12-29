import json
import shutil

import pytest

from app.core.config import BACKEND_DIR
from app.services.model_loader import MODEL_FILE, RELEASE_FILE, ArtifactError, load_bundle

ARTIFACTS = BACKEND_DIR / "artifacts"


@pytest.fixture
def copy(tmp_path):
    for name in (MODEL_FILE, RELEASE_FILE):
        shutil.copy(ARTIFACTS / name, tmp_path / name)
    return tmp_path


def edit_release(folder, section, **changes):
    data = json.loads((folder / RELEASE_FILE).read_text())
    data[section].update(changes)
    (folder / RELEASE_FILE).write_text(json.dumps(data))


APPROVAL = dict(approved=True, dataset_sha256="x", approved_by="x", approved_on="2026-01-01")


def test_committed_release_is_approved():
    bundle = load_bundle(ARTIFACTS)
    assert bundle.prediction_available
    assert bundle.release.default_class.value == 1
    assert bundle.release.default_class.verified
    assert bundle.release.default_class.source
    assert bundle.release.threshold.approved
    assert bundle.release.threshold.value == pytest.approx(0.5040265555356491)


@pytest.mark.parametrize("name", [MODEL_FILE, RELEASE_FILE])
def test_missing_file(copy, name):
    (copy / name).unlink()
    with pytest.raises(ArtifactError):
        load_bundle(copy)


def test_tampered_model(copy):
    with (copy / MODEL_FILE).open("ab") as handle:
        handle.write(b"0")
    with pytest.raises(ArtifactError, match="hash"):
        load_bundle(copy)


@pytest.mark.parametrize("changes", [
    dict(APPROVAL, value=0.99979),          # the unusable legacy value
    dict(APPROVAL, value=0.001),            # below the model's floor
    dict(APPROVAL, value=None),
    dict(APPROVAL, value=0.5, approved_by=None),
    dict(approved="yes"),
])
def test_bad_approval_stops_startup(copy, changes):
    edit_release(copy, "threshold", **changes)
    with pytest.raises(ArtifactError):
        load_bundle(copy)


def test_verified_class_needs_source(copy):
    edit_release(copy, "default_class", value=1, verified=True, source=None)
    with pytest.raises(ArtifactError):
        load_bundle(copy)
