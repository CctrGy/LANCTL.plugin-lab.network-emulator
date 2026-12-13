import json
from pathlib import Path

from lanctl.core.plugins.isolated_runtime import IsolatedPluginRuntime
from lanctl.core.plugins.models import PluginManifest


def test_manifest_and_entrypoint():
    root = Path(__file__).resolve().parents[1]
    document = json.loads((root / "plugin.info").read_text(encoding="utf-8"))
    manifest = PluginManifest.from_dict(document)
    assert manifest.plugin_id == "lanctl.lab.network-emulator"
    assert (root / document["entryPoint"]).is_file()
    compile((root / document["entryPoint"]).read_bytes(), document["entryPoint"], "exec")


def test_real_isolated_runtime_activation():
    entry = Path(__file__).resolve().parents[1] / "main.exec"
    runtime = IsolatedPluginRuntime("lanctl.lab.network-emulator", entry)
    try:
        runtime.start()
        assert runtime.pid
    finally:
        runtime.stop()
