# Blueprint Writing Guide

How to write a complete musical blueprint that translates directly into code.

## Table of Contents
1. [Blueprint Structure](#blueprint-structure)
2. [Note Sequence Format](#note-sequence-format)
3. [Duration Calculation](#duration-calculation)
4. [Annotated Example: Western Classical](#example-western-classical)
5. [Annotated Example: Chinese Traditional](#example-chinese-traditional)

---

## Blueprint Structure

Every blueprint MUST contain these sections in order:

### 1. Header

```markdown
# Blueprint: [Title]
- **Genre**: [Western Classical / Chinese Traditional / Jazz / Film Score / etc.]
- **Duration**: ~[N] minutes ([N] seconds)
- **Key/Mode**: [e.g., C major, A羽调式]
- **Total Beats**: [N]
```

### 2. Structure Table

| Section | Bars | Time Sig | BPM | Beats | Duration(s) | Character |
|---------|------|----------|-----|-------|-------------|-----------|
| Name    | N    | N/N      | N   | N     | ~Ns         | Adjective |

**Rules:**
- Beats = Bars × Beats_per_bar (e.g., 24 bars × 4/4 = 96 beats; 24 bars × 3/4 = 72 beats)
- Duration = Beats ÷ BPM × 60
- Sum of all durations must be within ±15s of target

### 3. Beat Offset Table

```python
SECTION_1 = 0                    # starts at beat 0
SECTION_2 = SECTION_1 + beats_1  # e.g., 0 + 16 = 16
SECTION_3 = SECTION_2 + beats_2  # e.g., 16 + 96 = 112
# ...
TOTAL = last_offset + last_beats
```

**Critical**: Every offset must be the sum of ALL previous sections' beats. Double-check the math.

### 4. Tempo Map

```python
TEMPO_MAP = [
    (0,   72),    # Section 1: Adagio
    (16,  108),   # Section 2: Allegro
    (112, 76),    # Section 3: Andante
    # ...
]
```

One entry per tempo change. Applied to track 0 via `midi.addTempo()`.

### 5. Instrument Assignment

| Track | Channel | GM Program | Instrument | Role |
|-------|---------|-----------|------------|------|
| 0     | 0       | 73        | Flute      | Lead melody in A section |
| 1     | 1       | 40        | Violin     | Counter-melody |
| ...   |         |           |            |      |

**Rule**: Channel = Track number. Never use channel 9 (percussion reserved).

### 6. Harmony Progression

Per section, list chords by bar:

```
Section A (C major):
| I  | V  | vi | IV | I  | ii | V  | I  |
| C  | G  | Am | F  | C  | Dm | G  | C  |
```

### 7. Note Sequences

**This is the bulk of the blueprint.** Every track, every section, complete data.

### 8. Velocity Map

```python
velocity_map = {
    'intro': 50,      # p
    'section_a': 80,   # mf
    'section_b': 55,   # mp
    'climax': 100,     # f
    'coda': [115, 100, 80, 65, 50, 50, 80, 120],  # per-bar
}
```

---

## Note Sequence Format

Every note is a Python tuple: `(pitch, beat, duration)`

- **pitch**: MIDI number (C4=60, see music-theory.md pitch table)
- **beat**: Position relative to section start (NOT absolute)
- **duration**: Length in beats (1 = quarter note, 0.5 = eighth, 2 = half, 4 = whole)

```python
# Example: C major ascending scale, quarter notes
melody = [
    (60, 0, 1),   # C4, beat 0, quarter note
    (62, 1, 1),   # D4, beat 1
    (64, 2, 1),   # E4, beat 2
    (65, 3, 1),   # F4, beat 3
    (67, 4, 1),   # G4, beat 4
    (69, 5, 1),   # A4, beat 5
    (71, 6, 1),   # B4, beat 6
    (72, 7, 1),   # C5, beat 7
]
```

**Optional 4th element for velocity override:**
```python
(72, 0, 4, 120)   # C5, beat 0, whole note, ff
```

### Common Rhythm Patterns

```python
# Whole note (4 beats)
(60, 0, 4)

# Half notes
(60, 0, 2), (62, 2, 2)

# Quarter notes (walking)
(60, 0, 1), (62, 1, 1), (64, 2, 1), (65, 3, 1)

# Eighth notes
(60, 0, 0.5), (62, 0.5, 0.5), (64, 1, 0.5), (65, 1.5, 0.5)

# Dotted quarter + eighth
(60, 0, 1.5), (62, 1.5, 0.5)

# Triplet feel (approximate)
(60, 0, 0.67), (62, 0.67, 0.67), (64, 1.34, 0.66)

# Waltz accompaniment (3/4 time: bass-chord-chord)
(48, 0, 1), (60, 1, 1), (60, 2, 1)  # per bar
```

### Accompaniment Patterns

**Alberti bass** (classical):
```python
# C chord: C-G-E-G per bar
(48, 0, 1), (55, 1, 1), (52, 2, 1), (55, 3, 1)
```

**Arpeggiated** (harp/guzheng):
```python
# Am: ascending then descending
(57, 0, 0.5), (60, 0.5, 0.5), (64, 1, 0.5), (69, 1.5, 0.5),
(64, 2, 0.5), (60, 2.5, 0.5), (57, 3, 1)
```

**Block chords** (brass/strings):
```python
# Play all chord tones simultaneously
(60, 0, 4), (64, 0, 4), (67, 0, 4)  # C major, whole bar
```

---

## Duration Calculation

**Formula**: `seconds = beats / BPM × 60`

**Multi-tempo calculation**:
```
Section 1: 16 beats @ 72 BPM = 16/72×60 = 13.3s
Section 2: 96 beats @ 108 BPM = 96/108×60 = 53.3s
Section 3: 72 beats @ 76 BPM = 72/76×60 = 56.8s
Total = 13.3 + 53.3 + 56.8 = 123.4s
```

**Targeting 3 minutes (180s)**: Adjust bar counts or tempos until sum ≈ 180 ± 15.

**Time signature effects on beat count:**
- 4/4 time: 1 bar = 4 beats
- 3/4 time: 1 bar = 3 beats (waltz, minuet)
- 6/8 time: 1 bar = 6 eighth-note beats (or 2 dotted-quarter beats)

---

## Example: Western Classical

Abbreviated example — a Ternary (ABA') form, C major:

```
# Blueprint: Sinfonietta in C
- Genre: Western Classical
- Duration: ~3 minutes
- Key: C major
- Total Beats: 280

| Section | Bars | Sig | BPM | Beats | Dur  | Character     |
|---------|------|-----|-----|-------|------|---------------|
| Intro   | 4    | 4/4 | 72  | 16    | 13s  | Stately       |
| A       | 24   | 4/4 | 108 | 96    | 53s  | Lively        |
| B       | 24   | 3/4 | 76  | 72    | 57s  | Lyrical       |
| A'      | 16   | 4/4 | 112 | 64    | 34s  | Triumphant    |
| Coda    | 8    | 4/4 | 80  | 32    | 24s  | Majestic      |

Offsets: INTRO=0, A=16, B=112, A'=184, CODA=248, TOTAL=280

Instruments: Flute(73), Oboe(68), Violin(40), Viola(41), Cello(42), Bass(43)

Violin A section mm.1-4:
    (72,0,1),(74,1,1),(76,2,1),(79,3,1),     # ascending motif
    (79,4,1),(77,5,1),(76,6,1),(74,7,1),     # descending response
    (72,8,2),(76,10,2),                       # half notes
    (77,12,1),(76,13,1),(74,14,1),(72,15,1), # stepwise descent
```

---

## Example: Chinese Traditional

Abbreviated example — 散-慢-中-快-散, A羽调式:

```
# Blueprint: 月下听泉 (Moonlit Spring)
- Genre: Chinese Traditional
- Mode: A羽调式 (A C D E G pentatonic)
- Duration: ~3 minutes
- Total Beats: 228

| Section | Bars | Sig | BPM | Beats | Dur  | Character     |
|---------|------|-----|-----|-------|------|---------------|
| 散板    | 5    | 4/4 | 52  | 20    | 23s  | Ethereal      |
| 慢板    | 16   | 4/4 | 64  | 64    | 60s  | Singing       |
| 中板    | 16   | 4/4 | 92  | 64    | 42s  | Flowing       |
| 快板    | 12   | 4/4 | 126 | 48    | 23s  | Intense       |
| 尾声    | 8    | 4/4 | 56  | 32    | 37s  | Fading        |

Offsets: SANBAN=0, SLOW=20, MED=84, FAST=148, CODA=196, TOTAL=228

Instruments: Shakuhachi(77), Koto(107), Violin/二胡(40), Harp/扬琴(46), Bass(43), Bells(14)

Xiao (箫) slow section mm.1-4:
    (69,0,2),(72,2,1),(74,3,1),    # A4 C5 D5 — gentle ascent
    (76,4,2),(74,6,1),(72,7,1),    # E5 D5 C5 — soft descent
    (74,8,1),(76,9,1),(79,10,2),   # D5 E5 G5 — reaching high
    (76,12,2.5),(74,14.5,1.5),     # E5 long, D5

Note: ALL pitches from {A,C,D,E,G} only — 45,48,50,52,55,57,60,62,64,67,69,72,74,76,79,81,84,86,88
```
