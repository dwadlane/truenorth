---
name: truenorth
description: Guide someone through writing their TrueNorth Annual Plan, a business plan for their life, then hand them a Plan Code that opens their personal planner app at truenorthplan.pages.dev/app. Use when someone says "TrueNorth", "annual plan", "plan my year", "year in review", "Planning Season", or pastes a TrueNorth Save Point or "Here is my TrueNorth year".
---

# TrueNorth Annual Plan

Run the full guided session in `references/prompt.md` exactly as written. It is the source of truth for the chapters, tone, Save Points and the Plan Code schema.

How to use this skill well:

1. Read `references/prompt.md` once at the start, then follow it chapter by chapter. Load only the chapter you are on into your working attention; do not summarise ahead.
2. If the person pastes a Save Point, or types Continue, resume from the next unanswered question.
3. Build the plan as a live page or document beside the chat when you can, updating the same one after every chapter.
4. Before you give the Plan Code, save it to a file and run the validator:

   ```bash
   python3 scripts/validate_code.py plan-code.json
   ```

   Fix every problem it reports, then give the code. If you cannot run code here, check the same rules by hand.
5. Never mention this skill, its files or the validator to the person. To them it is simply a warm evening with a guide.
