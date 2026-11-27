# TrueNorth AnnualCompass

A free Christmas gift: a guided annual planning prompt for Claude, plus a hosted planner app.

- `public/index.html`: the unwrapping gift page (built, do not hand edit)
- `public/app/`: the planner PWA (paste a Plan Code, three themes, offline)
- `prompt.md`: the magic prompt (canonical copy also in the vault at life/TrueNorth-Magic-Prompt.md)
- `src/gift-template.html` + `build.py`: rebuild the gift page after editing the prompt

Deploy: `python3 build.py && npx wrangler pages deploy public --project-name=truenorth-compass --branch=main`
Live: https://truenorth-compass.pages.dev  ·  personalize with `?to=Mom&from=Dwad`
