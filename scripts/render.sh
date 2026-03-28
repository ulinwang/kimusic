#!/bin/bash
# Kimusic Render Script — MIDI → WAV → MP3
# Usage: render.sh <input.mid> [output.mp3] [soundfont_path]
set -e

MIDI_IN="${1:?Usage: render.sh <input.mid> [output.mp3] [soundfont_path]}"
MP3_OUT="${2:-${MIDI_IN%.mid}.mp3}"
WAV_TMP="${MP3_OUT%.mp3}.wav"

# Find SoundFont
SF="${3:-}"
if [ -z "$SF" ]; then
    for candidate in \
        /usr/share/sounds/sf2/FluidR3_GM.sf2 \
        /usr/share/sounds/sf2/FluidR3_GS.sf2 \
        /usr/share/sounds/sf2/default-GM.sf2 \
        /usr/share/soundfonts/FluidR3_GM.sf2; do
        if [ -f "$candidate" ]; then
            SF="$candidate"
            break
        fi
    done
fi

if [ -z "$SF" ] || [ ! -f "$SF" ]; then
    echo "❌ No SoundFont found. Run check_env.sh first."
    exit 1
fi

echo "🎹 Rendering: $MIDI_IN → $MP3_OUT"
echo "   SoundFont: $SF"

# Step 1: MIDI → WAV via FluidSynth
echo "   [1/2] FluidSynth → WAV..."
fluidsynth -ni "$SF" "$MIDI_IN" -F "$WAV_TMP" -r 44100

# Step 2: WAV → MP3 via ffmpeg
echo "   [2/2] ffmpeg → MP3..."
ffmpeg -y -i "$WAV_TMP" -codec:a libmp3lame -qscale:a 2 "$MP3_OUT" 2>/dev/null

# Cleanup
rm -f "$WAV_TMP"

SIZE=$(stat -f%z "$MP3_OUT" 2>/dev/null || stat -c%s "$MP3_OUT" 2>/dev/null || echo "?")
echo "✅ Done! $MP3_OUT ($SIZE bytes)"
