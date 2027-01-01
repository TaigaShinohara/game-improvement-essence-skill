"""Install this release into local Agent Skills directories (Python 3.9+)."""

import argparse
import hashlib
import sys
import tempfile
from pathlib import Path

NAME = "game-improvement-essence-skill"
SOURCE = Path(__file__).resolve().parent / "skills" / NAME
# Hash sorted relative names and file contents, ignoring checkout line endings.
RELEASE = "770a913ab4e3fe454aca26ec9d5971a0d235643fe4cd3143a03a478ab2650bfc"
PREVIOUS = {"bd565d96b987d417496dbfbdb1cfc1a2495c85415a71faaf6c490ee6c212b39c": "2.1.0"}
SHARED = (
    "shared",
    "codex",
    "cursor",
    "copilot",
    "vscode",
    "antigravity",
    "gemini",
    "devin",
    "windsurf",
    "opencode",
    "kilo",
    "roo",
)
ROOTS = {key: ".agents" for key in SHARED}
ROOTS.update({"claude": ".claude", "cline": ".cline", "kiro": ".kiro", "cursor-cli": ".cursor"})


def snapshot(root, *, source=False):
    """Read only regular files. Never follow a link into another installation."""
    result = {}

    def visit(directory):
        for item in directory.iterdir():
            if source and item.name in (".DS_Store", "__pycache__"):
                continue
            if item.is_symlink():
                raise ValueError(f"リンクを検出しました。配置を確認してください {item}")
            if item.is_dir():
                visit(item)
            elif item.is_file():
                result[item.relative_to(root).as_posix()] = item.read_bytes()
            else:
                raise ValueError(f"通常のファイルではありません {item}")

    if root.is_symlink() or not root.is_dir():
        raise ValueError(f"実体のあるスキルフォルダが必要です {root}")
    visit(root)
    return result


def fingerprint(files):
    digest = hashlib.sha256()
    for name, data in sorted(files.items()):
        digest.update(name.encode("utf-8") + b"\0")
        digest.update(hashlib.sha256(data.replace(b"\r\n", b"\n")).digest())
    return digest.hexdigest()


def inspect(dest):
    for path in (dest.parent.parent, dest.parent, dest):
        if path.is_symlink() or (path.exists() and not path.is_dir()):
            raise ValueError(f"リンクまたはファイルがあるため中止します {path}")
    old = dest.with_name("game_improvement_essence")
    if old.exists() or old.is_symlink():
        raise ValueError(f"旧名のスキルを確認し、検索先の外に退避してください {old}")
    if not dest.exists():
        return "新規"
    found = fingerprint(snapshot(dest))
    if found == RELEASE:
        return "一致"
    if found in PREVIOUS:
        return f"更新 v{PREVIOUS[found]}"
    raise ValueError(f"独自変更または未対応の版があります。差分を確認してください {dest}")


def deploy(dest, status, files):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        staged = Path(temp) / NAME
        for name, data in files.items():
            path = staged / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        if fingerprint(snapshot(staged)) != RELEASE or inspect(dest) != status:
            raise ValueError(f"配置前の照合に失敗しました {dest}")
        backup = None
        if dest.exists():
            # Keep the previous directory intact outside the skills search path.
            backup = (
                Path(tempfile.mkdtemp(prefix=f".{NAME}-backup-", dir=dest.parent.parent)) / NAME
            )
            dest.rename(backup)
            print("旧版を退避", backup)
        try:
            staged.rename(dest)
        except OSError:
            if backup and not dest.exists() and not dest.is_symlink():
                backup.rename(dest)
            raise
        if inspect(dest) != "一致":
            raise ValueError(f"配置後の照合に失敗しました {dest}")
        print("配置済み", dest)


def main(argv=None, *, home=None, source=SOURCE):
    parser = argparse.ArgumentParser(description="個人用のゲーム改善スキルを配置します。")
    parser.add_argument(
        "editors",
        nargs="+",
        choices=["all", *ROOTS],
        help="all は共通、Claude Code、Cline、Kiro。旧 Cursor CLI は cursor-cli で追加",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="変更予定のみを表示")
    mode.add_argument("--check", action="store_true", help="配布版と全ファイルが一致するか確認")
    args = parser.parse_args(argv)
    editors = set(args.editors)
    if "all" in editors:
        editors.remove("all")
        editors.update(("shared", "claude", "cline", "kiro"))
    targets = sorted({(home or Path.home()) / ROOTS[e] / "skills" / NAME for e in editors})
    try:
        files = snapshot(source, source=True)
        actual = fingerprint(files)
        if actual != RELEASE:
            raise ValueError(f"配布元の構成または内容が異なります {actual}")
        # Inspect every selected path before making any changes.
        plan = [(dest, inspect(dest)) for dest in targets]
        for dest, status in plan:
            print(status, dest)
        changes = [(dest, status) for dest, status in plan if status != "一致"]
        if args.check:
            return int(bool(changes))
        if not args.dry_run:
            for dest, status in changes:
                deploy(dest, status, files)
        return 0
    except (OSError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
