import pytest
from my_tool_function.func import operate


def test_files(tmp_path, monkeypatch):
    monkeypatch.setenv("AGENT_WORKSPACE", str(tmp_path / "root"))
    operate("page", "site", "original")
    monkeypatch.setattr("builtins.input", lambda _: "no")
    operate("page", "site", "replacement")
    assert operate(read=True, file_path="site/page") == "original"
    monkeypatch.setattr("builtins.input", lambda _: "site/page")
    operate("page", "site", "approved")
    assert operate(read=True, file_path="site/page") == "approved"


def test_boundary(tmp_path, monkeypatch):
    root = tmp_path / "root"
    root.mkdir()
    monkeypatch.setenv("AGENT_WORKSPACE", str(root))
    (root / "alias").symlink_to(tmp_path, target_is_directory=True)
    for path in ("../outside", str(tmp_path / "outside"), "alias/outside"):
        with pytest.raises(ValueError):
            operate(file_name=path)
        with pytest.raises(ValueError):
            operate(read=True, file_path=path)
    assert not (tmp_path / "outside").exists()
