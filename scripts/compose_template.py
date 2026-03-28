#!/usr/bin/env python3
"""
Kimusic Compose Template
========================
Skeleton for MIDI music generation. Fill in the data sections from your blueprint.

Usage:
  1. Copy this file: cp compose_template.py compose.py
  2. Fill in: TITLE, PROGRAMS, TEMPO_MAP, OFFSETS, and section functions
  3. Run: python3 compose.py
"""

from midiutil import MIDIFile
import subprocess, os, sys

# ═══════════════════════════════════════════════════════════════════════
# CONFIGURATION — Fill from blueprint
# ═══════════════════════════════════════════════════════════════════════

TITLE = "Untitled"  # TODO: Your piece title

# Output paths
OUTPUT_DIR = "."  # TODO: Set output directory
MIDI_FILE = os.path.join(OUTPUT_DIR, "output.mid")
WAV_FILE  = os.path.join(OUTPUT_DIR, "output.wav")
MP3_FILE  = os.path.join(OUTPUT_DIR, "output.mp3")

# SoundFont path (auto-detected)
SOUNDFONT = None
for sf in [
    "/usr/share/sounds/sf2/FluidR3_GM.sf2",
    "/usr/share/sounds/sf2/default-GM.sf2",
    "/usr/share/soundfonts/FluidR3_GM.sf2",
]:
    if os.path.exists(sf):
        SOUNDFONT = sf
        break
if not SOUNDFONT:
    print("❌ No SoundFont found. Run check_env.sh first.")
    sys.exit(1)

# ── Beat Offsets ───────────────────────────────────────────────────────
# TODO: Calculate from blueprint structure table
# Example:
#   INTRO = 0     # 4 bars × 4 beats = 16 beats
#   SEC_A = 16    # 24 bars × 4 beats = 96 beats
#   SEC_B = 112   # ...
#   TOTAL = 280

# ── GM Instruments ─────────────────────────────────────────────────────
# TODO: Fill from blueprint instrument assignment
# Format: [program_number, ...] indexed by track number
# Example: PROGRAMS = [73, 68, 40, 41, 42, 43]  # Flute, Oboe, Violin, Viola, Cello, Bass
PROGRAMS = []
NUM_TRACKS = len(PROGRAMS)

# ── Tempo Map ──────────────────────────────────────────────────────────
# TODO: Fill from blueprint
# Format: [(beat, bpm), ...]
# Example: TEMPO_MAP = [(0, 72), (16, 108), (112, 76)]
TEMPO_MAP = []


# ═══════════════════════════════════════════════════════════════════════
# HELPER
# ═══════════════════════════════════════════════════════════════════════

def add(midi, track, notes, offset, vel):
    """Add notes to a track.
    
    Args:
        midi: MIDIFile instance
        track: Track number (0-indexed)
        notes: List of tuples:
            (pitch, beat, duration) — uses default vel
            (pitch, beat, duration, velocity) — overrides vel
        offset: Beat offset for this section
        vel: Default velocity (0-127)
    """
    ch = track  # channel = track (avoid channel 9 = percussion)
    for n in notes:
        p, b, d = n[0], n[1], n[2]
        v = n[3] if len(n) == 4 else vel
        midi.addNote(track, ch, p, offset + b, d, v)


# ═══════════════════════════════════════════════════════════════════════
# SECTIONS — Fill from blueprint note sequences
# ═══════════════════════════════════════════════════════════════════════

# TODO: Create one function per section. Example:
#
# def intro(m):
#     O = INTRO  # beat offset
#     add(m, 0, [  # Track 0 (e.g., Flute)
#         (72, 0, 4),    # C5, beat 0, 4 beats
#         (74, 4, 2),    # D5, beat 4, 2 beats
#         ...
#     ], O, vel=50)
#
#     add(m, 1, [  # Track 1 (e.g., Violin)
#         ...
#     ], O, vel=60)


# ═══════════════════════════════════════════════════════════════════════
# MIDI CREATION
# ═══════════════════════════════════════════════════════════════════════

def create_midi():
    midi = MIDIFile(numTracks=NUM_TRACKS, ticks_per_quarternote=480)

    # Instrument setup
    for track, program in enumerate(PROGRAMS):
        midi.addProgramChange(track, track, 0, program)

    # Tempo map
    for beat, bpm in TEMPO_MAP:
        midi.addTempo(0, beat, bpm)

    # TODO: Call your section functions
    # intro(midi)
    # section_a(midi)
    # section_b(midi)
    # coda(midi)

    # Write MIDI
    with open(MIDI_FILE, "wb") as f:
        midi.writeFile(f)
    size = os.path.getsize(MIDI_FILE)
    print(f"✅ MIDI: {MIDI_FILE} ({size:,} bytes)")
    return MIDI_FILE


# ═══════════════════════════════════════════════════════════════════════
# AUDIO RENDERING
# ═══════════════════════════════════════════════════════════════════════

def render_audio(midi_path):
    """Render MIDI → WAV → MP3 using FluidSynth and ffmpeg."""
    print("🎹 Rendering MIDI → WAV...")
    r = subprocess.run(
        ["fluidsynth", "-ni", SOUNDFONT, midi_path, "-F", WAV_FILE, "-r", "44100"],
        capture_output=True, text=True
    )
    if r.returncode != 0:
        print(f"FluidSynth error:\n{r.stderr}")
        sys.exit(1)

    print("🔊 Converting WAV → MP3...")
    r = subprocess.run(
        ["ffmpeg", "-y", "-i", WAV_FILE, "-codec:a", "libmp3lame", "-qscale:a", "2", MP3_FILE],
        capture_output=True, text=True
    )
    if r.returncode != 0:
        print(f"ffmpeg error:\n{r.stderr}")
        sys.exit(1)

    size = os.path.getsize(MP3_FILE)
    print(f"✅ MP3: {MP3_FILE} ({size:,} bytes)")

    # Clean up WAV
    os.remove(WAV_FILE)
    return MP3_FILE


# ═══════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    print(f"{'=' * 60}")
    print(f"  {TITLE}")
    print(f"  {NUM_TRACKS} tracks · Kimusic Composition")
    print(f"{'=' * 60}")
    midi_path = create_midi()
    mp3_path = render_audio(midi_path)
    print(f"\n{'=' * 60}")
    print(f"  ✅ Done! {mp3_path}")
    print(f"{'=' * 60}")
