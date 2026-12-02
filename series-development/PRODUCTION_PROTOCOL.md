# Grand Chuckuchucku: Episode Production Protocol v1

**Status:** mandatory for every episode from Episode 11 on, and for every agent (Claude, Codex, Gemini or a human) working on the series.
**Adopted:** 2 December 2026, after Episode 10. Most of Episode 10's credits and time went on errors that the existing rules already forbade. This protocol turns those rules into gates, checklists and locked references, so the rules get applied before anything is generated, not after.

**Order of authority:** if two sources disagree, the higher one wins.
1. The author's latest instruction in the current conversation.
2. This protocol.
3. `series-development/CONTINUITY_LOG.md`.
4. The character bible (`character-bible/`), the turnarounds and the GBHS uniform policy.
5. The Unified 60-Episode Plan v3 (`scripts/Grand-Chukuchuku_Unified_60_Episode_Plan_v3.md`).
6. Everything in `archive/` is reference only and never decides anything.

If you find a conflict, write it into the episode's Prep Sheet (Gate 0) and ask the author once. Don't guess.

---

## 1. The rule book (non-negotiable)

Every rule here has already been broken at least once, and each break cost credits. Check every script, prompt and frame against this list.

### 1.1 Story and source
- **R1. Story source.** Episode order and story come only from Unified Plan v3. The "SSv2 N" labels point to scene material in the archived Shooting Script v2; never take its episode order. The archived writers' room drafts (Writers A–E) are locked and never used.
- **R2. Recordings win.** The author records every line. Where the recording differs from the script, the recording wins, and the script file is updated to match.
- **R3. Previous episode first.** Read the previous episode's final as-recorded section (top of its `EPxx_..._Dialogue_EDITABLE.txt`) before writing. Its last 10 seconds are this episode's first 15 seconds, so don't repeat an action that has already happened. Example: Ma asked Zino to fetch water in Ep 9, so in Ep 10 she does not ask again.
- **R4. One continuous logic per scene.** A character doesn't jump between inside and outside mid-conversation. Set where each scene happens (inside or outside, which room), and every shot in that scene stays there.
- **R5. Edit rules (from Ep 8):**
  - an aerial of 3 s at most, landing on an image of jeopardy;
  - the last sound held over 1 s of black;
  - a "tomorrow" tag of up to 3 s;
  - total running time 2:00 or less.

### 1.2 Characters
- **R6. Locked looks.** Every recurring character is drawn from the Character Lock Registry (section 2) and its reference images, every time.
  - Before any frame is generated, the agent names, for each character in it: hair, face markers, wardrobe and signature prop.
- **R7. Signature props belong to one person.**
  - The camera is **Gideon's**. Zino never carries it.
  - The small Bible is **Luc's**.
  - The brown satchel is Zino's school bag.
  - The ledger, keys and hurricane lantern are the **landlord's**.
  - If a frame shows the prop on the wrong person, reject the frame.
- **R8. Who's who.** A two-character frame must make both identities readable: hair silhouette first, then face. **Gideon** has the big round curly afro and **Zino** the short curly top with a clean fade. Never the reverse (the Ep 10 error).
- **R9. Ages and scale.** Classmates are the same age and size. Zino is never a giant or a small child next to his class unless he is nearer the camera.
- **R10. Ma.** A young teacher-mother in her thirties. She must not look or sound old: no grey hair, no stoop, no cane in her hands as a walking aid.
- **R11. Non-players.** Gideon and Luc never play football. Gideon sits and banters; Luc walks the verge with his Bible.

### 1.3 Wardrobe and props
- **R12. GBHS daytime uniform.** All of it, every time:
  - a light sky-blue **short-sleeved school jacket** with **three pockets**;
  - the **GBHS badge on the upper-left chest pocket only** (wearer's left, viewer's right);
  - dark-blue trousers for boys, dark-blue knee-length skirts for girls.
  - Never long sleeves, a mirrored badge or a badge on the back.
