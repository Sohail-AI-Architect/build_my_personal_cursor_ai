import os
from pathlib import Path
from agents import function_tool


def operate(file_name=None, folder_name=None, content=None, file_path=None, read=False):
    root = Path(os.getenv("AGENT_WORKSPACE") or "workspace").expanduser().resolve()
    root.mkdir(parents=True, exist_ok=True)

    def resolve(relative):
        path = Path(relative)
        if path.is_absolute() or ".." in path.parts:
            raise ValueError("Use a relative workspace path")
        current = root
        for part in path.parts:
            current = current / part
            if current.is_symlink():
                raise ValueError("Symbolic links are not supported")
        resolved = current.resolve()
        if not resolved.is_relative_to(root):
            raise ValueError("Outside workspace")
        return resolved

    if read:
        if not file_path:
            raise ValueError("Supply a relative file path")
        return resolve(file_path).read_text(encoding="utf-8")
    folder = resolve(folder_name or ".")
    if not file_name:
        folder.mkdir(parents=True, exist_ok=True)
        return "Directory ready"
    if Path(file_name).is_absolute():
        raise ValueError("Use a relative filename")
    target = resolve(Path(folder_name or ".") / file_name)
    target.parent.mkdir(parents=True, exist_ok=True)
    mode = "x"
    if target.exists():
        if not target.is_file() or target.stat().st_nlink != 1:
            raise ValueError("Expected a regular workspace file")
        relative = str(target.relative_to(root))
        if input(f"Type {relative!r} to approve replacing this file: ") != relative:
            return "Overwrite declined"
        mode = "w"
    with target.open(mode, encoding="utf-8") as stream:
        stream.write(content or "")
    return "File written"


@function_tool(strict_mode=False)
def file_and_folder_handler(file_name: str | None = None, folder_name: str | None = None,
                            content: str | None = None, file_path: str | None = None,
                            read: bool = False):
    """Read or create files using relative paths in the configured workspace."""
    try:
        return operate(file_name, folder_name, content, file_path, read)
    except (EOFError, OSError, ValueError):
        return "Operation rejected. Check the path and local permissions."
