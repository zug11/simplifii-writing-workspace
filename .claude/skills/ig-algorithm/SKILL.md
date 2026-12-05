---
name: ig-algorithm
description: >-
  Keep the account aligned with Instagram's ranking systems as they change.
  Weekly: refresh what Instagram officially says it rewards, read the account's
  own results, run one small test, and hand next week's rules to /ig-plan. Use
  when the user says "algorithm", "why is my reach down", "what does Instagram
  reward now", "weekly review", "adapt to the algorithm", or on the weekly
  schedule.
---

# ig-algorithm

Two kinds of knowledge, never mixed up:

```
WHAT INSTAGRAM SAYS        algorithm.md   (public facts, dated, labelled)
WHAT WORKS FOR THIS ACCOUNT learnings.md  (private, from the owner's own insights)
            │                     │
            └──── this week's RULES ────> /ig-plan
```

## Labels (every claim carries one)

- **CONFIRMED**: Instagram or Meta said it, on an official page or first-hand.
- **REPORTED**: reputable press quoting Instagram.
- **UNVERIFIED**: blogs, rumour. Never act on an UNVERIFIED claim alone. Test it.

## Weekly loop

### 1. Refresh (10 minutes, can run on a schedule)
Search the sources listed in `algorithm.md` > "Where to check" for anything dated
since the last entry. For each new item: add it to the change log with date,
label and URL. If it contradicts a rule, mark the old rule SUPERSEDED (keep it,
struck through). Never delete history.

### 2. Read the account (needs the owner's screenshots)
From Professional Dashboard insights for each post of the week, record in
`~/.claude/instagram/learnings.md`:

| post | type | views | non-follower % | avg watch | shares (sends) | likes | saves | follows |

Compare each post to the account's median (from `baseline.md`). A post is a
breakout at 2x median or more. Never estimate a missing number: write
"not sent" and ask for that screenshot.

### 3. One test a week
One variable only. Write it before posting:
`TEST <n>: if we <change>, then <metric> rises, because <CONFIRMED signal>.`
Next week, write the result: WIN / LOSE / UNCLEAR, with numbers. Two WINs in a
row make it a house rule in `learnings.md`.

Good test variables: Trial Reel first vs straight to followers; first-second
hook style; Reel length; post time; caption keyword phrase; collab vs solo.

### 4. Hand over
Give /ig-plan five lines max:
```
KEEP     <what worked, with evidence>
STOP     <what failed>
TEST     <this week's one test>
CHANGED  <any new Instagram rule this week, label + date>
CHECK    <any account status warning>
```

## Never
- Bots, engagement pods, follow/unfollow tools, buying anything. They break the
  Terms and get accounts limited.
- Reposting other people's work as posts. Since 30 Apr 2026 accounts that mostly
  repost lose recommendation eligibility (see algorithm.md).
- More than five hashtags.
- Advice that links the account to the owner's legal name or business, unless
  the owner asks for that.
