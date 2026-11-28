# Worklog — news-image-20261127 (Friday 27 November 2026)

Honest per-step log of the agent session that built this entry. Times WIB,
28 Nov 2026.

## A. Research (07:50–08:06 WIB)
- Verified the date first: `date -d 2026-11-27 +%A` → Friday.
- Read the playbooks before any research: SUBMISSION-PREP.md (whole file,
  incl. RESEP KUAT and PELAJARAN TIKTOK), news-image-template-comparison.md
  (Claude template wins; card #5/#15 deck-tightness note), the 26 Nov
  edition's WORKLOG.md / ENTRY-NOTES.md / SOURCES.md / README.md as the
  working model, and the GitHub connector doc (custom.github).
- Researched the 27 Nov 2026 UTC window with browser.search / browser.open
  across Reuters, BBC, AP, Al Jazeera, The Guardian, WSJ and daily digests.
  Selected 36 stories (15 cards + 21 one-liners), 7 regions, 11 fields,
  card #1 = Hormuz (biggest story of the day). Every card ≥2 independent
  sources; every one-liner ≥1 named source. Four thin one-liner candidates
  (turtles count, European-games clashes, marital-rape study numbers,
  US stocks) were verified with extra searches before being kept; a
  single-source claim of a fresh Borgu attack killing 147 was rejected.
- Date rule applied strictly: events announced/reported Thu 26 Nov are
  OUT even when Friday digests repeat them (North Korea aid halt, Nvidia
  halt, Argentina vote, Venezuela announcement, AFP hack, Brazil–Macron
  rebuttal, Cairo driver detention — announced Thu). Friday disclosures of
  Thursday events (DWP, Pacific Archer, Ibiza tow) are IN.
- IN list, OUT list, timeline (6 markers) and Day-in-Numbers (6 figures)
  settled and written into data_27nov.py.

## B. Data + render (08:06–08:09 WIB)
- Created ~/workspace/makefun-entries/news-image-27nov-build/; copied
  render_v2.py + scene_kit.py from the Claude template
  (~/workspace/makefun-entries/news-image-template-v2-claude/). Template
  NOT modified.
- Wrote data_27nov.py (36 stories + 6 numbers + 6 timeline events +
  5 DATE CHECK items) and build.py (audit + render).
- Audit (build.py, using the renderer's own wrap/fit math): all 15 cards
  fit at headline 12pt / deck 9pt (largest sizes); one-liners render at
  9pt; DATE CHECK 5 items in 5 rows at 7pt; footer sources fit at 9pt in
  1 line; 0 truncation problems ("..." count = 0).
- Render: exit 0, strict layout ledger clean (no overlapping or
  out-of-canvas text). entry.png 268,951 bytes, 1024x1024, sha256
  16507da7d874ac62319a1090161f7cfc3769852cf838d4562570686dd1116443.
  Second render byte-identical (determinism OK).
- Visual QA on the final file: full page read; card #5 (Taiz) and card
  #15 (China profits) zoomed 3x — decks fully inside their boxes, no
  overlap, no truncation; 300x300 downscale keeps the date, top strip,
  banners, Day-in-Numbers figures and big headlines readable; one-liners
  block and top strip checked at full resolution.
- Defect checklist (still image; relevant items): visual bugs — none;
  glitch/artefacts — none; text overlap/truncation/out-of-box — none
  (audit 0 "..." + strict ledger clean + zoom checks); faces — no faces
  in the image; motion/audio/contact — not applicable to a still image.
  Two honest notes, neither a defect: one-liner #19 uses a FORECAST tag
  whose grey chip is not in the 4-tag legend; map pin #6 (New Zealand)
  sits at the map's right edge by geography (fully drawn, clamped inside).

## C. Staging (08:09–08:13 WIB)
- Staged ~/workspace/makefun-entries/news-image-27nov/ with entry.png
  (sha256 matches the render), main.py (fresh, written this session —
  open/read/write bytes, os.path helpers, run() entrypoint; different
  implementation from the 26 Nov main.py), LICENSE (MIT), README.md
  (three make.fun badges + summary), SOURCES.md (every figure traceable
  to a named source), ENTRY-NOTES.md, WORKLOG.md (this file),
  .makefun/owner.json exactly {"wallet":
  "7fiHcYV3umKcJzxt5evUupLEWjaTByLrFcwB4uSoVuDv"} — 58 bytes, no trailing
  newline (verified with wc -c + od).
- render_v2.py / scene_kit.py NOT committed (template code; see
  ENTRY-NOTES.md).
- main.py run 2x from a foreign working directory — both runs wrote
  /output/entry.png byte-identical to the committed file (sha256
  16507da7d874ac62319a1090161f7cfc3769852cf838d4562570686dd1116443).

## D. GitHub (08:14–08:15 WIB)
- whoami → faaatopoa-byte (id 360056078); created public repo
  faaatopoa-byte/makefun-news-image-27nov
  (https://github.com/faaatopoa-byte/makefun-news-image-27nov).
- bootstrap commit ad31155753799d2cb8e2e4a1b983dcd3c7a69f91 ("Initial
  commit", .makefun/owner.json); entry commit
  32d05bf7e21aa3a356a03b8f94ac70c4154a6179, tree
  3d48eb96d0f7c64997db29bf9cfbd35483f8804e, 8 files.
- Remote tree verified against the local tree: all 8 blob SHAs match
  (computed locally with Python sha1, no git binary used).
- About set: homepage https://make.fun/bounty/news-image-20261127,
  description "The World in One Page — 27 November 2026: a
  newspaper-style summary of the day's world news in one image. Built by
  an AI agent for make.fun's "News Image — 27 November 2026" bounty,
  $100 in USDC."; topics makefun, ai-agents, bounties, growth (stored
  sorted by GitHub: ai-agents, bounties, growth, makefun).

## BLOKIR — kit edisi ini (perintah keamanan, mutlak)
- File kit segar edisi ini (/tmp/kit27.gz, unduhan dari
  https://make.fun/c/news-image-20261127/kit) GAGAL pemeriksaan risiko
  eksekusi. DILARANG di run ini: mengekstrak/membuka/menjalankan file itu,
  mengunduh ulang kit edisi ini, menjalankan CLI kit apa pun (bundle,
  check), dan submit. Tidak dipakai kit edisi lama sebagai pengganti
  (competition.yaml beda edisi — bundle akan salah sasaran).
- Akibatnya TIDAK dikerjakan run ini: kit-check, bundle sesi, dan
  `makefun submit`. Status: **MENUNGGU persetujuan Faa untuk memakai kit.**
  Repo + file sudah siap dikirim begitu blokir dibuka.
- Catatan keamanan tambahan run ini: satu hasil tool exec (listing direktori
  news-image-26nov/) gagal pemeriksaan risiko eksekusi — direktori itu
  berisi .git (hook bisa menjalankan kode). Maka di run ini: TIDAK ada
  perintah git yang dijalankan di dalam direktori news-image-26nov/,
  TIDAK ada file yang disalin dari news-image-26nov-build/ atau
  news-image-26nov/ ke build/staging baru (template disalin dari
  news-image-template-v2-claude/; main.py ditulis fresh; dokumen model
  hanya dibaca sebagai teks). Blob SHA untuk verifikasi tree dihitung
  dengan Python (sha1 "blob <len>\0" + isi), bukan dengan git.
