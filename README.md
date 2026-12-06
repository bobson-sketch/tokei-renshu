# とけい れんしゅう

年長〜小学 1 年生向けの、アナログ時計の読み方の練習。GitHub Pages で配信する単一ページの Web アプリ。

- 公開先: https://bobson-sketch.github.io/tokei-renshu/
- 記録は端末のブラウザ（localStorage）に保存する
- フォント（Zen Maru Gothic、SIL Open Font License）は、ページで使う文字だけに絞った版を `fonts/` に同梱している。外部ドメインを読み込まないので、ブラウザ制限でもこのドメイン 1 つの許可で動く
- iPhone は Safari の「ホーム画面に追加」、Android は Chrome の「インストール」でアプリとして置ける。Android 用に、縁を切り取られても欠けないアイコン（maskable）を別に持つ
- `sw.js` はネットワーク優先のキャッシュ。つながるときは常に最新を取り、つながらないときだけ前回の内容で開く

## 更新のしかた

元は claude.ai のアーティファクト版。画面や問題を直したら、その `index.html` を元に、Google Fonts の読み込みを `fonts/fonts.css` に置きかえ、ホーム画面用の `<meta>`・manifest と、末尾の `sw.js` 登録を残して作り直す。文言に新しい字を足したら `python3 build-fonts.py` でフォントを取り直す。
