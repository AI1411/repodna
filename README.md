# repodna

リポジトリを走査して、コードの規模や重複、依存関係の偏りを調べます。初めて触るプロジェクトで、どのファイルから読み始めるかを決めるためのツールです。

## インストール

Apple Silicon 搭載の macOS 15 以降に対応しています。ビルドには Xcode Command Line Tools が必要です。

```sh
brew install ai1411/tap/repodna
brew test ai1411/tap/repodna
```

Homebrew が Python 3.13 を管理し、Blood 0.0.26 はビルド時だけ使用します。

<details>
<summary>ソースから開発する場合</summary>

Blood 0.0.26 と Python 3.13 を用意し、リポジトリ直下で実行します。

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
make check
```

</details>

## 拡張機能

`./repodna scan .` で JS・TS の相対 import の循環と、直近90日の変更回数 × (分岐数 + 1) によるレビュー順位を表示します。構文解析には Tree-sitter を使います。

## リファクタリングの候補を探す

```sh
repodna scan .
```

```text
Files    128
Lines    14,280

Largest files
  1,048  src/orders/service.ts
    726  src/orders/validation.ts
    412  src/cart/validation.ts

Duplicate block (32 lines)
  src/orders/validation.ts:85–116
  src/cart/validation.ts:42–73
```

この例では、注文処理とカート処理に同じ検証コードがあります。両方の入力条件とテストを見比べると、共通化できる部分を絞り込めます。

## 開発計画

- [x] `.gitignore` を考慮してソースファイルを集め、言語別のファイル数と行数を集計する
- [x] 重複したコードの両方の位置を、ファイル名と行番号で示す
- [x] モジュール間の循環依存を、参照をたどる順に表示する
- [x] Git の変更頻度とコードの複雑度を組み合わせて、レビュー候補を絞り込む

## 設計と実装タスク

[要件定義](docs/requirements.md) · [詳細設計](docs/design.md) · [Issue 一覧](https://github.com/AI1411/repodna/issues)

P0 は初版、P1 は追加機能です。

<a name="tasks"></a>

| 優先度 | 要件 | タスク | 先行要件 |
| --- | --- | --- | --- |
| P0 | [R01](docs/requirements.md#r01) | [#1 走査対象の選別と行数集計を実装する](https://github.com/AI1411/repodna/issues/1) | なし |
| P0 | [R02](docs/requirements.md#r02) | [#2 重複ブロックの両端を特定する](https://github.com/AI1411/repodna/issues/2) | R01 |
| P0 | [R03](docs/requirements.md#r03) | [#3 規模と重複をまとめたレポートを出力する](https://github.com/AI1411/repodna/issues/3) | R01、R02 |
| P1 | [R04](docs/requirements.md#r04) | [#4 相対 import の循環経路を抽出する](https://github.com/AI1411/repodna/issues/4) | R01 |
| P1 | [R05](docs/requirements.md#r05) | [#5 変更頻度と分岐数からレビュー候補を順位付けする](https://github.com/AI1411/repodna/issues/5) | R03 |

## 操作例

### スキャン対象を省略したら現在のディレクトリを使う

```sh
repodna scan
```

対象省略時の集計が明示的な scan . と一致する。

### 最初の画面で問題の件数を把握できる要約を追加する

```sh
repodna scan . --summary
```

対象ファイル数・総行数・重複組数・循環を検出したグループ数を表示し個別明細を省く。

### 重複や循環など見たい項目だけを表示する

```sh
repodna scan . --only cycles
```

cycles、duplicates、review から選べ、該当なしの場合も対象項目と0件を示す。

### レビュー候補を上位N件に絞り省略数を示す

```sh
repodna scan . --top 5
```

レビュー順位の先頭5件と残り件数を示し、同点時はパス順を保つ。

### 重複箇所をエディタで開ける形式で表示する

```sh
repodna scan . --locations
```

各重複ペアを同じ番号でまとめ、双方の開始位置を path:line:column 形式で別々の行に示す。
