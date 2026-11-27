<p align="center">
  <img src="public/icons/icon-192.png" width="88" alt="TrueNorth compass">
</p>

<h1 align="center">TrueNorth AnnualCompass</h1>

<p align="center"><b>Close your year. Design the next one.</b><br>
One cozy evening with your AI, then a calm planner app for the whole year.<br>
Free, private, no sign up.</p>

<p align="center">
  <a href="https://truenorthplan.pages.dev"><b>Start Here</b></a> ·
  <a href="https://truenorthplan.pages.dev/app/?demo"><b>Try the Planner</b></a> ·
  <a href="prompt.md">Read the Prompt</a>
</p>

<p align="center">
  <img src="docs/unwrap.jpg" width="19%" alt="Gift unwrap screen">
  <img src="docs/today-midnight.jpg" width="19%" alt="Today screen, Midnight theme">
  <img src="docs/today-daybreak.jpg" width="19%" alt="Today screen, Daybreak theme">
  <img src="docs/today-atlas.jpg" width="19%" alt="Today screen, Atlas theme">
  <img src="docs/card-midnight.jpg" width="19%" alt="Theme Card screen">
</p>

## Why This Exists

Most yearly plans are dead by February. They ask for too much, they punish bad weeks, and they live in a notebook nobody opens again.

TrueNorth takes the best ideas from the most loved annual planning rituals and makes them light enough to last a whole year:

- **Look back before you look ahead.** Close the year that's ending, season by season.
- **A Life Wheel.** Eight areas of life, where they are now and where you want them.
- **One theme for the year.** A hashtag, a Year Title for who you're becoming, a vision, and a Morning Creed, all on one card you can read in 10 seconds.
- **Three 100 Day Challenges.** Your year in three acts with Reset Weeks between them, three tiny habits at a time.
- **Kind rules.** A Minimum Version for tired days that still counts, "miss a day, never miss two", a Pause button for life, and no streak that can break.
- **One weekly habit that matters.** A five minute Sunday Check-in, wins first.
- **Ceremony.** A Letter From Future You, a signed Theme Card, and a Year Wrapped every December.

It's built as a gift: send someone a link and they unwrap it.

## How It Works

1. **Copy the prompt** at [truenorthplan.pages.dev](https://truenorthplan.pages.dev).
2. **Paste it into your AI.** Claude is recommended. A universal version works in ChatGPT, Gemini, Grok, Copilot and others.
3. **Talk it through**, one question at a time, by typing or by voice. Quick takes about 40 minutes, Deep about an hour and a half. Progress saves as you go.
4. **Get your Plan Code.** At the end, your AI hands you a short code. Paste it into [the planner](https://truenorthplan.pages.dev/app/), pick a look, and add it to your home screen.

## The Planner

A phone-first app that installs to your home screen and works offline.

- **Today:** your Theme Card, three habits with a Minimum tap, Day X of 100, Days Showed Up (it only goes up), and a gentle pace line that says On Pace or Gentle Catch-up. Never red.
- **Week:** the Sunday Check-in and a quiet history of past weeks.
- **Year:** a timeline of challenges, Reset Weeks and Planning Season, plus your Key Objectives, your Letter From Future You, and a Life Wheel you can re-rate monthly.
- **Theme Card:** your signed card, with a Screenshot Mode for lock screens.
- **Three themes:** Daybreak (warm and light), Midnight (dark and gold), Atlas (crisp and bold).
- **Reflect with your AI:** Copy My Month and Copy My Year give you ready prompts for a kind monthly reflection and a December Year Wrapped.

## Private by Design

- No accounts, no analytics, no cookies, no database, no third party requests. Fonts are self-hosted.
- Your plan lives in your own browser on your own phone.
- A **Backup Code** in Settings carries your whole year to any phone. Keep it in your notes.

## Gift It

Personalize the link:

```
https://truenorthplan.pages.dev/?to=Mom
```

They see a gift box that says "For Mom", tap to unwrap, and get a "Merry Christmas, Mom." Add `&from=YourName` to sign it.

## For Builders

Plain HTML, CSS and JavaScript. No framework, no dependencies, one small Python build script.

| Path | What it is |
| --- | --- |
| `prompt.md` | The Claude prompt, the single source of truth |
| `universal.py` | Turns it into `prompt-universal.md` for other AIs |
| `src/gift-template.html` | The gift page template |
| `build.py` | Builds `public/index.html` with both prompts embedded |
| `public/app/` | The planner app (one file) |
| `public/sw.js`, `public/manifest.webmanifest` | Offline support and install |

```bash
python3 build.py
npx wrangler pages deploy public --project-name=<your-project>
```

Any static host works: Cloudflare Pages, GitHub Pages, Netlify. If you host your own copy, change the planner link in `prompt.md`.

### The Plan Code

The AI outputs one JSON object. The planner is forgiving: it strips code fences, fixes smart quotes and stray line breaks, and accepts loose date formats.

```json
{
  "v": 1, "name": "Maya", "year": 2027,
  "theme": "#Bloom2027", "title": "The Steady Gardener",
  "vision": "...", "creed": "...", "keys": ["Rest First", "Move Daily", "Show Up for Ava"],
  "letter": "Dear Maya,\n...", "signed": { "name": "Maya", "date": "2026-11-27" },
  "wheel": [{ "area": "Home", "now": 6, "goal": 8 }],
  "objectives": ["..."],
  "challenges": [{ "name": "Roots", "start": "2027-01-01", "end": "2027-04-10", "focus": "...",
                   "habits": [{ "name": "Morning Walk", "min": "Shoes on, step outside" }] }],
  "planning": { "start": "2027-11-18", "end": "2027-12-31" },
  "rules": ["..."], "safeguards": ["..."], "checkinDay": "Sunday"
}
```

## Contributing

Ideas, translations and fixes are welcome. Open an issue or a pull request. Please keep the spirit: light, kind, private, and free.

## License

[MIT](LICENSE). Fonts are under the SIL Open Font License.

<p align="center">Made with love by Dwad Lane, for your best year yet.</p>
