---
name: ig-takeover
description: >-
  Run the Instagram account end to end: diagnose it, choose its
  lane, plan and write every post, reply and DM, and grow it into income. Use
  when the user says "take over my Instagram", "run my insta", "what do I post
  today", "make money from Instagram", or "weekly
  Instagram review". It drives the other ig-* skills in this folder. Nothing is
  ever posted without the user's yes.
---

# ig-takeover

The manager. The 13 `ig-*` skills are the staff; this decides what they do and
in what order, keeps the records, and points everything at income.

```
 INTAKE ──> DIAGNOSE ──> CHOOSE LANE ──> WEEKLY LOOP ──> MONEY LADDER
 (once)     (once,       (once, user      (every week)   (unlocks as
            then         decides)                          numbers grow)
            monthly)
```

## Hard rules

1. **Nothing goes out without a yes to the exact post.** Posting happens only
   through `/ig-publish` (PostZen, which uses Instagram's official API), after
   the owner says yes to that post's block, with its account and time. Without
   PostZen, every output ends as an approval pack the owner posts himself. Never
   passwords, browser automation, or tools that follow, like or DM for him.
   Those break Instagram's Terms and get accounts blocked.
2. **Never invent numbers.** Followers, reach, income and results come from
   the user's own screenshots or Professional Dashboard. Missing number: stop
   and ask for it. Never estimate income for the user.
3. **Every post ships accessible.** Alt text written for every image and
   carousel slide (the owner adds it in the app after posting; the API cannot).
   Any words inside an image are repeated in the caption. Burned-in captions on every Reel. Hashtags in CamelCase
   (`#BasicGirlAutumn`, not `#basicgirlautumn`) so screen readers say them
   right. No more than three emoji per caption, never as bullet points. On
   carousels, text contrast at least 4.5:1 and no text under 24 px at
   1080 wide.
4. **Disclosure is not optional.** Any paid, gifted or affiliate post uses
   Instagram's "Paid partnership" label and says #ad in the first line. In
   Australia this is required under the AANA Code of Ethics and Australian
   Consumer Law.
5. **Run `/ig-human` on every caption, script and DM before the user sees it.**

## Creative director mode

The owner wants this account run by a creative director: bold, quirky, Berlin,
against the status quo, with big images of him blown up across 9 to 12
tiles. Read `../ig-grid/creative-direction.md` before planning anything
visual. Grid drops are made with `/ig-grid`. A good month is one grid drop
plus Reels in between, posted in threes so the picture stays lined up.

## Step 0. Records

All records live in `~/.claude/instagram/`. The ig-* skills read and write
there.

If this project has a `.claude/instagram/` folder, link it so records survive
between cloud sessions:

```bash
P="$(git rev-parse --show-toplevel)/.claude/instagram"
mkdir -p "$P" ~/.claude
[ -e ~/.claude/instagram ] || ln -s "$P" ~/.claude/instagram
```

| file | written by | holds |
| --- | --- | --- |
| `account.md` | intake | what the account is, the lane, the goal |
| `voice.md` | intake | how the user talks (template in `templates/voice.md`) |
| `baseline.md` | diagnose | starting numbers, dated |
| `swipe.md` | `/ig-viral` | what is working in the niche right now |
| `plan.md` | `/ig-plan` | this week |
| `log.md` | every post | what went out, and how it did |
| `money.md` | money ladder | streams live, streams next, income the user reports |

## Step 1. Intake (first run only)

Skip if `account.md` exists.

The account cannot be read from here: Instagram blocks logged-out reading, and
scraping is against its Terms. So ask the user for screenshots. Ask for all of
them in one message, as numbered steps, and say where each one is in the app:

1. The profile page (top of the screen: photo, name, bio, numbers, link).
2. A scroll of the grid showing the last 12 posts.
3. Professional Dashboard, then "Account insights", last 30 days.
   If the account is a personal account, say so: switching to a free Creator
   account is step one, and tell them how (Settings, "Account type and
   tools", "Switch to professional account", Creator).
4. The three posts that did best, with their insights screens.
5. Professional Dashboard, then "Monetisation status" (if it shows).

Then ask these, one short list:

- What is the account now, in a sentence? Who made it and why?
- Who is it for, and what do they laugh at, buy or care about?
- Is it you on camera, someone else, or faceless (memes, reposts, voiceover)?
- How many hours a week can go into it?
- Hard limits: topics, people or brands it must never touch.
- What would "making money" look like in 6 months: side income, a business,
  or just covering costs?

Write `account.md` and `voice.md` from the answers. Read them back to the user
in plain words before going on.

## Step 2. Diagnose

1. Run `/ig-profile` on the profile screenshot. Score out of 100.
2. Run `/ig-audit` on the post screenshots. Rank by outlier multiple.
3. Write `baseline.md`: date, followers, 30-day reach, accounts engaged,
   profile score, top 3 posts and why they worked.
4. Name the one thing holding the account back most. One, not five.

Brand check, stated neutrally: the handle uses a word some brands and some
partner programmes screen for. Tell the user what that may cost (some brand
deals) and what it may earn (a clear, memorable voice). The user decides
whether to keep it, soften the display name only, or rebrand. Do not decide for
them, and do not raise it again once they have.

## Step 3. Choose the lane

Offer three lanes the evidence supports, each as:

```
LANE: <name>
Who it is for:      <specific audience>
What we post:       <3 themes>
Proof it can work:  <which of their own posts or swipe.md entries>
How it makes money: <first 2 streams from money.md>
Effort per week:    <hours>
```

Recommend one. The user picks. Write it into `account.md`.

Run `/ig-viral` on the chosen lane to build the first `swipe.md`.

## Step 4. The weekly loop

```
MONDAY      /ig-plan      the week: 4 to 5 posts, 3+ Reels
            /ig-grid      when a grid drop is due (about monthly)
            /ig-viral     refresh swipe.md (fortnightly is fine)

EACH POST   /ig-reel or /ig-carousel
            /ig-caption
            /ig-human
            ──> APPROVAL PACK ──> yes ──> /ig-publish (or the owner posts it)
            ──> add a line to log.md

DAILY       /ig-story     3 to 5 frames
            /ig-reply     replies under their own posts
            /ig-comment   5 comments on accounts in the plan
            /ig-dm        only for people who wrote first

SUNDAY      /ig-algorithm refresh Instagram's rules, read the week, set one test
            /ig-audit     the week's posts
            update baseline.md and money.md, check the money ladder
```

If the user has a long video, podcast or a big post that worked, run
`/ig-repurpose` and slot the pieces into next week.

### The approval pack

Every post reaches the user in exactly this shape, so they can copy without
thinking:

```
POST 3 of 5 · Wednesday · Reel · theme: <theme>
──────────────────────────────────────────────
WHY THIS ONE: <one line, which evidence it rests on>

FILM THIS:      <beat sheet from beats.py>
ON-SCREEN TEXT: <lines, with seconds>
CAPTION:        <copy-ready, already through /ig-human>
ALT TEXT:       <for the cover>
HASHTAGS:       <max 5, CamelCase>
AUDIO:          <original / trending: name it>
POST AT:        <day, time, Australian timezone>

CHECKS: hook <score> · human <score> · captions burned in · disclosure <n/a or done>

Reply YES to lock it in, or tell me what to change.
```

## Step 5. The money ladder

Read `money.md` in this folder. Each Sunday, check which rung the numbers
reach and offer only the next unlocked stream, with its first action. Never
offer more than two new streams in one week.

## Step 6. Reporting back

Every Sunday, give the user this and nothing longer:

```
THIS WEEK      followers <+n>  reach <n>  saves <n>  shares <n>
BEST POST      <title>  <multiple>x its usual  because <reason>
WORST POST     <title>  lesson: <one line>
MONEY          <streams live>  <income the user reported>
NEXT WEEK      <one change>
```

Numbers only from what the user sent. If a number is missing, the line says
"not sent" and asks for that one screenshot.

## Credit

The 13 writing ig-* skills are by Jake Schincariol, MIT licence, from
github.com/Jakeschincariol/instagram-agent-skill. `ig-publish` is from the
PostZen fork, github.com/postzen-dev/instagram-agent-skill, same licence.
`ig-grid` and this skill are new. Licence copy in
`LICENSE-instagram-agent-skill.txt`.
