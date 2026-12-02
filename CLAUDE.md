# Project conventions

Advent of Code solutions built with Blender Geometry Nodes (GN), one folder per year. Repository: https://github.com/carjimcor/aoc-blender-gn. Day numbers in these notes (day 5, day 9...) refer to 2015 unless a year is given.

## Writing style

- Keep every file short, simple and professional. English only (files, commits, PRs), even if the chat is in Spanish.
- No emojis, no shield badges, no filler.

## Private and local details

This repository is public. Never put machine-specific or personal details in tracked files: local paths, user names, operating system or tool setup, accounts, email addresses. They live in `CLAUDE.local.md`, which is git-ignored and loaded automatically next to this file. Use generic placeholders in commands (`blender`, `<tmp_dir>`) and look up the real values there.

## Layout

- `README.md`: overview, a Years section (newest first): per year a `###` heading linking its README, its Blender version and a centered strip of 5 linked thumbnails of days with an animation (2015: days 1, 3, 6, 14, 18), how to use, a note that puzzle text and inputs are not included (Advent of Code FAQ), AI use note. No license or conventions sections.
- `LICENSE`: official CC BY 4.0 text, unmodified. Never write it from memory; download it from creativecommons.org.
- `YYYY/README.md`: the year's title and puzzle link, its Blender version, its Days grid (see Media) and the badge note.
- `YYYY/dayXX/`: one folder per year, one per day inside it, `XX` zero-padded.
  - the `.blend` file, any name (2015 uses `aoc-2015-XX.blend`), plus a second one when the visualization lives in its own file (day 5: `aoc-2015-05-viz.blend`)
  - `README.md`
  - `media/`: GIF and screenshots, kebab-case names (`main-tree.png`, `material-floor.png`).
- `fonts/`: every font a `.blend` uses, once, with its license (see Fonts).
- A big self-contained part of a day (day 4: MD5) gets its own page next to the README (`MD5.md`), linked both ways, with its images in `media/<name>/`.
- Day titles and links: `https://adventofcode.com/YYYY/day/N`. Since 2025 a year has 12 days instead of 25. Day 1 is the model for a finished day README.

## Puzzle input and puzzle text

- Never commit puzzle inputs or puzzle text. `.gitignore` covers `input*.txt` and `inputs/`.
- The puzzle input goes in a String node labelled "Puzzle Input" somewhere in the tree (a String node accepts multi-line paste; a group input socket does not). It must be empty in every committed `.blend`. The user checks this. Node trees are always the user's own work: edit a `.blend` only for a file-level fix the user asks for (such as a font path), changing as few bytes as possible, then load it with `blender -b` to verify.
- Check hidden values too: a socket that is linked keeps the last value typed into it, invisible in the UI (day 4 had the input there). Search the decompressed `.blend` for the input and the answers, and show the user where anything is.
- A Bake node can pack its result inside the `.blend` (day 7), and that data can hold the input or the answers. Bakes must be empty in a committed file.
- The user may re-save a `.blend` at any time. Review `git status` and the diff before staging, and do not use `git add -A` blindly.
- The user may leave a `todo.txt` with instructions in a day folder. It is git-ignored and can hold puzzle text and answers: follow it, copy nothing from the puzzle text, and delete it when done.
- Media may show the user's own answers. That is fine, but mention it when adding it.
- An animation or thumbnail may show the input (day 5 scrolls through every string, day 18 starts from the input grid): the user accepts it, since nobody rebuilds an input from a video. Add it without asking.

## Day README

1. Title and puzzle link, then a one-sentence summary of each part in your own words (`**Part 1:**`, `**Part 2:**`). Part 2 is only visible on the site after solving part 1, so the README is where readers learn it. Never copy the puzzle text, its story, examples or answers. Then a short note from the user about the solution (ask if unsure).
2. The animation, centered with HTML and a fixed width (`<p align="center"><img src="media/animation.webp" alt="..." width="480"></p>`). Several animations (day 3) are named `animation-<name>.webp` and stacked, each in its own centered paragraph at the same `width="480"` with a caption below the image (`<br>` then `<em>Part 1</em>`).
3. A Notes list when the file needs explaining: which inputs to change, baking before playing, camera tweaks, what the visualization shows beyond the puzzle.
4. Sections in order: Solution (main tree, then each group), Visualization (overview and its groups, no image per animation frame), Materials (a `###` heading with the name above each material), Compositor. Skip what does not exist. Images come from `media/`.
   Above every node tree image goes a `###` heading with the tree's exact name in the `.blend` (the main tree's too: `### Day 1`, not "Main tree"), then a sentence about it, then the image. When one sentence covers several trees, each later tree gets its heading right above its image. A frame of a big tree has a heading with the frame's name. This applies to every page with tree images, `MD5.md` included.
