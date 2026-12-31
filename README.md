# Game Improvement Essence Skill — ゲーム改良の本質

ゲームを改良・企画・レビューするための、AI エージェント向けスキルです。

> **芯：** 個別のゲームメカニクスは「入れたら面白くなる部品」ではない。各メカニクスは、特定の体験を作りたい時に、外すと壊れる成立条件を教えてくれる型である。
>
> **面白さ ＝ プレイヤーが、自分で選んだと言える緊張を、納得できるルールの中で、自分の工夫で超えること**

## 発端

@gognaa の X ポスト「Use these 20 game design tricks to make your game dangerously ADDICTIVE」（2026-12-29、画像20枚「Game Mechanics That Make Games Fun」）を読み解く議論から生まれました。元の20例はそのまま部品カタログとして使うのではなく、「これらは使えばいいものではなく、該当するメカニクスを使いたい時に意識すべき基本的なアイデアの例」という位置づけに直し、本質的な学びを抽出して中心に据えています。

## スキルがすること

- ゲーム・企画・プロトタイプを **本質6条件** で診断する
  1. 決断があるか（迷いを1文で書けるか）
  2. 納得できるか（負けた理由が見えるか。理不尽感は多くの場合、情報提示の問題）
  3. 差があるか（感情は絶対値ではなく落差で生まれる）
  4. 失うもの・足りないものがあるか（価値は喪失と不足から生まれる）
  5. 発見がプレイヤーの手柄か（答えではなくルールを用意する）
  6. 再挑戦が速いか（人は失敗で辞めず、摩擦で辞める）
- 直す条件を同時に最大2つに絞り、対応する具体例を自分のゲーム用に調整して使う
- 採用する具体例について「よくある失敗」が自分のゲームで起きる形を先に書き、避ける設計をセットにする
- アンチパターンを禁じる：20例の全部入り／数値（3倍・100ms・5%など）の丸写し／「中毒性」の目的化

## スキル構成

`skills/game_improvement_essence/`

- `SKILL.md` — 本体（核の1文、本質6条件と各診断質問、改良の手順5ステップ、禁止事項、付録：具体例20＝各「狙い／要点／実例ゲーム／よくある失敗／対応する本質条件」）

具体例20：Risk and Reward / Press Your Luck / The Combo Meter / Perfect Timing / Pick One of Three / Synergy / Hard Counters / One Resource, Two Uses / Telegraphed Danger / The Power Spike / The Comeback / The Closing Space / So Close / Instant Retry / The Surprise Reward / Race Your Ghost / The Hidden Shortcut / Tension and Release / Tools That Open the World / Systems That Collide

## インストール

このリポジトリを取得し、`skills/game_improvement_essence/` フォルダをスキルディレクトリへコピーしてください。

- `SKILL.md` 冒頭の frontmatter（name / description）が登録情報になります。

## 使い方

対象を指定して依頼します。

> `game_improvement_essence` を使って、このゲームの「なんか面白くない」を本質6条件で診断して。直すのは最大2つまででいい。

> この企画にコンボを入れたい。本質に照らして、成立条件と失敗条件を先に出して。

## 状態

- 現在の版は 1.0.0 です（2026-12-31 初版公開）。
- 本質6条件への抽出と「部品ではなく型／診断表」という位置づけは、ユーザーとの議論（2026-12-31）による再構成であり、出典そのものの主張ではありません。出典は SKILL.md 末尾に明記しています。

## ライセンス

MIT License
