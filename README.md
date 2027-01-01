# ゲーム改良の本質とプレイヤー体験

ゲームのプロジェクトを開き、こう依頼します。

> このゲームを面白くして。

v2.1 は、初めて触れたときの予測から、攻略法を覚えた後に残る楽しみまでを追います。作品の狙いを読み、既存の魅力を磨く案と遊び方を変える案を試し、採用案を実装して比較します。保存データや意図した余白を守り、人が感じる面白さと動作で確かめられたことを分けて報告します。

## どこまで進めるか

| 依頼例 | 行うこと |
|---|---|
| このゲームを面白くして | 初回の試行、狙いの特定、攻略の検査、複数案の比較、採用案の実装と再検証 |
| この企画の面白さを一番小さく試すには？ | 体験の仮説と試作の条件を提案 |
| このゲーム、なんで単調なの？ | 一つの場面を掘り下げ、原因候補と確かめ方を提示 |
| いいプレイをしたときの反応を気持ちよくして | 通常と好結果の差を調べ、反応を改善して繰り返し操作でも確認 |
| 全体を厳しくレビューして | 初回から復帰まで、画面・行動・イベントを横断して指摘と根拠を整理 |
| まず改善計画だけ作って | 優先度と依存関係を整理し、検証できる単位に分ける |
| 前の変更で本当に良くなったか確かめて | 改善前後と影響のないはずの場面を比較 |

実装できる環境で改善を依頼したときに変更を行います。「レビューだけ」「案だけ」なら調査と提案まで。資料しかない場合は試せる仕様と未確認事項を返します。

## 使えるようにする

このリポジトリを取得し、[スキル本体](skills/game-improvement-essence-skill/) をフォルダごと、利用する環境のスキルディレクトリに一度だけ配置します。Codex のユーザー用ディレクトリへ新規導入する例です。リポジトリ直下で実行してください。

```sh
mkdir -p "$HOME/.agents/skills"
dest="$HOME/.agents/skills/game-improvement-essence-skill"
if [ ! -e "$dest" ] && [ ! -L "$dest" ]; then
  cp -R skills/game-improvement-essence-skill "$dest"
fi
```

v1 利用者は旧フォルダ `game_improvement_essence` と、同名の別インストールがないか先に確認してください。独自の変更を退避し、旧版を検索対象の外へ移してから入れ替えます。Codex の登録名は v1 と同じです。旧形式の `skill.yaml` も同梱しています。

v2.0 から更新する場合も、まず既存フォルダを検索対象の外へ退避して差分を確認してください。上記の新規導入コマンドは既存版を上書きしません。

新しい会話でゲームを開きます。スキルの自動選択は有効ですが、環境や会話によって選ばれないことがあります。自動選択されない場合は次のように明示できます。

> $game-improvement-essence-skill このゲームを面白くして。

プロジェクトで短い依頼からの呼び出しを安定させたい場合は、次の一行をそのプロジェクトの指示に含める方法もあります。スキルの導入で他のプロジェクトの設定を書き換える必要はありません。

> ゲームの面白さ、操作感、難易度、遊び方の改善やレビューでは、導入済みの `game-improvement-essence-skill` を使う。レビューだけならゲームは変更しない。

## 診断の例

三晩で船を帰す [灯台番](tests/scenarios/short-request.md) では、高い灯を使える油は一晩分だけ。風を読んで嵐まで取っておきたいのに、どんな手順でも全船が帰港するとしたら？

1. 低い灯だけで進む場合と、嵐で高く掲げる場合を比べます。
2. 結果が同じなら、帰港の判定と風の関係を調べます。既に差があるなら、プレイヤーが手掛かりと結果を読み取れるかを見ます。
3. 例えば、嵐では高い灯が波を越えるようにし、成功すると沖から汽笛が応える。こうして残した油の意味を伝えます。
4. 先に油を使った場合も含めて再試行し、静かな三晩の終わり方も守ります。どの手が効いたかの確認と、人が達成感を得たかの確認を分けます。

## 攻略法を知った後も面白いか

[雲の渡し守](tests/fixtures/ferry/) では、風を読みながら6つの島に雨を届けます。成功の基準を上げると成功できる手順は減りますが、「東なら帆、西なら鐘」で全ての空の最高点を取れる点は変わりません。先読みを面白くしたいなら、同じ風でも未来の状況に応じて選び方が変わる案を試します。くつろいで遊ぶことが目的なら、あえて単純な手順を残す選択もあります。

