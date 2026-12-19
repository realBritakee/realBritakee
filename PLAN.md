# PLAN: realBritakee profile in the Kira Games look

Updated: 2026-12-19

## Goal
Chris's GitHub profile page (`realBritakee/realBritakee`) gets the look of Kira Games, so profile, apps and the Kira
Games organisation look like one family.

## Version 1
- Banner, project cards, badges and statistics cards in the Kira look (`kira-games/Design.md`): black and
  `#16171a` background, `#1d1e22` cards, Kira orange `#ffa400` as the one accent, Saira, 1 px lines, 8 px corners.
- Same content and links as today, with names brought up to date (Brita Music is now Kira Music).
- The cards are made by a small script in the repo, so a new project or a status change is one line, not hand-drawn SVG.
- The statistics workflow (`stats.py`) draws its two cards in the new colours.

## Out of scope
- The Kira Games organisation's profile page (its own `.github` repository, a later step after this one).
- New projects, new sections or new texts beyond the name updates.
- The Kira Games website.

## Assumptions
- The banner keeps "Britakee" as the name; the line under it and the orange lines become Kira orange.
- Status badges keep their meaning (IN PROGRESS, WORKING, BETA, PAUSED, PARTIALLY WORKING), with status colours
  only for status, as `Design.md` says.
- The Kira Music card links to the same releases page (`realBritakee/brita-music`).

## Technical decisions
- Cards stay SVG files in `assets/` with the Saira font embedded (GitHub shows no web fonts otherwise), made by
  `.github/scripts/cards.py` from one list of projects. Python, like `stats.py`; no new dependency.
- Badges at the bottom stay shields.io images, recoloured to `ffa400`.

## Risks and unknowns
- GitHub caches profile images for a while; the new look may need a few minutes to show.
- Embedded fonts make each SVG about 30 to 60 KB; that is how the current cards already work.

## Steps
Progress is not tracked here, only in `TASKS.md`.

### Step 1: Kira look for the profile
- Goal: `cards.py` draws banner and project cards in the Kira look; `stats.py` uses the Kira colours; README updated.
- Done when: the README preview in the browser shows banner, eight cards, badges and statistics in Kira orange and
  dark grey, all links still work, and `test_stats.py` passes.

### Step 2: Kira Games organisation profile
- Goal: a public repository `Kira-Games/.github` with `profile/README.md` in the same look (logo, short text,
  the Kira projects, Fluxer and website links).
- Done when: github.com/Kira-Games shows the README on its Overview page.
