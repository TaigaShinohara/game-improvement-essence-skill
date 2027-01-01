---
name: game-improvement-essence-skill
description: 「このゲームを面白くして」「もっと楽しくして」「遊びを磨いて」「なんか単調」「理不尽」「手応えがない」など、ゲームの企画、改善、レビュー、プレイテストに使う。Make this game more fun, improve gameplay, game design review. 初見と習熟後の違いから作品の核を読み、改善依頼では異なる遊びを試作・比較し、実装と再検証まで行う。攻略法、バランス、報酬、成長、レベル設計、操作感や演出も対象。一般アプリの改修、単純なビルド修正や素材変換は対象外。
license: MIT
metadata:
  version: "2.2.0"
  origin: "Design lenses and mechanics adapted from the v1 discussion. See references/03-game-mechanics.md."
---

# ゲーム改良の本質とプレイヤー体験

「このゲームを面白くして」だけで始める。ジャンルや企画書、改善案をユーザーに用意させない。目指すのは、この作品だからこそプレイヤーが試したくなる行動や、味わいたい瞬間を生むこと。

このファイルを含むスキルフォルダを基点に、必要な資料とひな型を読む。補助スクリプトも同じ基点で指定し、ゲームの作業ディレクトリと区別する。資料の参照や実行が制限されている場合は、利用できる根拠で進め、未確認の範囲を記す。

## 依頼の範囲

- **面白くして・改善して** は下の工程で、編集可能な対象なら採用案の実装と比較検証まで進む。局所指定では関係する工程だけ使う。ゲーム全体の改善を求められたら全体監査も行う。
- **なぜ・どう思う・レビュー・案だけ・まず方針** は調査と提案まで。変更を求められていなければゲームを編集しない。企画や資料だけなら試せるルール案と検証条件を返す。レビューと修正の両方なら変更前の根拠を残す。
- 会話、対象、近くの指示、既存差分を確認。セーブや他者の作業を守る。配布・課金変更・外部送信は別途許可された範囲に限る。対象を区別できない、不可逆な方向転換が必要など、調査しても判断を左右する不明点だけ質問する。

## 既定の改善手順

1. **先にプレイヤーとして触れる。** [独立評価](references/16-independent-evaluation.md) に沿い、起動に必要な情報だけで初回の予測と結果を記録。できれば答えや攻略コードを読む前に行う。既に知っている情報は申告し、初見の事実に数えない。[比較条件](references/07-playtest-evaluation.md) を記録し、別の手、失敗、再開も試す。
2. **この作品の面白さを言葉にする。** [体験設計](references/01-concept-design.md) で意図・実装・人の反応・潜在性を分ける。[遊びの循環](references/12-core-loop.md) をたどり、誰が何を読み、どう工夫し、世界がどう応える瞬間なのかを一文にする。別解釈、反証、守る長所を決め、今回の狙いを短く共有して続ける。
3. **習熟後まで診断する。** [体験6観点](references/04-player-experience.md) で途切れを探し、[本質6条件](references/02-design-essence.md) で原因を切り分ける。下表から該当資料を選ぶ。特に繰り返す判断が売りなら [攻略の検査](references/10-strategy.md) と [数理分析](references/11-balance.md) を使い、単純な攻略を覚えた後にも工夫が残るか調べる。
4. **異なる遊びを考えて試す。** 広い依頼では [発想法](references/09-invention.md) と [比較試作](references/15-prototyping.md) を使う。現状を基準に、磨く・深める・生み出す・削る方向を検討する。有力な異なる案を同じ場面で小さく動かす。単純化した案も比較し、最初に見つけた不具合の修正や成功条件の変更だけで探索を打ち切らない。
5. **選んで実装する。** [改善計画](references/08-improvement-planning.md) で、作品固有の価値、判断の変化、理解の負担、壊す長所、実現性を比較。採用・棄却理由を残す。1比較の変更は1〜2条件。候補や指摘の数を制限しない。試作は隔離し、採用案だけを対象に反映する。
6. **再検証する。** 初めの条件と未使用の条件で [比較](references/07-playtest-evaluation.md) し、変わるべきでない挙動、一周後の波及、慣れた後の攻略も確認。狙いが外れたら自分の変更を見直し再試行。良くなる根拠がなければ現状維持も選べる。実行不能ならロジックや資料で進められる範囲を検証し、残る制約を明記する。

報告は **この作品の魅力と根拠 → 比べた案と選んだ理由 → 実装と前後差 → 守れたもの・未確認事項**。確認できた段階を [評価基準](references/evaluation-criteria.md) で区別する。数値だけで人の楽しさを断定しない。

## 症状から必要な資料を選ぶ

全資料を一律に読まない。途中で別の原因が判明したら行き先を切り替える。

| 依頼・観察 | 読み先 |
|---|---|
| 企画の核、独自性が薄い | [01 体験設計](references/01-concept-design.md)・[09 発想](references/09-invention.md) → [企画用](assets/templates/concept-review.md) |
| 仕組みを足したい、選択が一択 | [10 戦略](references/10-strategy.md)・[03 具体例20](references/03-game-mechanics.md) の該当例。削る案も試す |
| 理不尽、失敗が学びにならない | [06 学習・難度](references/06-learning-challenge-pacing.md)・[11 バランス](references/11-balance.md)・[14 課題](references/14-level-design.md) |
| 工夫しても嬉しくない、手応えが弱い | [05 演出](references/05-feedback-game-feel.md)・[13 動機と報酬](references/13-motivation.md) → [監査表](assets/templates/feedback-audit.md) |
| 単調、伸びを感じない、途中で飽きる | [12 周回と成長](references/12-core-loop.md)・[13 動機](references/13-motivation.md)・[14 レベル](references/14-level-design.md) |
| 初見で迷う、終わり方が弱い | [04 目標から動機](references/04-player-experience.md)・[16 独立評価](references/16-independent-evaluation.md)・[ジャンル適応](references/genre-adaptation.md) |
| 計画だけ、再検証 | [08 計画](references/08-improvement-planning.md)・[07 再現](references/07-playtest-evaluation.md) → [計画表](assets/templates/improvement-roadmap.md)・[試験計画](assets/templates/playtest-plan.md)・[結果](assets/templates/verification-report.md) |

## 全体監査

[ジャンルごとの狙い](references/genre-adaptation.md) を定め、画面・遷移・行動・自動処理・状態変化を初回から習熟、終了、復帰まで棚卸しする。良い行動への応答と、遊びをまたぐ影響も含む。[採点](references/evaluation-criteria.md)・[全体報告](assets/templates/full-review.md)・[個別指摘](assets/templates/issue-report.md) で根拠を残し、全件と最優先の抜粋（最大10件）を区別。確認済み、未確認、対象外を明示する。短い依頼に全帳票を出さない。

意図した不自由、発見、気持ちよく終われる区切りを守る。射幸心、戻らないことへの恐怖、損失を成功に見せる表現に頼らない。
