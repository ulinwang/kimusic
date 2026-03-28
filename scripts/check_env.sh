#!/bin/bash
# Kimusic Environment Check & Setup
# Verifies and installs all dependencies for MIDI → MP3 pipeline
set -e

echo "🎵 Kimusic Environment Check"
echo "============================"

OK=0
FAIL=0

check() {
    if "$@" > /dev/null 2>&1; then
        echo "  ✅ $1"
        ((OK++))
    else
        echo "  ❌ $1 — installing..."
        return 1
    fi
}

# 1. FluidSynth
if check fluidsynth --version; then :
else
    apt-get update -qq && apt-get install -y -qq fluidsynth > /dev/null 2>&1
    check fluidsynth --version || { echo "FATAL: Cannot install fluidsynth"; exit 1; }
fi

# 2. SoundFont
SF_PATH="/usr/share/sounds/sf2/FluidR3_GM.sf2"
if [ -f "$SF_PATH" ]; then
    echo "  ✅ SoundFont: $SF_PATH"
    ((OK++))
else
    echo "  ❌ SoundFont missing — installing fluid-soundfont-gm..."
    apt-get update -qq && apt-get install -y -qq fluid-soundfont-gm > /dev/null 2>&1
    if [ -f "$SF_PATH" ]; then
        echo "  ✅ SoundFont installed"
        ((OK++))
    else
        # Try alternative paths
        for alt in /usr/share/sounds/sf2/default-GM.sf2 /usr/share/soundfonts/FluidR3_GM.sf2; do
            if [ -f "$alt" ]; then
                SF_PATH="$alt"
                echo "  ✅ SoundFont found at: $alt"
                ((OK++))
                break
            fi
        done
        if [ ! -f "$SF_PATH" ]; then
            echo "  FATAL: No GM SoundFont found"
            ((FAIL++))
        fi
    fi
fi

# 3. Python midiutil
if python3 -c "import midiutil" 2>/dev/null; then
    echo "  ✅ midiutil $(python3 -c 'import midiutil; print(midiutil.__version__)' 2>/dev/null || echo '?')"
    ((OK++))
else
    echo "  ❌ midiutil — installing..."
    pip3 install --break-system-packages midiutil > /dev/null 2>&1 || pip3 install midiutil > /dev/null 2>&1
    python3 -c "import midiutil" && echo "  ✅ midiutil installed" && ((OK++)) || { echo "FATAL: Cannot install midiutil"; ((FAIL++)); }
fi

# 4. ffmpeg
if check ffmpeg -version; then :
else
    apt-get update -qq && apt-get install -y -qq ffmpeg > /dev/null 2>&1
    check ffmpeg -version || { echo "FATAL: Cannot install ffmpeg"; ((FAIL++)); }
fi

# 5. lame (MP3 encoder, usually bundled with ffmpeg)
if check lame --version; then :
else
    apt-get update -qq && apt-get install -y -qq lame > /dev/null 2>&1
    check lame --version || echo "  ⚠️  lame not found (ffmpeg may still encode MP3 via libmp3lame)"
fi

echo ""
echo "============================"
if [ $FAIL -eq 0 ]; then
    echo "✅ All checks passed ($OK/5). Ready to compose!"
    echo "   SoundFont: $SF_PATH"
else
    echo "❌ $FAIL check(s) failed. Fix issues above before composing."
    exit 1
fi

# Export SoundFont path for downstream scripts
echo "$SF_PATH"