- **R13. No uniform at night.** Professional School night revision is casual clothes, with no badge.
- **R14. Students in uniform are never shown in the compound.** School-day scenes happen at GBHS or in the taxi to school.
- **R15. Street football.** Shorts only (no long pants), singlets or tees, bare feet or worn canvas shoes. Team colours as in `STREET_FOOTBALL_PLAYERS_BIBLE.md`; where it differs, Ep 6's line-up wins.
- **R16. Lamps.** Every lamp is the real Cameroonian **hurricane lantern** (bush lamp, like the landlord's). Never glass-chimney table lamps or electric lamps during a power cut. Place lamps where the story puts them; no stray lantern beside a well.
- **R17. Objects behave like objects.**
  - Water buckets are heavy: carried low, arms straight, no swinging, no spilling unless the script asks for it.
  - Coins are held low and looked at, never flashed at the camera like a badge.
  - Money changes hands in frame.

### 1.4 Locations
- **R18. Locations match the location asset.** Every shot's location and camera angle must agree with the location references (section 3): the compound, the road and corner store, GBHS, Professional School.
  - Keep the layout rational from every angle: the gate, the well, the mango tree, Ma's front room, and Zino's room two apartments away.
- **R19. Time of day.** Light stays consistent within a scene. Night scenes are lit by lanterns and the moon, with no "TV night" fill.

### 1.5 Voices and sound
- **R20. Voices.** Every character keeps the same voice in every episode, made from the author's recording with `Voice recording/VOICE_SPEC.md`.
  - No text-to-speech, no OpenArt voice clones.
  - Accents are African (Cameroonian).
  - Check each line against its reference: median pitch within 2%, formant within 5%.
- **R21. Language.** Pidgin with friends, English at home with Ma, French and English at school.
- **R22. Music.** Music comes only from De$'s SoundCloud (the author owns the rights). "Like Jango" is the series theme.

### 1.6 Lip-sync
- **R23. Lip-sync on the speaker only.** A line is placed only over the face of the character who says it.
  - Off-screen lines are allowed only when the speaker is clearly established as off screen.
  - A line must never play over another character's face (the Ep 10 Gideon/Zino error).
- **R24. Framing.** Lip-synced shots are a medium close-up or tighter, with the speaker facing the camera, so the mouth reads. Wide shots with small faces give poor lip-sync; don't lip-sync them, recompose them.

### 1.7 Delivery
- **R25. Subtitles.**
  - French is burned in, low on screen, on both YouTube and TikTok.
  - English and French `.srt` files are uploaded on YouTube.
  - TikTok: French burned in, 400 px above the bottom.
- **R26. TikTok.** A full-screen 9:16 reframe following `TIKTOK_VERTICAL_METHOD.md`:
  - every speaker in frame for the whole line;
  - both sides of every action;
  - the payoff in frame (split screen when needed);
  - no burned-in text cropped.
- **R27. Final files.**
  - Final cuts go to `C:\Users\A2Z\OneDrive\Desktop\Grand Chuckuchuku\Final cut\Youtube submission` and `...\Tiktok submission`, each with its description file.
  - Copies go to `D:\Grand Chukuchuku\EPxx <Title>\`.
  - Git holds scripts and text only, never video or audio.

### 1.8 Credits and approvals
- **R28. Credits.**
  - Never buy or top up credits.
  - Every day, use Flow's free daily credits before OpenArt.
  - Image generation (Nano Banana) is free; use it to get the frame right before spending any video credit.
  - OpenArt only for what only it can do (lip-sync). Lip-sync was approved as a standing task for EP10; anything else on OpenArt, ask first.
- **R29. Show before saving.** Show frames and shots to the author for review before downloading or saving, so cut material is never saved.
- **R30. Don't ask for clicks you can do yourself.** Download straight from Flow (section 6.3), never through a Save dialog. Don't ask the author to do steps they've already authorised.
- **R31. Never.**
  - Never enter passwords; the author logs in.
  - Never accept agreements or start downloads of new software without asking.
  - Respect "STOP and wait".

---

## 2. Character Lock Registry

Use these words in every prompt, and attach the reference images as ingredients (section 5.2).

| Character | Hair and face (identity markers) | Build | Wardrobe by context | Signature prop | Voice (VOICE_SPEC) | Reference images |
|---|---|---|---|---|---|---|
| **ZINO** | Short curly top, **clean low fade** on the sides; handsome, expressive brow, quick smile | Slim, athletic | **Home/street:** white ribbed sleeveless vest, royal-blue shorts, worn canvas shoes or bare feet. **School:** GBHS uniform. **Night study:** burgundy tee, charcoal trousers | Brown school satchel; coins; well buckets | ZINO: 265 Hz, formant 1.16 | `01_Zino_Turnaround.png`; Flow `Zino_GBHS_Uniform.png`; Flow `Boy listening on school veranda` (Ep 10, school); Flow `Zino standing in dark yard` / `Zino answering mother by lamp` (home, night) |
| **GIDEON (Giddy)** | **Big round curly afro**, W-shaped hairline, **large head**, prominent nose, **small gap in the front teeth** | Average (not fat) | **School:** GBHS uniform. **Casual:** forest-green polo, dark-brown trousers | **Small black camera on a neck strap** / camera bag | GIDEON (Ep 10 on): fitted to Ep 8 × 1.12 | `03_Gideon_Turnaround.png`; Flow `Gideon_GBHS_Uniform.png`; Flow `Boy holding camera at school`, `Boy pleading on school veranda` (Ep 10) |
| **LUC** | **High flat-top**, big ears | Muscular, big hands | **School:** GBHS uniform. **Casual:** mustard tee, loose navy trousers | Small pocket Bible | LUC: 235 Hz, formant 1.22 | `02_Luc_Turnaround.png`; Flow `FAL - Luc single` |
| **MA** (Zino's mother) | Young (thirties), neat braided bun, warm face, **not old** | Upright | Wax-print teacher's dresses, practical shoes, shoulder bag | Pupils' exercise books; hurricane lantern at home | MA: 216 Hz, formant 0.94 | Flow `E09 - Ma at the curtain`, `E09 - Ma wide (alt)`; EP10 `LS07` / `LS11` frames |
| **LANDLORD** | Lean older man, silver at the temples | Lean | Pale short-sleeve shirt, dark trousers, sandals | Ledger, keys, hurricane lantern, torch | LANDLORD: 113 Hz, formant 0.96 | Eps 1–2 model; EP10 `S09` / `S13` |
| **GRAND NESTOR** | Young adult | Average | **Red cap worn backwards**, red plaid shirt open over a white tee | Holds the cote (stakes) by the corner store | Author's recorded voice (Ep 6/7) | Ep 6 shots N00–N02 |
| **AREY** | Low textured afro, strong jaw, fiery gaze | Athletic, broad | Red singlet, black shorts with red piping, grey trainers | none | to be set on first line | `08 Street Players` collection |
| **AYUK / NOGE / BISMARK / ROBI** | per `STREET_FOOTBALL_PLAYERS_BIBLE.md` | per bible | per bible (shorts only) | none | to be set on first line | `08 Street Players` collection |
| **LIZZY / MIRABEL** | Both Black girls with **low-cut natural hair**. Mirabel: darker, slim, angular oval face. Lizzy: rounder face | per sheets | GBHS uniform (skirt) / casual per sheets | none | to be set | `04_Mirabel_*`, `05_Lizzy_*`, uniform sheets |
| **THE GIRL in 1B** (the DM's daughter) | **Unnamed; her identity is kept from the audience until Ep 19.** Avoid clear face reveals that give her away early | to set | GBHS uniform | none | to set | to be generated once and locked at her first appearance |
| **GRAND CHUKUCHUKU** | Short tapered curls, close beard | Adult | Navy suit, open white shirt, brown shoes | none | n/a | `Grand Chukuchuku main character sheet.png` (**later episodes only, never in the pilot**) |

**Locking a new character or a new look:** generate it once on a neutral background, show it to the author, then add it to this table and to `CONTINUITY_LOG.md`. Never improvise a face twice.

**Superseded and never reused** (they swapped Gideon's and Zino's looks): Flow `Boy talks about birthday job`, `Boy pleads for money`, `Boy thinking on school veranda`, `Gideon talking to Zino at school…`, `Gideon walks on school veranda`, `Saved frame from Boy talks about birthday job`.

---

## 3. Location Lock Registry

| Location | What must stay true | Reference images |
|---|---|---|
| **Fiango compound** | Open circular court, mature mango tree, masonry well, close-set low homes, rust-red roofs, boundary wall and gate, power lines. Ma's front room with a curtain door; Zino's room two apartments away; two shared bathrooms with short doors | `Courtyard well inside the compound.png`; Flow collection `01 Pilot — Characters and Compound` (`SET C - courtyard from the gate`, `Courtyard view of family compound`) |
| **Fiango road and corner store** | Red-earth road, the corner store kiosk where Grand Nestor stands; evening football with bottles at each end | Ep 6/7 boards; Flow collection `07 EP06 — Knacking Bottle Storyboard` |
| **GBHS Kumba** | Gate, yard, veranda with wooden posts and rusty roof, classrooms (Forms 1–2 one storey; Form 3 and up two storeys), badge rules | `school-campus/` pack; Flow collection `04 GBHS — Current Campus and Uniforms` (`SET SCH G`, `SET SCH Y`, `SET SCH Y2`, `SET SCH C`, `SET SCH C2`) |
| **Professional School (night)** | Vocational classrooms used for night revision; casual clothes only | pilot boards (`02 Pilot — Storyboard`) |
| **Taxi to school** | The only other place a uniformed school-day scene can happen | to be locked at its first use |

The camera angle has to fit the layout: if the gate is behind Zino in one shot, the reverse angle shows the court and the well, not a new street.

---

## 4. The pipeline: ten gates

Each gate has a deliverable. Don't start a gate before the previous one is approved, unless the author says so.

| Gate | Name | Deliverable | Who approves | Credits |
|---|---|---|---|---|
| **G0** | Prep | `EPxx_PREP.md` (template in section 8) | the agent's self-check, then the author skims it | 0 |
| **G1** | Script | `EPxx_<Title>_Dialogue_EDITABLE.txt` | author | 0 |
| **G2** | Recording and voices | processed `vox/Lxx.wav` and voice QC table | agent QC; author spot-check | 0 |
| **G3** | Shot list | `EPxx_SHOTLIST.md` (one row per shot) | author | 0 |
| **G4** | Keyframes | one approved still per shot (Nano Banana, free) | author | 0 |
| **G5** | Animation | one Veo clip per shot (Frames mode) | agent QC, then the author in the review cut | 10 Flow per clip |
| **G6** | Lip-sync | `*_synced.mp4` per speaking shot | agent QC | ~20 OpenArt per 5 s |
| **G7** | Assembly | `build_epxx.py` with EDL, mix and subtitles | agent | 0 |
| **G8** | Review cut | `EPxx review N.mp4` and the QC sheet | author | 0 |
| **G9** | Delivery | YouTube and TikTok packages, D: copy, script file updated, git commit | agent; author approves the cut | 0 |

### G0: Prep (before writing a word)
1. Read: this protocol; `CONTINUITY_LOG.md`; plan v3 (this episode and the next); the previous episode's final as-recorded section; the character bible entries for everyone appearing; `VOICE_SPEC.md`.
2. Check the saved characters and assets in **both** Flow (the library collections, the project's Characters, and project search by name) and OpenArt (Characters & Worlds, Media).
3. Write `EPxx_PREP.md`:
   - the cast list, with a Lock Registry row and reference image names for each;
   - the locations, with references;
   - the props and who owns each;
   - wardrobe per scene;
   - the pick-up from the previous episode's hook;
   - the hook into the next episode;
   - the open questions for the author.
4. Any character or location not in the registries: flag it as **NEW, needs locking**.

### G1: Script
- Take the stake, clock, turn, cost and hook from plan v3. Write in the established file format (see the Ep 10 file): a scene list with times, every line tagged with its speaker, and a French translation table.
- **Script gate checks (each must pass):**
  1. The Thrill 9.5 rubric, scored line by line in the file.
  2. The rule book: R3, R4, R7, R10, R11, R14, R16 and R17 are the ones broken most often.
  3. For each line: who says it, and is that person on screen (R23)? Mark off-screen lines `(OS)`.
  4. Running time: about 1:50 of story, then black, the tomorrow tag and the end card, all inside 2:00.
- The author approves or rewrites, then records one file with all lines in order.

### G2: Recording and voices
1. Transcribe with `tools/subtitles/transcribe.py` and cut at the pauses into `Lxx.wav`.
2. Convert each line with the VOICE_SPEC settings for its character.
3. QC table: for each line, the median pitch and formant against the reference episode (within 2% and 5%). Redo any line that fails.
4. Write the subtitles (EN and FR) from the **recording**, not the draft.

### G3: Shot list (`EPxx_SHOTLIST.md`)
One row per shot:

| ID | Dur | Location and angle (from section 3) | On screen (with Lock IDs) | Speaker / line | Framing | Props (owner) | Light | Notes |
|---|---|---|---|---|---|---|---|---|

Rules:
- A speaking shot is a medium close-up or tighter on the speaker (R24).
- For a two-person exchange, plan the reverse angle. Off-screen lines are marked.
- Every shot is a moving 3D shot; no stills.
- Check against R4, R14 and R18 before sending.

### G4: Keyframes (free; never animate an unapproved frame)
1. Generate with **Nano Banana 2.1, Image mode, x2** (0 credits). Attach as ingredients (section 5.2):
   - the character lock images;
   - the location reference;
   - the previous approved frame of the same scene, for continuity.
2. Use the prompt template in 5.1.
3. **Frame QC (reject on any fail):**
   - each character's identity markers match the registry;
   - each prop is on the right person;
   - the uniform is correct (short sleeves, three pockets, badge upper left);
   - classmates are the right scale;
   - lamps are hurricane lanterns;
   - the layout matches the location;
   - the speaker's face is large enough to lip-sync;
   - no extra people and no stray objects.
4. Show the approved candidates to the author in one contact sheet per scene. Name the approved frames in Flow clearly (e.g. `EP11 S05 Gideon MCU`).

### G5: Animation (Veo 3.1 Lite, Frames mode, x1 = 10 credits)
1. Settings check before every submit: **Video, Frames, Veo 3.1 - Lite, x1, 16:9, "10 credits"**. If the button shows anything else (Omni, x2, 20 or 48 credits), fix it first.
2. Start frame = the approved keyframe. Prompt template in 5.1, motion section.
3. **Clip QC at 0.5 s, 2 s, 4 s, 6 s and 7.5 s:**
   - identity holds (no face swap, no hair change);
   - motion is physically believable (R17);
   - nobody turns to the camera without a reason;
   - the non-speaker's mouth stays closed;
   - no new people appear.
   - Choose the in and out points from the QC frames.
4. Download straight away (6.3) into `_epxx_tmp\3d\EPxx_3D_V_<ID>.mp4`. Never ask the author to click Save.

### G6: Lip-sync (OpenArt Kling Lipsync V1)
1. Only shots where the speaker faces the camera at a medium close-up or tighter (R24). Never a face the line doesn't belong to (R23).
2. Cut the exact video segment used in the edit, at 24 fps, plus an mp3 with the line at its edit offset (`ls_prep.py` from Ep 10). Integer `videoDuration`.
3. Upload, sign and submit as in 6.4. Cost is 20 × ceil(duration / 5).
4. QC: play the synced clip; the mouth must start and stop with the words. If it's poor, recompose the shot (tighter) rather than re-run the same input.

### G7: Assembly
- Copy `EP10_Edit/pipeline/build_ep10.py` as the template. The shot list (SH) holds: ID, source, in point, duration, lines with offsets, sound effects, options.
- Subtitles: build the SUB entries from the recording. French is burned in with `tools/subtitles/burn_french_youtube.py`.
- Music: De$ cues only (R22). Sound effects from `EPxx_Edit/sfx`.
- Edit rules R5.

### G8: Review cut
1. Make a 720p proxy `EPxx review N - YouTube.mp4`.
2. **Automated QC sheet** (contact sheet of every shot at its midpoint, plus every spoken line at its start), checked against:
   - R4, R8, R10, R12, R14, R16, R17 and R23;
   - each subtitle matches its audio;
   - no black frames or flashes.
3. Send the proxy to the author with a one-paragraph change log. Fix, then send review N+1.

### G9: Delivery (after the author approves)
1. **YouTube:**
   - the 1080p master with French burned in, plus `.en.srt` and `.fr.srt`;
   - a 1280×720 thumbnail (3D frame, white series title on top, yellow "EP xx / TITLE" below; `EP10_Edit/pipeline/art/make_art.py`);
   - `YouTube - Episode xx - upload details.txt` (title, description with chapters, tags, settings), in the style of Eps 8–10.
2. **TikTok:** follow `TIKTOK_VERTICAL_METHOD.md`.
   - Take the cut points from the edit's own EDL (`EP10_Edit/pipeline/tiktok_fullscreen/shots_from_edl.py`), not scene detection.
   - Review the plan and dialogue sheets.
   - Use a split screen when a payoff object (empty buckets, coins, bottle) is blocked.
   - Rebuild the end card for vertical.
   - Make the cover at 1080×1920 and write `TikTok - Episode xx - post details.txt`.
3. Save everything to the Final cut folders (R27) and copy it to `D:\Grand Chukuchuku\EPxx <Title>\Final`, together with the final 3D and lip-sync clips.
4. Add a **FINAL CUT, AS RECORDED** section to the top of the episode's script file: every shot, time and line, in English and French.
5. Add new locks and new rules to the registries here and to `CONTINUITY_LOG.md`.
6. Git: commit the scripts and text only; push.

---

## 5. Prompt templates

### 5.1 Keyframe and motion prompts
```
Pixar-like 3D animated feature film still, 16:9, <time of day> at <LOCATION from section 3, same as reference N>.
<SHOT SIZE> <ANGLE>. <CHARACTER A>, exactly the boy from reference <n>: <hair>, <face markers>, <wardrobe>, <prop>.
<What A is doing>. <CHARACTER B>, exactly the boy from reference <m>: <hair>, <face markers>, <wardrobe>, <prop>; <B's action>.
<Background people: same uniform/age/size>. <Light source: hurricane lantern / sun>. No other people. No text.
```
Motion (video) prompt, added for Veo:
```
Same style, same characters, same place and light as the start frame. Camera: <locked / slow push-in / pan following X>.
<Only the SPEAKER> speaks, in a Cameroonian accent: "<line>". Clear mouth movement on every word.
<Non-speaker> stays silent with lips closed. Realistic, weighty movement: <specific physics, e.g. heavy buckets held low, no swinging>.
Never: <the forbidden action, e.g. lifting coins to camera, turning toward camera>. Sound: <ambience>, no music.
```
- Name characters by **look first**, then name: "the boy with the big round curly afro and the camera (Gideon)". Veo follows looks, not names.
- Put the speaker and the line in the motion prompt even though the audio is replaced; it makes the mouth move in the right rhythm for the lip-sync.
- If audio generation fails ("Audio generation failed", refunded), remove the off-screen-speaker wording and describe the ambience only.

### 5.2 Ingredients
- Always attach: (1) each character's lock image (the turnaround or uniform PNG); (2) one approved 3D frame of that character from a past episode (for the 3D style); (3) the location reference or the scene's previous approved frame.
- Refer to them by position in the prompt ("the first reference", "the third reference") in the order you added them.
- At most 3–4 ingredients; more blurs identity.

---

## 6. Tool recipes (tested in Ep 10)

### 6.1 Flow (project `f0228615-cbd8-4825-bdf5-797f61bdc9ff`, built-in browser)
- **Click by `ref` only**, never by coordinate. A coordinate click once hit "Move to bin".
- **Settings radios:** Image / Video; in Video mode, Frames / Ingredients; the model menu; x1–x4.
- **Asset search in any picker:** focus `input[placeholder=Search]`, then `document.execCommand('insertText', false, '<name>')`.
- **When several assets share a name, the picker order can change.** Identify the right one by a brightness signature computed in the page against the downloaded file, never by position.
- **Save frame:** in a video's edit view, "Save frame" saves the current frame as an image asset, useful as the start frame for a continuation shot.

### 6.2 Getting images out of Flow
- Run a local receiver: `_ep10_tmp\recv.ps1` (HttpListener on `http://localhost:47613/up?name=X`; it stops after 20 idle minutes).
  - Start it with Desktop Commander as a long-running process, not with `Start-Process` (that one dies).
- In the page: fetch the tile `img` src → blob → POST it to the receiver. Then stage the file with `device_stage_files`.

### 6.3 Getting videos out of Flow, without Save dialogs
1. In the project grid, install hooks:
   - `window.fetch` wrapper capturing `flow-content.google/video/...` URLs;
   - `URL.createObjectURL` wrapper capturing blobs;
   - `HTMLAnchorElement.prototype.click` no-op, so no Save dialog opens.
2. For each tile: its More options → Download → **720p**. Wait for a capture.
   - A captured signed URL: download with PowerShell `Invoke-WebRequest -UseBasicParsing`.
   - A captured blob: POST it to the receiver.
3. **Do one tile at a time, and reset the captures before each.** Batching shifted the captures by one tile in Ep 10.
   - Afterwards, check the downloads by md5 and by eye: no two files may be identical.

### 6.4 OpenArt (project `4b331AaXQYkPEb59DoxV`)
1. **Sign the upload:** POST `/suite/api/upload/sign` with `{filename, size, contentType, resourceType: 'video'|'audio', businessType: 'create-video'|'create-audio', needThumbnail, projectId}`.
2. **Upload:** PUT the file to `signURL` from PowerShell with header `Origin: https://openart.ai`. Poll `/suite/api/uploaded-assets/<uploadId>/status` until `SUCCESS`.
3. **Lip-sync:** POST `/suite/api/forms/creations/kling-lipsync-v1:lipSync` with `{video: accessURL, videoDuration: int, audio: accessURL, mode: 'audio2video', audioType: 'url', projectId}`.
4. **Poll:** `/suite/api/resources?limit=10&resourceType=video&projectId=...` until `completed`. Download the `url` with PowerShell.

### 6.5 Files
- **Working folder:** `C:\Users\A2Z\OneDrive\Desktop\Grand Chuckuchuku\_epxx_tmp\` (`3d\`, `ls\`).
- **Repo:** `C:\Users\A2Z\OneDrive\Documents\NDN Analytics\Grand-Chukuchuku`.
  - It is a sparse checkout; use `git add --sparse` for paths outside the sparse set.
- **Container to PC:** `device_commit_files`.
  - Large files go by `fileUuid` after `SendUserFile`; `stagedPath` reads only up to 25 MB.

---

## 7. Error log → prevention (Episode 10)

| What went wrong | Cost | Rule now preventing it |
|---|---|---|
| Ma scolded inside, went outside to send Zino for water, came back inside; she had already sent him in Ep 9 | 2 clips, 1 review round | R3, R4; G1 check 2 |
| A lantern beside the well; Zino spilling most of the water | 1 clip | R16, R17; G4 and G5 QC |
| Zino a giant (or tiny) next to classmates; a different face in uniform | 2 clips | R8, R9; registry images as ingredients |
| Students shown in the compound in uniform | 3 clips | R14 |
| Gideon's line played over Zino's face | 1 clip + 20 OpenArt | R23; G3 "who is on screen" |
| Gideon and Zino's looks swapped (camera on the short-haired boy, afro on "Zino") | 4 clips + 60 OpenArt | R6–R8; registry; frame QC |
| Lip-sync "not on point" on wide shots with small faces | 2 lip-syncs | R24 |
| Coins flashed at the camera like a badge; buckets swinging | 2 clips | R17 |
| Cane in Ma's scene; Ma looking or sounding old | 1 clip; TTS rejected | R10, R20 |
| Asking the author to click Save on every download | author's time | R30; 6.3 |
| Flow settings left on Omni/x2 (20–48 credits) | near miss | G5 step 1 |
| Picker order changed; the wrong start frame was used once | near miss | 6.1 signature check |
| Batched downloads shifted by one tile | 1 re-download | 6.3 step 3 |
| Scene detection missed dark cuts in the TikTok reframe | 1 rerun | G9 step 2 (EDL cut list) |

---

## 8. Templates

### 8.1 `EPxx_PREP.md`
```
# EPxx <Title>: Prep sheet
Plan v3 line: <stake / clock / turn / cost / hook / loops>
Previous episode's hook (last 10 s): <...>   -> our first 15 s answer: <...>
Next episode's first 15 s need: <...>

## Cast (Lock Registry)
| Character | Look words | Wardrobe here | Prop | Voice | Reference images (Flow/repo) | NEW? |

## Locations
| Scene | Location | Inside/outside | Time/light | Reference image |

## Props and owners
## Rule-book risks for this episode (R#: why)
## Open questions for the author
```

### 8.2 Per-episode checklist (tick in the PR or commit message)
- [ ] G0 Prep sheet written; Flow and OpenArt characters checked
- [ ] G1 Script passes rubric 9.5 and the rule book; author approved
- [ ] G2 Voices within 2% / 5% of reference; subtitles from the recording
- [ ] G3 Shot list: speaker on screen for each line; MCU for lip-sync
- [ ] G4 Every keyframe passed frame QC; author saw the contact sheets
- [ ] G5 Every clip passed clip QC; settings were Veo Lite x1 (10 credits)
- [ ] G6 Lip-sync only on speakers' faces
- [ ] G7 Edit rules (aerial ≤3 s, 1 s black, tag ≤3 s, ≤2:00)
- [ ] G8 Review QC sheet clean; author approved
- [ ] G9 YouTube + TikTok + thumbnail + cover + description files; D: copy; script file updated; registries updated; git pushed

---

## 9. Changing this protocol
Only the author changes a rule. When the author gives a new standing rule, add it to section 1 with the next R number, log it in `CONTINUITY_LOG.md` with the date, and add a line to section 7 if it came from an error.