5. Each year has one Blender version, given in the root README's Years section and in the year's README (2015: 5.2). If a day needs or was saved with another version, say so in that day's README. Do not re-save a file of an earlier year in a newer Blender unless needed. The decompressed `.blend` header shows the version it was saved with (`BLENDER17-01v0502` is 5.2).

## Media

- One background for every render, animation, thumbnail and idea image, in every year: `#1A1A1A`. In Blender, set the World or compositor background to hex `1A1A1A` with Color Management View Transform Standard and Look None (not AgX, not Raw), so the render keeps the exact colour. The media scripts also move a render's own background to it and round the corners with transparency (`.claude/scripts/style.py`, which holds the colour); `python .claude/scripts/style.py in out` restyles a finished image whose source is gone, such as an idea PNG.
- Upload an animation, not the MP4: GitHub does not play relative MP4 links. The user may send an MP4; keep it outside the repo and commit only `media/animation.webp` (a GIF cannot have rounded corners).
- Rendered frames (a PNG sequence the user leaves next to a day, such as `media/render imgs/`) are never committed: `.gitignore` covers folders named `render*`.
- Every day has `media/thumbnail.webp` for the Days grid in the year's README: `python .claude/scripts/make_thumbnail.py <day> YYYY/dayXX/media/thumbnail.webp [video.mp4] [webp_quality]` (quality 40 for busy clips such as day 5, to stay near 1 MB). With a video it is the animation (240x320) with a "Day 01" label below, in IBM Plex Mono from `fonts/`. A day without animation uses a still image the user picks, usually a node capture; its editor background becomes the shared background. Without either it is a placeholder of the same size that says "not solved yet". A day with several animations uses its main one (day 3: part 2). When a day is finished, replace its placeholder.
- Each year's Days grid is a centered paragraph of images, 5 per line for 25 days (`<p align="center">` with `<img ... width="19%">`) and 6 per line for 12 days (`width="15%"`), not a table: GitHub always draws table borders and sizes columns by content. Finished days are wrapped in a link to their folder; placeholders are not.
- Convert with `python .claude/scripts/mp4_to_gif.py in.mp4 out.webp [width] [fps] [webp_quality] [slow]`. `slow` plays part of the clip at another speed: `30-570x0.5` plays source frames 30 to 570 at half speed (day 7). Busy clips such as scrolling text get large; WebP quality 50 keeps them readable at about half the size (day 5). Defaults are 480 px wide and 20 fps. Any source rate works (60 or 24 fps in, 20 or 24 fps out), and the 10 s duration stays exact. A 10 s clip is about 0.8 MB. Keep animations under a few MB.
- Node tree images are captured with nodefmt (next section). If the user captures a tree by hand, they use the Capture Tree button of the nodefmt add-on, which saves the whole tree as one image.
- Thumbnails carry round badges in their top corners: `noviz` (crossed-out eye, top left) for a day without a visualization in Blender (days 4, 8, 9, 11, 12, 13, 15, 16, 17, 19 and 20), `ai` (top right) for a day with a node group or image made with AI (days 9, 13, 15 and 20; day 11 for its thumbnail and visualization idea image, a frame of an AI test visualization whose file is not in the repository; day 12 for its visualization idea image and thumbnail). Add them last, once, to a fresh thumbnail: `python .claude/scripts/add_badges.py thumbnail.webp out.webp noviz ai`. The year's README explains them under the Days grid.
- A day without a visualization may show an idea for one, drawn with Python and made-up data (`media/visualization-idea.png`, day 9), never the puzzle input. Say in the README that it was made with AI outside Blender. The image goes at the top of the README and again at the end, in the Visualization idea section that explains it. Several images of the idea (day 13: the worst and the best plan) go in that section, and the main one also at the top. The idea can also be an animation made the same way (day 13: `visualization-idea.webp`, also its thumbnail).
- Do not use Git LFS. Files are small, and "Download ZIP" on GitHub does not include LFS files.
- GitHub rejects files over 100 MB and warns over 50 MB.

