# Reading stats for MangaVibe

A [MangaVibe](https://github.com/ivokolarov0/manga-vibe) plugin that shows how much you read.

![The Stats page](reading_stats/shots/stats.webp)

- **Time, pages, chapters and volumes** for today, this week, this month, this year and all time.
- **A calendar** of the last 53 weeks, and your current and longest streak.
- **The most read** series, genres, tags and authors.
- **A year in review:** its totals, the busiest month, and the series you started and finished.

It counts from when it's switched on. Everyone sees their own; admins can also pick an account, or everyone
together. It's kept in MangaVibe's database and sent nowhere; you can clear your own on the page.

## Install

It was part of MangaVibe before. **If you had it on, MangaVibe installs it by itself when it updates**, with
your settings and data.

Otherwise, in MangaVibe: **Settings → Plugins → Get more → Reading stats → Install**. Or by hand: copy the
`reading_stats/` folder from the newest release's source zip into the `plugins` folder of your data folder, then
**Settings → Plugins → Reload plugins**.

A MangaVibe that still has it built in doesn't need this one.

**Updating:** MangaVibe offers a new version in **Settings → Plugins** when one is released.

**To publish a version:** raise `version` in `reading_stats/__init__.py`, push it, then create a release tagged
`v<version>` (e.g. `gh release create v1.1.0 --generate-notes`).

## Tests

With a MangaVibe checkout next to this repo (`../manga-vibe`, or set `MANGAVIBE_DIR`):

    ..\manga-vibe\.venv\Scripts\python -m pytest        (Windows)
    ../manga-vibe/.venv/bin/python -m pytest              (Linux/macOS)

## Licence

MIT.
