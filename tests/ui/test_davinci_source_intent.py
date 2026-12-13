"""Source intent dialog logic, isolated from window startup/event loops."""
from pathlib import Path
from types import SimpleNamespace
import pytest
from autosar_configurator.ui.controllers import project_controller as pc


@pytest.mark.parametrize('index,reuse', [(0, True), (2, False)])
def test_existing_eb_can_choose_reuse_or_sip_only(monkeypatch, index, reuse):
    monkeypatch.setattr(pc.QInputDialog, 'getItem', lambda _win, _title, _label, choices, *_: (choices[index], True))
    result = pc.ProjectController._choose_davinci_eb_source(SimpleNamespace(win=None), Path('/tmp/App.dpa'), True)
    assert result == (None, reuse, True)


def test_existing_eb_can_choose_external_directory(monkeypatch, tmp_path):
    monkeypatch.setattr(pc.QInputDialog, 'getItem', lambda _win, _title, _label, choices, *_: (choices[1], True))
    monkeypatch.setattr(pc.QFileDialog, 'getExistingDirectory', lambda *_: str(tmp_path))
    result = pc.ProjectController._choose_davinci_eb_source(SimpleNamespace(win=None), tmp_path / 'App.dpa', True)
    assert result == (tmp_path, True, True)


def test_source_dialog_cancel_has_no_side_effects(monkeypatch, tmp_path):
    monkeypatch.setattr(pc.QInputDialog, 'getItem', lambda *_: ('', False))
    state = SimpleNamespace(win=None, selected_chip='Keep', module_managers={'Existing': object()})
    before = dict(state.__dict__)
    result = pc.ProjectController._choose_davinci_eb_source(state, tmp_path / 'App.dpa', True)
    assert result[2] is False
    assert state.__dict__ == before
    assert list(tmp_path.iterdir()) == []
