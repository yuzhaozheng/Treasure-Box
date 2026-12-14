from pathlib import Path

from treasure_box.core.settings import AppSettings


def test_settings_resolve_project_relative_paths(monkeypatch) -> None:
    monkeypatch.setenv("DSH_HOME", "../var/test-home")
    monkeypatch.setenv("DSH_WORKSPACE", "../var/workspace-test")
    monkeypatch.setenv("DSH_MAX_TOKENS", "1024")
    settings = AppSettings.from_env()
    assert settings.dsh_home.is_absolute()
    assert settings.workspace.is_absolute()
    assert settings.max_tokens == 1024


def test_settings_parse_patch_paths(monkeypatch) -> None:
    monkeypatch.setenv("DSH_PATCHES", "dsh-agent/our-profiles/base/cordis.patch.yml")
    settings = AppSettings.from_env()
    assert len(settings.patches) == 1
    assert settings.patches[0].name == "cordis.patch.yml"
    assert isinstance(settings.patches[0], Path)


def test_tenant_settings_are_isolated() -> None:
    settings = AppSettings.from_env().for_tenant("tenant-a")
    assert settings.dsh_home.parent.name == "tenant-a"
    assert settings.workspace.parent.name == "tenant-a"