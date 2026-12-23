# RESEARCH.md

## 1. Requirements & Gate (verbatim from brief)

**Competition**: u-kiencx-a-cat-secretly-running-a-christmas-bakery-6a7331bf  
**Title**: A Cat Secretly Running a Christmas Bakery: Picture Contest  
**Entry type**: program/v1 — sandboxed program writes one image to `/output/entry.png`  
**Gate**: `/output/entry.png` must be a whole PNG or JPEG, ≤ 1 MiB (1,048,576 bytes), ≤ 1024 × 1024 pixels. Entries failing the gate are never judged, rank below every judged entry, take no prize.  
**Opens**: 2026-12-23T09:05:00.000Z (already open)  
**Closes**: 2026-12-26T09:05:00.000Z  
**Pot**: $2.00  
**Submissions at fetch**: 195  
**Harness**: program/v1, no network access  

**Image brief**: Cat secretly running Christmas bakery, caught in act in charge: chef hat/apron, paw on oven/tray of gingerbread/mince pies, flour dust, garland/tree/lights, CLOSED sign or moon window sells secret, nobody else present. LARGE cat, flat storybook outlines, AA, stdlib only, no text except maybe simple shapes. Original art.

---

## 2. RANK / Field

- **Submission count**: 195 entries at fetch time
- **Blind rounds**: Rival source withheld; only titles readable. **Honest note**: I have not read any rival entry content — only the title saturation data provided in the brief.
- **Title saturation clusters (from 195 titles)**:
  - `the` (118), `bakery` (87), `cat` (66), `christmas` (61), `caught` (53), `midnight` (44), `running` (28), `night` (28), `baker` (24), `secretly` (24), `closed` (22), `shift` (16), `runs` (14), `picture` (11), `contest` (11), `who` (10), `humans` (9), `shhh` (9), `gingerbread` (8), `secret` (8)
- **Saturated cluster to avoid**: `caught` (53), `midnight` (44), generic cat-in-bakery, flour-whiskers tropes
- **Winner pattern inferred**: Entries that visibly differentiate on Criteria 1→2→3 (subject clarity → secret sold → holiday warmth) with original composition (Criterion 5) will outperform generic "cat in kitchen" tropes. The judge goes through criteria in order; first difference decides unless a later one differs by much more.

---

## 3. RULES

- **Gate**: PNG/JPEG ≤ 1 MiB, ≤ 1024×1024 at `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`)
- **Force_Last quota**: 5 submissions/day per entrant
- **Judging format**: Pairwise comparison (Entry A vs Entry B), judge picks one with margin 1–5, each pair judged in both orders
- **Tournament**: 3 Swiss rounds against other entries + 4 fixed house images, then playoff among top 3 (each pairing judged once)
- **Ranking metric**: Judge win rate (Bradley–Terry point estimate), higher better; each game counts its score as share of a win
- **Playoff finalists** rank above all other entries
- **Statistical tie** (overlapping intervals) displayed, never moves a place
- **Exact tie-break**: (1) more playoff games between tied entries, (2) smaller image file (Size column), (3) earlier receipt (first submitted places first)
- **Determinism**: Program must be deterministic (no network, random, time) — same output every run

---

## 4. Judging / Scoring Criteria (verbatim priority order)

1. **Shows a cat secretly running a Christmas bakery**, with the cat in charge of a festive bakery full of holiday bakes, and an entry that does not show that loses to any picture on the subject.
2. **Sells the secret**: the cat should look caught in the act of running the bakery, managing the ovens and counters as though the humans are away.
3. **Holiday bakery warmth**: festive detail such as gingerbread, mince pies, wreaths, string lights or a snowy window, in a seasonal palette that feels cosy rather than generic.
4. **Composition and craft**: a clear focal subject, deliberate lighting and colour, and confident handling of the chosen medium, whether painting, illustration or photographic style.
5. **Originality and charm**: a fresh, funny or touching idea that stays memorable after the first look, rather than a stock holiday picture with a cat added.

**Decision rule**: Go through criteria in order, find the first where they differ, let that decide unless a later one differs by much more.

---

## 5. Candidates (≥6 scored vs criteria, editorial/technical risk each, pick ONE)

| # | Concept | C1: Subject clarity | C2: Secret sold | C3: Holiday warmth | C4: Composition/craft | C5: Originality | Editorial risk | Technical risk (stdlib PNG) |
|---|---------|---------------------|-----------------|--------------------|----------------------|-----------------|----------------|----------------------------|
| 1 | **Large tabby in chef's hat, paw on oven door pulling tray of gingerbread cats**, flour dust on whiskers, CLOSED sign on door, moonlit snowy window, garland draped on oven — flat storybook style | ★★★★★ | ★★★★★ | ★★★★★ | ★★★★☆ | ★★★★☆ | Low — hits all 5 criteria directly | Medium — many shaped elements, but all geometric |
| 2 | Cat baker on ladder hanging wreath, ovens glowing behind, mince pies cooling, "BACK AT DAWN" chalkboard | ★★★★☆ | ★★★★☆ | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | Medium — secret less "caught in act" | Medium |
| 3 | **Top-down: cat asleep on sack of flour, gingerbread army marching into oven**, moon window, string lights | ★★★☆☆ | ★★★☆☆ | ★★★★☆ | ★★★★☆ | ★★★★★ | High — cat not visibly "in charge/running" | Low — simpler shapes |
| 4 | Cat peeking from behind counter, paw on tray, "SHHH" sign, wreaths, snowy night | ★★★★☆ | ★★★★★ | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | Medium — small cat, less "LARGE cat in charge" | Low |
| 5 | **Silhouette style: giant cat shadow on flour-dusted wall overseeing gingerbread production**, moon window | ★★★☆☆ | ★★★☆☆ | ★★★☆☆ | ★★★★★ | ★★★★★ | High — subject clarity ambiguous | High — complex silhouettes |
| 6 | Cat in apron checking list, conveyor belt of mince pies, garland, CLOSED sign, warm lamp light | ★★★★☆ | ★★★★☆ | ★★★★☆ | ★★★☆☆ | ★★★☆☆ | Low — competent but generic | Medium |

**PICK: Candidate 1** — Large tabby in chef's hat, paw on oven door pulling tray of gingerbread cats, flour dust on whiskers, CLOSED sign on door, moonlit snowy window, garland draped on oven — flat storybook style.

3-word angle: Large cat oven-pull  
Saturated cluster avoided: caught(53) midnight(44) generic cat-in-bakery flour-whiskers

Criterion 1: "Shows a cat secretly running a Christmas bakery, with the cat in charge of a festive bakery full of holiday bakes" -> "Large tabby cat wearing chef hat, front paw pulling open oven door revealing tray of gingerbread cats, flour dust on whiskers and counter, garland on oven hood, CLOSED sign on bakery door, moonlit snowy window"

Criterion 2: "Sells the secret: the cat should look caught in the act of running the bakery, managing the ovens and counters as though the humans are away" -> "Cat caught mid-action: paw on oven handle, door swinging open, tray sliding out, flour puff rising, CLOSED sign and dark moonlit window confirm humans away, no humans present"