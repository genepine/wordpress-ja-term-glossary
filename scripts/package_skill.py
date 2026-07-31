#!/usr/bin/env python3
"""
wordpress-ja-term-glossary の .skill ファイルをビルドするスクリプト。

使い方:
    python scripts/package_skill.py
    python scripts/package_skill.py -o dist

SKILL.md の frontmatter (name / description) を簡易検証したうえで、
リポジトリ全体を wordpress-ja-term-glossary/ フォルダごと zip 化し、
拡張子を .skill にしたファイルを出力します。
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

SKILL_NAME = "wordpress-ja-term-glossary"

# 配布物に含めないファイル/ディレクトリ
EXCLUDE_NAMES = {
    ".git",
    ".github",
    ".gitignore",
    "dist",
    "__pycache__",
    "CLAUDE.md",
    "package_skill.py",
}


def validate_skill_md(repo_root: Path) -> None:
    skill_md = repo_root / "SKILL.md"
    if not skill_md.exists():
        sys.exit(f"❌ SKILL.md が見つかりません: {skill_md}")

    text = skill_md.read_text(encoding="utf-8")
    if not text.startswith("---"):
        sys.exit("❌ SKILL.md は '---' で始まる YAML frontmatter が必要です")

    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        sys.exit("❌ SKILL.md の frontmatter (--- ... ---) が正しく閉じられていません")

    frontmatter_raw = match.group(1)

    if yaml is None:
        sys.exit("❌ PyYAML が必要です: pip install pyyaml")

    try:
        data = yaml.safe_load(frontmatter_raw)
    except yaml.YAMLError as e:
        sys.exit(f"❌ frontmatter の YAML が不正です: {e}")

    if not isinstance(data, dict):
        sys.exit("❌ frontmatter は key: value 形式である必要があります")

    if not data.get("name"):
        sys.exit("❌ frontmatter に name フィールドが必要です")

    description = data.get("description")
    if not description:
        sys.exit("❌ frontmatter に description フィールドが必要です")

    # YAMLとしてパース済みの「値」だけを対象に山括弧をチェックする
    # (">-" などのYAMLブロックスカラー記法そのものは誤検知しない)
    if "<" in description or ">" in description:
        sys.exit("❌ description の値に山括弧 (< または >) を含めることはできません")

    print("✅ SKILL.md の frontmatter は有効です")


def build_skill_file(repo_root: Path, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{SKILL_NAME}.skill"

    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(repo_root.rglob("*")):
            if path.is_dir():
                continue
            if any(part in EXCLUDE_NAMES for part in path.relative_to(repo_root).parts):
                continue
            arcname = Path(SKILL_NAME) / path.relative_to(repo_root)
            zf.write(path, arcname)
            print(f"  Added: {arcname}")

    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(description=f"Package {SKILL_NAME} into a .skill file")
    parser.add_argument("-o", "--output", default="dist", help="出力先ディレクトリ (デフォルト: dist)")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    output_dir = (repo_root / args.output).resolve()

    print(f"📦 Packaging skill: {repo_root}")
    validate_skill_md(repo_root)

    output_path = build_skill_file(repo_root, output_dir)
    print(f"\n✅ Successfully packaged skill to: {output_path}")


if __name__ == "__main__":
    main()
