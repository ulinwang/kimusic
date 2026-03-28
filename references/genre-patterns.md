# Genre Patterns Reference

Structural templates, harmonic idioms, and instrumentation for different music genres.
Read the section matching your chosen genre.

## Table of Contents
1. [Western Classical](#western-classical)
2. [Chinese Traditional](#chinese-traditional)
3. [Jazz](#jazz)
4. [Film Score / Cinematic](#film-score)
5. [Baroque](#baroque)
6. [Romantic](#romantic)
7. [Minimalist / Ambient](#minimalist)
8. [Hip-Hop / Rap](#hip-hop--rap)

---

## Western Classical

### Typical Structure
- **Ternary (ABA')**: 3-5 min. A=theme, B=contrast, A'=return. Most versatile.
- **Sonata-Allegro**: Exposition→Development→Recapitulation. For ambitious works.
- **Rondo (ABACA)**: Recurring theme with contrasting episodes. Lively finales.

### Harmonic Language
- Functional harmony: T-S-D-T
- Modulation to dominant (V) or relative minor (vi) for B sections
- Secondary dominants (V/V, V/vi) for color
- Perfect cadences to end sections

### Recommended Instruments (6 tracks)
Flute (73), Oboe (68), Violin (40), Viola (41), Cello (42), Contrabass (43)

### Tempo Ranges
| Character | BPM | Italian |
|-----------|-----|---------|
| Stately intro | 60-76 | Adagio / Andante |
| Moderate theme | 100-120 | Allegro moderato |
| Lyrical B section | 72-84 | Andante cantabile |
| Triumphant return | 108-132 | Allegro |
| Grand finale | 76-88 → rallentando | Maestoso |

### Melody Tips
- Open with a clear 4-bar motif (memorable "head")
- Use sequences: repeat motif up/down a step
- Contrast: stepwise A theme vs. leaping B theme
- Climax at ~75% through the piece

---

## Chinese Traditional

### Typical Structure
**散-慢-中-快-散** (Free-Slow-Moderate-Fast-Free):
```
散板 (4-5 bars, ~50 BPM) → 慢板 (16 bars, ~64 BPM) →
中板 (16 bars, ~92 BPM) → 快板 (12 bars, ~126 BPM) →
尾声 (6-8 bars, ~56→42 BPM)
```

Alternative: **ABA'** or **Theme and Variations** with pentatonic material.

### Harmonic Language
- **No Western chords** — harmony is implicit through:
  - Heterophonic texture (instruments play melody variants simultaneously)
  - Drone notes (sustained tonic or fifth)
  - Pentatonic "chord" clusters: Am(A-C-E), D(D-G-A), Em(E-G-A)
- Accompaniment: arpeggiated pentatonic patterns, waltz-style (3/4) for elegance

### Recommended Instruments (5-6 tracks)
Shakuhachi/箫 (77), Koto/古筝 (107), Violin/二胡 (40), Harp/扬琴 (46), Bass (43), Optional: Bells/编钟 (14)

### Scale Rules
**Only use**: A C D E G (in A羽调式) = MIDI {45,48,50,52,55,57,60,62,64,67,69,72,74,76,79,81,84,86,88}

Ornamental exceptions (use sparingly, max 1-2 per section):
- F (清角, MIDI 65/53/77) as passing tone between E and G
- B (变宫, MIDI 71/59/83) as passing tone between A and C

### Melody Tips
- **Arch shape**: Rise to peak then fall within each phrase
- **Stepwise**: A→C→D→E→G (not A→E→G — too jumpy)
- **Space**: Leave 1-2 beat rests between phrases (空灵)
- **Call-response**: 箫 plays 2 bars → 二胡 answers 2 bars
- **Ending**: Always resolve to the tonic (A) with a long note

### Narrative Motifs
| Theme | Musical Expression |
|-------|-------------------|
| Mountain/water | Slow arpeggios, wide intervals, pentatonic |
| Moonlight | High register, soft dynamics, sparse texture |
| Bamboo/wind | Shakuhachi solo, breathy, rubato feel |
| Battle/drama | Fast tempo, tutti, strong bass, accented beats |
| Nostalgia | 商调式 (D mode), descending phrases, mp dynamics |

---

## Jazz

### Typical Structure
- **12-bar blues**: I-I-I-I → IV-IV-I-I → V-IV-I-V (repeat with solos)
- **32-bar AABA**: 8+8+8+8, standard song form
- **Head-Solos-Head**: State theme → improvised sections → restate theme

### Harmonic Language
- **ii-V-I** is the fundamental progression: Dm7 → G7 → Cmaj7
- Extended chords: 7ths, 9ths, 13ths
- Chromatic approach notes
- Tritone substitutions (e.g., Db7 replacing G7)

### Recommended Instruments (5 tracks)
Piano (0), Acoustic Bass (32), Tenor Sax (66), Trumpet (56), Vibraphone (11) or Ride Cymbal (Ch.9)

### Swing Feel
Eighth notes are "swung" — approximate by using dotted patterns:
```python
# Straight eighths: (60, 0, 0.5), (62, 0.5, 0.5)
# Swung eighths:    (60, 0, 0.67), (62, 0.67, 0.33)
```

### Tempo Ranges
| Style | BPM |
|-------|-----|
| Ballad | 60-80 |
| Medium swing | 120-160 |
| Bebop | 200-300 |
| Bossa nova | 130-150 |

---

## Film Score

### Typical Structure
- **Theme statement** → **Development/Variation** → **Climax** → **Resolution**
- Follows a narrative arc rather than strict musical form
- Often through-composed (no exact repeats)

### Harmonic Language
- Modal mixtures (borrowing chords from parallel minor/major)
- Suspensions and pedal points for tension
- Unresolved chords for mystery
- Power chords (root + fifth) for action

### Recommended Instruments (6 tracks)
String Ensemble (48), French Horn (60), Timpani (47), Choir (52), Piano (0), Flute (73)

### Emotional Palettes
| Mood | Key/Mode | Tempo | Instruments | Dynamics |
|------|----------|-------|-------------|----------|
| Epic | D major | 80-100 | Brass + Strings + Timpani | ff |
| Mysterious | E Phrygian | 60-72 | Strings + Celesta | pp-mp |
| Romantic | Bb major | 72-88 | Strings + Piano + Flute | mp-mf |
| Tense | C minor | 100-120 | Strings tremolo + Timpani | mf → ff |
| Triumphant | C major | 108-132 | Full orchestra | ff |
| Sad | F minor | 56-72 | Solo Cello + Piano | p |

---

## Baroque

### Typical Structure
- **Binary (AB)**: Two sections, each repeated. Dance movements.
- **Ritornello**: Recurring orchestral theme with solo episodes
- **Fugue**: Subject → Answer → Counter-subject → Episodes

### Harmonic Language
- Clear functional harmony, frequent sequences
- Continuo (harpsichord + cello) provides harmonic foundation
- Circle-of-fifths progressions
- Ornaments: trills, mordents, turns

### Recommended Instruments (4-5 tracks)
Harpsichord (6), Violin (40), Cello (42), Flute (73), Optional: Oboe (68)

### Tempo: Generally steady throughout a movement
| Dance | Time Sig | BPM |
|-------|----------|-----|
| Allemande | 4/4 | 72-88 |
| Courante | 3/4 | 120-144 |
| Sarabande | 3/4 | 52-66 |
| Gigue | 6/8 | 108-138 |

---

## Romantic

### Typical Structure
- **Expanded ternary**: ABA' with extensive development
- **Free form / Rhapsody**: Follows emotional arc rather than strict form
- **Program music**: Musical storytelling (tone poems)

### Harmonic Language
- Chromatic harmony, frequent modulations
- Augmented 6th chords, Neapolitan chords
- Delayed resolutions, suspensions
- Dynamic extremes: ppp to fff

### Recommended Instruments (6 tracks)
Full orchestra: Violin (40), Cello (42), Flute (73), French Horn (60), Piano (0), Contrabass (43)

### Tempo
Very flexible — frequent tempo changes (rubato, accelerando, ritardando).
BPM range: 40-160 within a single piece.

---

## Minimalist

### Typical Structure
- **Repetition + gradual variation**: A → A' → A'' → A''' ...
- **Phase shifting**: Two instruments play same pattern but gradually drift apart
- **Additive process**: Start with 2 notes, add one each cycle

### Harmonic Language
- Limited chord palette (often 1-3 chords for entire piece)
- Modal rather than functional
- Consonant, often diatonic
- Slow harmonic rhythm

### Recommended Instruments (3-4 tracks)
Piano (0), Vibraphone (11), String Ensemble (48), Optional: Pad (89)

### Tempo
- Usually steady: 100-140 BPM
- The "movement" comes from rhythmic interplay, not tempo changes

### Pattern Example
```python
# Minimalist repeating pattern (C major, 2 bars looped)
pattern = [
    (60, 0, 0.5), (64, 0.5, 0.5), (67, 1, 0.5), (64, 1.5, 0.5),
    (60, 2, 0.5), (67, 2.5, 0.5), (72, 3, 0.5), (67, 3.5, 0.5),
]
# Repeat N times with slight variations (add/remove notes, shift octave)
```

---

## Hip-Hop / Rap

### Overview

Hip-hop beats are **rhythm-first** compositions. The groove (drums + bass) is the foundation; melody and harmony serve the groove, not the other way around. MIDI synthesis produces **instrumentals/beats only** — vocals (rap) must be recorded separately.

### Sub-Genres and BPM

| Style | BPM | Character | Key Features |
|-------|-----|-----------|-------------|
| Boom Bap | 85-95 | Gritty, classic | Punchy kick/snare, chopped samples feel |
| Lo-fi Hip Hop | 70-90 | Mellow, nostalgic | Detuned piano, vinyl crackle (simulated) |
| Trap | 130-170 (half-time feel) | Hard, modern | Rolling hi-hats, 808 sub-bass, sparse snare |
| Old School | 90-110 | Funky, bouncy | Simple patterns, funk-influenced |
| Drill | 140-150 | Dark, aggressive | Sliding 808 bass, minor keys |
| Boom Bap Jazz | 80-95 | Smooth, sophisticated | Jazz samples, walking bass |

**GM SoundFont suitability**: Boom Bap and Lo-fi work best. Trap/Drill require 808 sub-bass and rolling hi-hats that GM can only approximate.

### Typical Structure

```
Intro    (4 bars)   — Build-up, hi-hat/pad only
Verse 1  (16 bars)  — Full beat, space for rapper
Hook     (8 bars)   — Melodic, catchy, louder
Verse 2  (16 bars)  — Full beat, variation
Hook     (8 bars)   — Repeat hook
Bridge   (8 bars)   — Stripped down, breakdown
Hook     (8 bars)   — Final hook, strongest
Outro    (4 bars)   — Fade out

Total: 72 bars × 4 = 288 beats
@ 90 BPM = 192s ≈ 3:12
```

Adjust bar counts for target duration. Verses and hooks can be shortened (12+4) for tighter tracks.

### Harmonic Language

- **Simple chord loops**: 2-4 chords repeating throughout (harmonic rhythm = 1 bar per chord)
- **Minor keys dominate**: Cm, Am, Em, Gm are most common
- **Borrowed chords**: bVI and bVII from natural minor for dark feel
- **Minimal modulation**: Same loop for entire track; contrast comes from arrangement, not harmony

Common progressions (all in minor):

| Name | Progression | Vibe |
|------|-------------|------|
| Classic minor | i → bVI → bIII → bVII | Dark, moody |
| Emotional | i → iv → bVI → V | Introspective |
| Hard | i → bVI → bVII → i | Aggressive loop |
| Jazzy | i → iv → bVII → bIII | Smooth, laid-back |

Example in C minor: Cm → Ab → Eb → Bb

### Recommended Instruments (5 tracks)

| Track | GM Program | Instrument | Role |
|-------|-----------|------------|------|
| 0 | 38 (Synth Bass 1) | 808-style bass | Sub-bass, follows kick |
| 1 | 4 (Electric Piano 1) | Rhodes | Chords + melody hook |
| 2 | 89 (Pad 2 Warm) | Atmosphere pad | Background texture |
| 3 | 11 (Vibraphone) | Decorative melody | Sparse accents, bridge solo |
| 4 | Ch.9 (Drums) | Kit | Kick, Snare, Hi-Hat |

Alternatives: Piano (0) for lo-fi, Clavinet (7) for funk feel, Strings (48) for cinematic rap.

### Drum Patterns

**GM Drum Map (Channel 9):**
- Kick: 36 (Bass Drum 1)
- Snare: 38 (Acoustic Snare)
- Closed Hi-Hat: 42
- Open Hi-Hat: 46
- Crash: 49
- Ride: 51

**Pattern A — Standard Boom Bap (1 bar):**
```python
pattern_a = [
    (36, 0, 0.5),              # Kick on 1
    (36, 2.5, 0.5),            # Kick on "and" of 3
    (38, 1, 0.5),              # Snare on 2
    (38, 3, 0.5),              # Snare on 4
    *[(42, i*0.5, 0.25) for i in range(8)],  # Hi-hat eighths
]
```

**Pattern B — Syncopated Variation:**
```python
pattern_b = [
    (36, 0, 0.5),              # Kick on 1
    (36, 1.75, 0.25),          # Ghost kick
    (36, 2.5, 0.5),            # Kick on "and" of 3
    (38, 1, 0.5),              # Snare on 2
    (38, 3, 0.5),              # Snare on 4
    *[(42, i*0.5, 0.25) for i in range(7)],  # Hi-hat (7 hits)
    (46, 3.5, 0.5),            # Open hi-hat on "and" of 4
]
```

**Trap Hi-Hat Pattern (approximate):**
```python
# 32nd note rolls on hi-hat (trap signature)
trap_hh = []
for i in range(16):
    trap_hh.append((42, i*0.25, 0.125, 60 + (10 if i%4==0 else 0)))
```

Alternate patterns A/B every bar for groove variety.

### Bass Patterns

Bass in hip-hop is **rhythmic, not melodic**. It locks with the kick drum:

```python
# Boom bap bass (follows kick, root note only)
bass = [
    (root, 0, 0.75),       # With kick hit 1
    (root, 2.5, 1.0),      # With kick hit 2
]

# Variation with ghost note
bass_var = [
    (root, 0, 0.75),
    (root, 1.75, 0.25),    # Ghost (low velocity)
    (root, 2.5, 1.0),
]
```

Use the chord root as bass note. Keep it in octave 2 (MIDI 36-47) for sub-bass weight.

### Melody Tips

- **Hook melody**: Simple, 2-bar repeating riff in minor pentatonic
- **Sparse**: Leave space for vocals — melody fills gaps between vocal phrases
- **Rhodes/keys stabs**: Rhythmic chord hits (not sustained), emphasize off-beats
- **Vibraphone/bells**: High-register accents, used sparingly in hooks and bridges
- **Call-response**: Melody phrase (2 bars) → silence (2 bars, for rapper)

### Dynamics

| Section | Energy | Drums | Bass | Melody |
|---------|--------|-------|------|--------|
| Intro | Low | Hi-hat only | — | Pad fade-in |
| Verse | Medium | Full pattern | Full | Chords only |
| Hook | High | Full + crash | Full | Melody prominent |
| Bridge | Low | Stripped | Optional | Vibes solo |
| Outro | Fading | Decreasing | Fading | Pad only |

### GM SoundFont Limitations for Hip-Hop

| Desired | GM Substitute | Quality |
|---------|--------------|---------|
| 808 sub-bass | Synth Bass 1 (38) | ⚠️ Decent, lacks true sub |
| Trap hi-hat rolls | Closed Hi-Hat (42) | ⚠️ No pitch slide |
| Vinyl crackle | — | ❌ Not available |
| Vocal chops | Choir Aahs (52) | ⚠️ Very approximate |
| Scratching | — | ❌ Not available |

**Best fit**: Boom Bap and Lo-fi styles. For Trap/Drill, consider dedicated sample libraries.