## 仕組み

[入口](skills/game-improvement-essence-skill/SKILL.md) から依頼に必要な資料を読みます。

| 資料 | 役割 |
|---|---|
| [01 体験設計](skills/game-improvement-essence-skill/references/01-concept-design.md) | 狙い、根拠、別解釈、守る長所 |
| [02 本質6条件](skills/game-improvement-essence-skill/references/02-design-essence.md) | 決断、納得、差、喪失と不足、発見と手柄、再挑戦 |
| [03 具体例20](skills/game-improvement-essence-skill/references/03-game-mechanics.md) | 成立条件と失敗の型、プレイヤー視点の比較方法 |
| [04 体験6観点](skills/game-improvement-essence-skill/references/04-player-experience.md) | 目標、課題、手段、認知、感情・称賛、動機 |
| [05 フィードバック](skills/game-improvement-essence-skill/references/05-feedback-game-feel.md) | 操作感、反応の強弱、工夫が報われる瞬間 |
| [06 学習・難易度・テンポ](skills/game-improvement-essence-skill/references/06-learning-challenge-pacing.md) | 理解・判断・実行、進行と再挑戦 |
| [07 プレイテスト](skills/game-improvement-essence-skill/references/07-playtest-evaluation.md) | 再現、対照、測定、評価の限界 |
| [08 改善計画](skills/game-improvement-essence-skill/references/08-improvement-planning.md) | 原因の検証、実装、採用・棄却 |
| [09 面白さの創出](skills/game-improvement-essence-skill/references/09-invention.md) | 磨く、深める、生み出す、削る、前提を疑う |
| [10 戦略と奥深さ](skills/game-improvement-essence-skill/references/10-strategy.md) | 固定手順、単純な攻略、先読みの価値 |
| [11 ゲームバランス](skills/game-improvement-essence-skill/references/11-balance.md) | 期待値、分散、資源収支、成長、相互作用と運 |
| [12 遊びの循環](skills/game-improvement-essence-skill/references/12-core-loop.md) | 一手から長期の成長、システム間の波及 |
| [13 動機と報酬](skills/game-improvement-essence-skill/references/13-motivation.md) | 自発性、報酬を使う意味、失敗や終幕の余韻 |
| [14 レベルデザイン](skills/game-improvement-essence-skill/references/14-level-design.md) | 配置、学習、組み合わせ、未見の課題 |
| [15 比較試作](skills/game-improvement-essence-skill/references/15-prototyping.md) | 同条件で異なる仮説を試し、採否を決める |
| [16 独立評価](skills/game-improvement-essence-skill/references/16-independent-evaluation.md) | 初見の情報と開発者の知識を分ける |

[ジャンルによる調整](skills/game-improvement-essence-skill/references/genre-adaptation.md)、[評価基準](skills/game-improvement-essence-skill/references/evaluation-criteria.md)、[7種のひな型](skills/game-improvement-essence-skill/assets/templates/) も同梱。監査で挙げる問題の件数に制限はありません。一度の比較で変える設計条件は最大2つに絞ります。

## 検証と出典

- [難しい課題と選択テスト](tests/scenarios/advanced.md) では、実装上の不具合がないゲームでも、遊び方の違いを生み出せるかを確認します。
- リポジトリ直下で `python3 -B -m unittest discover -s tests -v` を実行すると、入力全探索、集計、スキル内の参照を確認できます。これだけではAIの判断や人の感情は評価できません。
- 必要な場合、[比較用CSVの書式](skills/game-improvement-essence-skill/references/11-balance.md) に合わせ、`python3 skills/game-improvement-essence-skill/scripts/compare_runs.py runs.csv --baseline base` で条件別の結果を集計できます。Python 3.9 以上の標準ライブラリで動作する補助ツールです。
- [短い依頼の再現テスト](tests/scenarios/short-request.md) と [ジャンル・依頼別の判断テスト](tests/scenarios/assessment.md) で判断を検証できます。
- v1 の具体例は [@gognaa の投稿](https://x.com/gognaa/status/2137959034422776174) に由来します。本質6条件は作者との議論から抽出したもので、v2 の体験6観点と体験テストは独自の拡張です。20例は各作品に合わせて検討し、数値をそのまま採用したり中毒性を目的にしたりしません。
- [変更履歴](CHANGELOG.md) · [MIT License](LICENSE)