## Capturing node trees

Node tree images come from the Capture Tree tool of [blender-nodefmt](https://github.com/carjimcor/blender-nodefmt), from its command line. Use `nodefmt_cli.py` from the latest `main` of blender-nodefmt (export it with `git archive` to a scratch folder; the local clone may be on another branch). Blender runs with its window and the user's own profile, so the UI scale is theirs (also in `CLAUDE.local.md`). The executable path is in `CLAUDE.local.md`.

```
blender YYYY/dayXX/<file>.blend --python nodefmt_cli.py -- --check
blender YYYY/dayXX/<file>.blend --python nodefmt_cli.py -- --capture "Day 1" --out YYYY/dayXX/media/main-tree.png --zoom 1.0
```

- The user sorts every tree with nodefmt, latest release, in the Blender version of the tree's year (a tree sorted in 5.2 fails the check in 5.3: node sizes differ), with the settings in `nodefmt.toml` at the repo root (every rule on, including opt-in and new ones, and the UI scale). Before capturing, only check, from inside the repo so it finds `nodefmt.toml`. Never `--fix` the user's file, and never check or sort with other settings: the CLI defaults leave opt-in rules off and report sorted trees as unsorted. If the check fails, tell the user.
- Capture does not hide the puzzle input: check that the "Puzzle Input" node is empty first (it must be empty in every committed file anyway).
- One Blender run per tree. TREE is a Geometry Nodes group, the compositor group, or `Material: <name>`. The capture never saves the file, so it can run on the `.blend` in place.
- For a day, capture every group, the compositor and every material it uses, named in kebab-case (`main-tree.png`, `material-floor.png`). List them with a quick Blender script (`bpy.data.node_groups`, `bpy.data.materials`).
- Use zoom 1.0 for every image of a day, so all are readable and share one scale.
- Wide images are scaled down when shown inline on GitHub. They are sharp when opened.

## Fonts

- `fonts/` at the repo root holds each font once, even when several days use it, next to its license as `fonts/<Family>-LICENSE.txt`.
- A `.blend` points to the font with a relative path (`//../../fonts/<File>.ttf` from `YYYY/dayXX/`). The user sets this in Blender, or asks for a minimal path patch.
- Each day README lists the fonts it uses, with a link to the license, for example: `Fonts: IBM Plex Mono, SIL Open Font License 1.1 ([license](../../fonts/IBMPlexMono-LICENSE.txt)).`
- Before adding a font, check its license. The SIL Open Font License allows redistribution with the license text included (IBM Plex: https://github.com/IBM/plex). Never write a license from memory; copy the official text.

## Git and pull requests

- Never push to `main`. One branch per PR, branched from an up-to-date `main`. Unrelated changes go in separate PRs.
- Rulesets on GitHub enforce this: `main` only takes pull requests, merged by squash (title from the PR, body from the commit messages), and the branch is deleted on merge.
- Branch names start with a type: `day/YYYY-XX` for a day (`day/2026-01`, `day/2015-18-glare`), `docs/`, `chore/` or `fix/` for the rest (`docs/readme-years`). `claude/` is allowed for app worktree branches. GitHub refuses any other name.
- One commit per PR. To change it, `git commit --amend` and `git push --force-with-lease`.
- End commit messages with the `Co-Authored-By` line and PR descriptions with the "Generated with Claude Code" line given by the session.
- PR description: short, with the list of files. Reply with the PR URL.
- The user reviews and merges. When asked to show changes first, do not push.
- Update the PR description when the files change.

## AI use

The README says AI is used for administrative work and git, and that the Blender files and GN are made by hand. Keep it accurate: do not present generated work as the user's node trees. A node group made with AI has a name ending in "(AI)" (day 9: Permutations (AI)); the day's README says so where it describes the group, and the thumbnail gets the `ai` badge.

## Environment

- Python helpers need `pip install av pillow numpy`. Install to a temporary folder (`pip install --target <dir> ...`, then set `PYTHONPATH`) to keep the machine clean.
- A `.blend` stores no save times, but it can store absolute paths with the user name: the file browser of the Shading workspace keeps its last folder in a fixed-size buffer. The user accepts these paths in the committed files. File times exist only on disk, not in git.
