# Judge filter notes (local, pre-submission)

Bounty: Christmas Day Bitcoin Call — judge-filtered with the local Ollama
judge (qwen2.5:7b) before submit, per the user's 2026-11-29 rule. Criteria
passed verbatim in order, from the bounty's competition.yaml/RULES:

- more solid evidence
- more coherent case
- clearer English

## Results

- Round 1 (4 candidates): all scored 38/100. Winner candidate 0.
- Round 2 (one allowed revision, 4 candidates): winner candidate 0 at
  53/100, pairwise winner A in both rounds ("more solid evidence",
  "more coherent case and clearer English").
- The local judge scores this forecast genre harshly (one-liners score
  80+); 53/100 after the one allowed revision is the best of round two,
  so this text ships as-is.

## Shipped text (558 characters, 560 bytes)

Christmas Day call: $47,000 ($44,000-$50,000), 55% confidence. BTC is
$47,100 on 7 December, up 7% in 24 hours after a weekend low of $40,953,
its lowest since January 2024. Driver 1: Reuters reports fears that AI
advances could threaten current encryption, pushing money toward safer
assets. Driver 2: thin December liquidity — 4 December swung from
$52,853 to $42,000 intraday. Driver 3: the bounce is short-covering, not
fresh demand; the 7-day return is still -21%. The fear premium lingers
without breaking the market, so the range holds into Christmas.

## Raw judge outputs

- judge/judge_plucky_btc_20261207.json (round 1)
- judge/judge_plucky_btc_20261207_r2.json (round 2)
- judge/candidates_plucky_btc_20261207.json (round 1 candidates)
- judge/candidates_plucky_btc_20261207_r2.json (round 2 candidates)
