# repodna

リポジトリを走査して、コードの規模や重複、依存関係の偏りを調べます。初めて触るプロジェクトで、どのファイルから読み始めるかを決めるためのツールです。

## ビルドと実行

Linux x86-64、Blood 0.0.26、Clang 16 以上、Python 3.11 以上、Make、Git を使用します。Blood の共有ライブラリを Python 標準ライブラリから呼び出します。初回とソース変更時はリポジトリ直下で以下を実行してください。

```sh
make check
./repodna scan .
```

P0 の対象は末尾のタスク表を参照してください。以下の表示例はイメージで、P1 の機能は未実装です。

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

- [ ] `.gitignore` を考慮してソースファイルを集め、言語別のファイル数と行数を集計する
- [ ] 重複したコードの両方の位置を、ファイル名と行番号で示す
- [ ] モジュール間の循環依存を、参照をたどる順に表示する
- [ ] Git の変更頻度とコードの複雑度を組み合わせて、レビュー候補を絞り込む

## 設計と実装タスク

[要件定義](docs/requirements.md) · [詳細設計](docs/design.md) · [Issue 一覧](https://github.com/AI1411/repodna/issues)

P0 は初版、P1 は後続の拡張です。

<a name="tasks"></a>

| 優先度 | 要件 | タスク | 先行要件 |
| --- | --- | --- | --- |
| P0 | [R01](docs/requirements.md#r01) | [#1 走査対象の選別と行数集計を実装する](https://github.com/AI1411/repodna/issues/1) | なし |
| P0 | [R02](docs/requirements.md#r02) | [#2 重複ブロックの両端を特定する](https://github.com/AI1411/repodna/issues/2) | R01 |
| P0 | [R03](docs/requirements.md#r03) | [#3 規模と重複をまとめたレポートを出力する](https://github.com/AI1411/repodna/issues/3) | R01、R02 |
| P1 | [R04](docs/requirements.md#r04) | [#4 相対 import の循環経路を抽出する](https://github.com/AI1411/repodna/issues/4) | R01 |
| P1 | [R05](docs/requirements.md#r05) | [#5 変更頻度と分岐数からレビュー候補を順位付けする](https://github.com/AI1411/repodna/issues/5) | R03 |
