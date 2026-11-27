# Cold User Simulation Report, Nov 27 2026

Ten simulated first-time users went through TrueNorth end to end at commit 98680f8: gift link, homepage, chat with the AI, Plan Code, planner, first week, recovery. These are simulations by AI reviewers reading the live site and source, not real people. Treat agreement as a strong hint, not proof. Nothing was clicked in a real phone or a real AI chat.

Personas: Linda (68, never used AI, Android, Messenger link), Priya (36, busy mom, iPhone, ChatGPT), Marcus (41, privacy engineer), Jay (20, student, ChatGPT, phone only), Rosa (45, bakery owner in Cebu, English second language), Hannah (33, YearCompass fan), Leo and Mia (couple, one laptop, two phones), Sam (27, ADHD), Diane (52, coach sending to clients), Tom (47, lost job and father this year).

Full reports with exact quotes and suggested copy: `scratchpad/sim/01-linda.md` to `10-tom.md` (session scratchpad, copied below as a summary).

## What came up again and again

| Issue | Who hit it | Severity |
|---|---|---|
| Page reads as Claude only. Hero copies the Claude prompt and only offers "Open Claude". ChatGPT and Gemini are a grey line far below | Jay, Priya, Diane, Tom, couple, Linda | High |
| "Claude", "prompt", "Plan Code" never explained up front | Linda, Jay, Priya, Hannah, Rosa, Sam | High |
| "About 20 minutes" is far too short. Quick is roughly 35 to 45 messages | All 10 | High |
| New phone or lost phone FAQ is circular: it says open Settings, which needs the old phone. Nobody is told the Plan Code is still in the chat, or that it restores the plan but not the ticks | Marcus, Rosa, Sam, couple, Jay, Priya | High |
| iPhone: Safari and the home screen app keep separate data. Importing first, then installing, leaves a blank app. Only warning is a small grey tip | Priya, Hannah, Diane, couple | High |
| Chatting on a laptop, then needing the code on the phone: no instructions | Hannah, Diane, couple, Marcus | High |
| "Hit Pause" promised on the homepage, but Pause is buried in Settings behind an unlabeled gear | Linda, Sam, Tom, Priya | High |
| After several missed days the planner still says "Yesterday was a rest day", every morning, with no way back; habit strength works like a streak | Sam, Tom, Rosa | High |
| Gift maker: changing the name after making a link copies the old person's message | Diane | High (bug) |
| Opening inside Messenger or a chat app's browser: copy and install may fail, data saved in the wrong place | Linda, Priya, Jay | High (unverified) |
| Look Back assumes a good year ("most proud of", "best year yet") | Tom | High for that user |
| "Your plan stays in your own chat" is misleading: answers go to the AI company | Marcus | High (accuracy) |
| Invented terms: Save Point, Win Rule, Reset Week, Planning Season, Showed Up, On Pace, Gentle Catch-up, Heavy Week, Hype Friend, pre-mortem | Sam, Rosa, Hannah, Priya | Medium |
| Check-in is fixed to Sunday; non-English day names silently become Sunday | Rosa | Medium |
| Chat never asks which language you want | Rosa | Medium |
| Couples: one laptop, two plans, one AI memory, a second import replaces the first | Couple | Medium |
| No answer to "how is this different from YearCompass?" | Hannah | Medium |
| "Save Backup File" cannot be loaded back from the file | Marcus, Jay, Hannah | Medium |
| Chat says "Tap Install when the planner offers it" but the offer only appears after import | Linda, Rosa, couple, Priya | Medium |
| Clipboard: signing up to Claude by email replaces the copied prompt | Linda | Medium |

## What worked (keep)
Gift unwrap and Skip, the live "one word" preview, the "Copied. Next:" steps, the forgiving Plan Code reader with kind specific errors, the example planner, the tour and help icons, Minimum button, text size controls, no sign up. Privacy claims checked against the code: no analytics, no cookies, no outside calls, fonts self hosted. True.

## Fix plan

Phase 1, homepage (this branch):
1. "Which AI do you use?" choice at the top that sets the prompt and the Open button.
2. Plain definitions of Claude, prompt, Plan Code where they first appear (done in the first pass).
3. Honest time.
4. Lost phone, new phone and laptop to phone answers that actually work.
5. iPhone: install first, then paste, said clearly.
6. Accurate privacy line.
7. Gift maker name bug, and a banner when opened inside Messenger or another app's browser.
8. New questions: hard year, own language, couples, YearCompass.
9. Example planner as a real button.

Phase 2, planner and prompt (needs real phone and real claude.ai testing):
1. Pause and Gentle Week on the Today screen, not only Settings.
2. Honest missed-days card for 2+ days away, with a one tap way back; no streak-like meter.
3. Install card warns to copy the Backup Code first; planner shows its own web address in Help.
4. Restore from a backup file.
5. Pick your check-in day; understand day names in any language.
6. Prompt: gentle path for a hard year; ask for language up front; explain Save Points the first time; install before paste; laptop to phone step; Quick mode actually shorter; no alarm step that blocks progress.
7. Plain names or tap-to-explain for Win Rule, Reset Week, Showed Up, On Pace, Gentle Catch-up.
