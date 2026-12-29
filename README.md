# repodna

リポジトリを走査して、コードの規模や重複、依存関係の偏りを調べます。初めて触るプロジェクトで、どのファイルから読み始めるかを決めるためのツールです。

> **開発状況**　[Blood](https://github.com/anomalyco/blood) で実装予定の CLI です。現在は設計段階で、以下のコマンドと出力は完成時のイメージです。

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
