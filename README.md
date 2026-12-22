# wordpress-ja-term-glossary

WordPress翻訳において、特定の英単語・フレーズの訳語をプラグインごとに固定するための [Claude Skill](https://www.anthropic.com/news/skills) です。

[`wordpress-ja-translation-guide`](https://github.com/rocket-martue/wordpress-ja-translation-guide/) が全角半角・句読点・訳語統一ルールなど**表記スタイル全般**のガイドであるのに対し、このSkillは「RSVPは常に参加登録と訳す」のような **個別の単語に対する固定訳語** を、プラグインごとに管理する用語集(glossary)です。同じ英単語でもプラグインによって訳語を変えたい場合に対応できます。

## このSkillがすること

`.po` / `.pot` ファイルの翻訳や既存の日本語訳のレビューを行う際、対訳表と完全一致する語句があれば、必ずその指定訳語を使うよう Claude に指示します。

- `references/common.md` — どのプラグインでも共通して使う指定訳語
- `references/plugins/<スラッグ名>.md` — 特定プラグイン専用の指定訳語(共通の訳語より優先されます)

現時点で収録済みのプラグイン別対訳表:

| プラグイン | スラッグ | ファイル |
|---|---|---|
| [GatherPress](https://wordpress.org/plugins/gatherpress/) | `gatherpress` | [`references/plugins/gatherpress.md`](./references/plugins/gatherpress.md) |
| [WP 2FA – Two-factor authentication for WordPress](https://wordpress.org/plugins/wp-2fa/) | `wp-2fa` | [`references/plugins/wp-2fa.md`](./references/plugins/wp-2fa.md) |

## 使い方

### Claude Code / Claude.ai (Desktop, Cowork)

1. このリポジトリをダウンロードまたは `git clone` する
2. `wordpress-ja-term-glossary/` フォルダを Skills ディレクトリに配置する、または `.skill` ファイルとしてインストールする
3. WordPress翻訳に関する依頼をすると、対象プラグインを判定したうえで自動的にこのSkillが参照されます

### .skillファイルとして直接共有する場合

このリポジトリの [Releases](../../releases) から `wordpress-ja-term-glossary.skill` を入手し、Claude にインストールしてください。

## 対訳を追加・修正したい場合

新しい対訳の提案や既存訳語の修正は、Issue または Pull Request で歓迎します。ルールと手順は [`CONTRIBUTING.md`](./CONTRIBUTING.md) を参照してください。

概要:

- 完全一致(大文字小文字含む)のみを対象とする設計です
- 1つの原語につき1つの指定訳語が原則です
- プラグイン固有の指定は共通の指定より優先されます

## 注意事項

- ここに収録されている対訳は、あくまで**特定の文脈でユーザー(プロジェクト運営者)が固定したい訳語**であり、ja.wordpress.org 公式の用語集(glossary)を代替するものではありません
- このSkillが生成する訳文は**ドラフト**です。`translate.wordpress.org` への反映(提案・インポートいずれも)は、必ず人間によるレビューを経てから行ってください

## 開発者向け: .skillファイルの生成方法

`.skill` ファイルはビルド成果物のため、このリポジトリにはコミットされていません(`.gitignore` で除外)。配布用の `.skill` は、`vX.Y.Z` 形式のタグをpushすると GitHub Actions(`.github/workflows/release.yml`)がタグの内容からビルドし、[Releases](../../releases) に自動で添付します。以下のスクリプトは、手元で内容を確認したいときに使ってください。

### 必要なもの

- Python 3.8以降
- PyYAML (`pip install -r scripts/requirements.txt`)

### 生成コマンド

```bash
pip install -r scripts/requirements.txt
python scripts/package_skill.py
```

`dist/wordpress-ja-term-glossary.skill` が生成されます。出力先を変えたい場合は `-o` オプションで指定できます。

```bash
python scripts/package_skill.py -o dist
```

### スクリプトがやっていること

- `SKILL.md` の存在と、frontmatter(`name` / `description`)が正しく書かれているか(YAML的に壊れていないか、山括弧を含んでいないか)を簡易検証
- `.git` / `.github` / `dist` / `__pycache__` / `CLAUDE.md` / `package_skill.py` など配布に不要なファイルを除外しつつ、リポジトリ全体を `wordpress-ja-term-glossary/` フォルダごとzip化

## 貢献

対訳の追加・修正、Skill自体への改善提案は [`CONTRIBUTING.md`](./CONTRIBUTING.md) を参照のうえ、Issue・Pull Requestを歓迎します。

## ライセンス

[GPL-2.0-or-later](./LICENSE)
