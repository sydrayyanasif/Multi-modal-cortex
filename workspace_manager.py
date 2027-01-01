import json, re
from pathlib import Path

ROOT = Path("workspaces")


def location(name):
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,50}", name):
        raise ValueError("Use letters, digits, dash or underscore")
    file = ROOT / (name + ".json")
    if file.is_symlink() or file.resolve().parent != ROOT.resolve():
        raise ValueError("Invalid workspace")
    return file


def save_workspace(name, chunks):
    file = location(name)
    ROOT.mkdir(exist_ok=True)
    with file.open("x", encoding="utf8") as out:
        json.dump(chunks, out)


def get_workspaces():
    return sorted(p.stem for p in ROOT.glob("*.json") if not p.is_symlink())


def load_workspace(name):
    chunks = json.loads(location(name).read_text("utf8"))
    if (
        not isinstance(chunks, list)
        or not chunks
        or not all(isinstance(s, str) for s in chunks)
    ):
        raise ValueError("Invalid workspace")
    return chunks
