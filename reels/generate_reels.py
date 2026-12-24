#!/usr/bin/env python3
"""
MOBILYNK · Automated 30-Day Bilingual Reels Generator (Instagram & Facebook)
==========================================================================
Generates vertical 1080x1920 (9:16) H.264/AAC MP4 Reels with:
  - MOBILYNK dark B2B visual branding & Instagram/Facebook safe-zone layout
  - Natural neural voiceover via edge-tts (alternating US Spanish & US English)
  - Subtle royalty-free synthesized ambient music bed
  - Smooth scene transitions & step progress indicator
  - Ready-to-schedule CSV (Metricool) + Markdown copy-paste guide (Meta Business Suite)

Usage:
  python3 reels/generate_reels.py --days 1-30 --start-date 2026-12-24
  python3 reels/generate_reels.py --days 1,2 --site-url https://tu-sitio.netlify.app
"""

import argparse
import asyncio
import csv
import datetime as dt
import json
import math
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import edge_tts
from PIL import Image, ImageDraw, ImageFilter, ImageFont

WIDTH = 1080
HEIGHT = 1920
FPS = 30

# Brand colors matching styles.css
BG_TOP = (11, 15, 25)         # #0B0F19
BG_BOTTOM = (15, 23, 42)      # #0F172A
CARD_BG = (19, 26, 42, 236)   # #131A2A
CARD_ALT = (23, 32, 52, 242)  # #172034
TEXT_PRIMARY = (248, 250, 252)
TEXT_SECONDARY = (180, 192, 211)
TEXT_MUTED = (130, 146, 170)
ACCENT_BLUE = (37, 99, 235)
ACCENT_BLUE_LIGHT = (96, 165, 250)
ACCENT_TMOBILE = (226, 0, 116)
ACCENT_VERIZON = (205, 4, 11)
ACCENT_WA = (37, 211, 102)
ACCENT_WA_INK = (5, 32, 16)
BORDER_SUBTLE = (255, 255, 255, 28)
BORDER_STRONG = (255, 255, 255, 48)

THEMES = {
    "blue": {
        "glow1": (37, 99, 235),
        "glow2": (226, 0, 116),
        "badge_bg": (37, 99, 235, 255),
        "badge_fg": (255, 255, 255),
        "kicker": (96, 165, 250),
    },
    "tmobile": {
        "glow1": (226, 0, 116),
        "glow2": (37, 99, 235),
        "badge_bg": (226, 0, 116, 255),
        "badge_fg": (255, 255, 255),
        "kicker": (255, 116, 188),
    },
    "verizon": {
        "glow1": (205, 4, 11),
        "glow2": (37, 99, 235),
        "badge_bg": (205, 4, 11, 255),
        "badge_fg": (255, 255, 255),
        "kicker": (248, 113, 113),
    },
    "whatsapp": {
        "glow1": (37, 211, 102),
        "glow2": (37, 99, 235),
        "badge_bg": (37, 211, 102, 255),
        "badge_fg": (5, 32, 16),
        "kicker": (74, 222, 128),
    },
}

FONT_CANDIDATES = {
    "extrabold": [
        "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf",
        "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
        "/usr/share/fonts/truetype/lato/Lato-Black.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "bold": [
        "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
        "/usr/share/fonts/truetype/lato/Lato-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "semibold": [
        "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
        "/usr/share/fonts/truetype/lato/Lato-Semibold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ],
    "medium": [
        "/usr/share/fonts/opentype/inter/Inter-Medium.otf",
        "/usr/share/fonts/truetype/lato/Lato-Medium.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
    "regular": [
        "/usr/share/fonts/opentype/inter/Inter-Regular.otf",
        "/usr/share/fonts/truetype/lato/Lato-Regular.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ],
}


def load_font(weight: str, size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES.get(weight, FONT_CANDIDATES["regular"]):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        bbox = draw.textbbox((0, 0), trial, font=font)
        if bbox[2] - bbox[0] <= max_width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_multiline(
    draw: ImageDraw.ImageDraw,
    lines: list[str],
    x: int,
    y: int,
    font: ImageFont.FreeTypeFont,
    fill: tuple,
    line_spacing: float = 1.18,
) -> int:
    ascent, descent = font.getmetrics()
    line_h = int((ascent + descent) * line_spacing)
    cur_y = y
    for line in lines:
        draw.text((x, cur_y), line, font=font, fill=fill)
        cur_y += line_h
    return cur_y


def create_background(theme_name: str, scene_idx: int) -> Image.Image:
    theme = THEMES.get(theme_name, THEMES["blue"])
    # Fast vertical gradient via 1px vertical strip resized
    strip = Image.new("RGB", (1, HEIGHT))
    for y in range(HEIGHT):
        t = y / (HEIGHT - 1)
        r = int(BG_TOP[0] + (BG_BOTTOM[0] - BG_TOP[0]) * t)
        g = int(BG_TOP[1] + (BG_BOTTOM[1] - BG_TOP[1]) * t)
        b = int(BG_TOP[2] + (BG_BOTTOM[2] - BG_TOP[2]) * t)
        strip.putpixel((0, y), (r, g, b))
    img = strip.resize((WIDTH, HEIGHT), Image.Resampling.BILINEAR).convert("RGBA")

    # Ambient glowing radial orbs that shift slightly per scene
    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    g1 = theme["glow1"]
    g2 = theme["glow2"]
    shift_x = [-70, 80, -40, 60][scene_idx % 4]
    shift_y = [0, 120, 220, 80][scene_idx % 4]

    od.ellipse((140 + shift_x - 420, 180 + shift_y - 360, 140 + shift_x + 420, 180 + shift_y + 360), fill=(*g1, 68))
    od.ellipse((940 - shift_x - 360, 1420 - shift_y - 340, 940 - shift_x + 360, 1420 - shift_y + 340), fill=(*g2, 48))
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius=150))
    img = Image.alpha_composite(img, overlay)

    # Subtle architectural grid pattern for B2B tech texture
    grid = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grid)
    step = 90
    for gx in range(0, WIDTH, step):
        gd.line([(gx, 0), (gx, HEIGHT)], fill=(255, 255, 255, 7), width=1)
    for gy in range(0, HEIGHT, step):
        gd.line([(0, gy), (WIDTH, gy)], fill=(255, 255, 255, 7), width=1)
    img = Image.alpha_composite(img, grid)
    return img


def draw_brand_header(img: Image.Image, lang: str) -> None:
    """Draws the MOBILYNK logo & language/B2B badge safely inside Instagram Reels top margin."""
    draw = ImageDraw.Draw(img, "RGBA")
    x0 = 76
    y0 = 232

    # MOBILYNK signal bars mark (mirrors SVG in index.html)
    draw.rounded_rectangle([x0, y0 + 22, x0 + 11, y0 + 48], radius=3, fill=ACCENT_BLUE)
    draw.rounded_rectangle([x0 + 18, y0 + 12, x0 + 29, y0 + 48], radius=3, fill=ACCENT_TMOBILE)
    draw.rounded_rectangle([x0 + 36, y0 + 0, x0 + 47, y0 + 48], radius=3, fill=TEXT_PRIMARY)
    draw.ellipse([x0 + 48, y0 + 0, x0 + 60, y0 + 12], fill=ACCENT_VERIZON)

    f_brand = load_font("extrabold", 38)
    draw.text((x0 + 76, y0 + 4), "MOBILYNK", font=f_brand, fill=TEXT_PRIMARY)

    # Right pill badge (within x <= 930 safe zone)
    badge_text = "5G B2B · ES" if lang == "es" else "5G B2B · EN"
    f_badge = load_font("bold", 24)
    tb = draw.textbbox((0, 0), badge_text, font=f_badge)
    bw = (tb[2] - tb[0]) + 36
    bx = 930 - bw
    by = y0 + 3
    draw.rounded_rectangle(
        [bx, by, bx + bw, by + 44],
        radius=22,
        fill=(24, 34, 54, 225),
        outline=(71, 92, 128, 220),
        width=2,
    )
    draw.text((bx + 18, by + 8), badge_text, font=f_badge, fill=TEXT_PRIMARY)


def draw_progress_footer(img: Image.Image, scene_idx: int, total_scenes: int, lang: str) -> None:
    """Draws carrier trust line & 4-step scene progress bar above Instagram's bottom UI overlay."""
    draw = ImageDraw.Draw(img, "RGBA")
    left = 76
    right = 930
    y_trust = 1438

    # Subtle carrier indicator bars + label
    draw.rounded_rectangle([left, y_trust + 10, left + 22, y_trust + 18], radius=4, fill=ACCENT_TMOBILE)
    draw.rounded_rectangle([left + 28, y_trust + 10, left + 50, y_trust + 18], radius=4, fill=ACCENT_VERIZON)
    f_trust = load_font("semibold", 24)
    trust_txt = (
        "Socio B2B · T-Mobile & Verizon Business"
        if lang == "es"
        else "B2B Partner · T-Mobile & Verizon Business"
    )
    draw.text((left + 66, y_trust), trust_txt, font=f_trust, fill=TEXT_SECONDARY)

    # Progress bars (y = 1492)
    y_bar = 1492
    gap = 12
    bar_w = (right - left - gap * (total_scenes - 1)) // total_scenes
    for i in range(total_scenes):
        bx = left + i * (bar_w + gap)
        color = (*ACCENT_BLUE_LIGHT, 255) if i <= scene_idx else (42, 54, 78, 220)
        draw.rounded_rectangle([bx, y_bar, bx + bar_w, y_bar + 8], radius=4, fill=color)


def draw_checkmark_circle(draw: ImageDraw.ImageDraw, cx: int, cy: int, radius: int, accent: tuple) -> None:
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=(*accent, 64), outline=(*accent, 210), width=2)
    # Crisp checkmark polygon/lines
    p1 = (cx - int(radius * 0.42), cy + int(radius * 0.04))
    p2 = (cx - int(radius * 0.10), cy + int(radius * 0.36))
    p3 = (cx + int(radius * 0.45), cy - int(radius * 0.30))
    draw.line([p1, p2, p3], fill=TEXT_PRIMARY, width=5, joint="curve")


def draw_whatsapp_glyph(draw: ImageDraw.ImageDraw, cx: int, cy: int, r: int) -> None:
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=ACCENT_WA_INK, width=5)
    # Tail
    draw.polygon(
        [(cx - r + 2, cy + r - 6), (cx - r - 5, cy + r + 5), (cx - r + 12, cy + r)],
        fill=ACCENT_WA_INK,
    )
    # Handset arc/dots
    draw.arc([cx - int(r * 0.52), cy - int(r * 0.52), cx + int(r * 0.52), cy + int(r * 0.52)], start=25, end=215, fill=ACCENT_WA_INK, width=6)


def render_scene_frame(reel: dict, scene: dict, scene_idx: int, total_scenes: int, out_path: Path) -> None:
    theme_name = reel.get("theme", "blue")
    theme = THEMES.get(theme_name, THEMES["blue"])
    lang = reel["lang"]
    img = create_background(theme_name, scene_idx)
    draw_brand_header(img, lang)
    draw_progress_footer(img, scene_idx, total_scenes, lang)

    draw = ImageDraw.Draw(img, "RGBA")
    left = 76
    max_w = 854  # keeps right margin >= 150px clear of Reels action buttons
    stype = scene["type"]

    f_kicker = load_font("bold", 28)
    f_stat = load_font("extrabold", 62)
    f_head_lg = load_font("extrabold", 74)
    f_head_md = load_font("extrabold", 60)
    f_sub = load_font("medium", 36)
    f_bullet = load_font("semibold", 35)

    # Kicker
    kicker = scene.get("kicker", "").upper()
    cur_y = 352
    draw.text((left, cur_y), kicker, font=f_kicker, fill=theme["kicker"])
    cur_y += 56

    if stype == "hook":
        # Big glowing stat pill
        stat = scene.get("stat", "")
        if stat:
            sb = draw.textbbox((0, 0), stat, font=f_stat)
            sw = (sb[2] - sb[0]) + 64
            sh = (sb[3] - sb[1]) + 44
            draw.rounded_rectangle(
                [left, cur_y, left + sw, cur_y + sh],
                radius=24,
                fill=theme["badge_bg"],
            )
            draw.text((left + 32, cur_y + 14), stat, font=f_stat, fill=theme["badge_fg"])
            cur_y += sh + 48

        # Headline
        h_lines = wrap_text(draw, scene["headline"], f_head_lg, max_w)
        cur_y = draw_multiline(draw, h_lines, left, cur_y, f_head_lg, TEXT_PRIMARY, 1.15)
        cur_y += 34

        # Accent divider bar
        draw.rounded_rectangle([left, cur_y, left + 120, cur_y + 8], radius=4, fill=theme["glow1"])
        cur_y += 38

        # Subtext
        if scene.get("subtext"):
            s_lines = wrap_text(draw, scene["subtext"], f_sub, max_w)
            draw_multiline(draw, s_lines, left, cur_y, f_sub, TEXT_SECONDARY, 1.32)

    elif stype in ("compare", "offer"):
        # Optional compact stat pill on offer scene
        stat = scene.get("stat", "")
        if stat:
            f_stat_sm = load_font("extrabold", 44)
            sb = draw.textbbox((0, 0), stat, font=f_stat_sm)
            sw = (sb[2] - sb[0]) + 48
            sh = (sb[3] - sb[1]) + 32
            draw.rounded_rectangle([left, cur_y, left + sw, cur_y + sh], radius=18, fill=theme["badge_bg"])
            draw.text((left + 24, cur_y + 10), stat, font=f_stat_sm, fill=theme["badge_fg"])
            cur_y += sh + 34

        h_lines = wrap_text(draw, scene["headline"], f_head_md, max_w)
        cur_y = draw_multiline(draw, h_lines, left, cur_y, f_head_md, TEXT_PRIMARY, 1.16)
        cur_y += 42

        # Executive glassmorphic card for bullets
        bullets = scene.get("bullets", [])
        card_pad_x = 34
        card_pad_y = 34
        inner_w = max_w - card_pad_x * 2 - 74

        wrapped_bullets = [wrap_text(draw, b, f_bullet, inner_w) for b in bullets]
        ascent, descent = f_bullet.getmetrics()
        line_h = int((ascent + descent) * 1.24)
        item_heights = [max(56, len(lines) * line_h) for lines in wrapped_bullets]
        item_gap = 30
        total_card_h = card_pad_y * 2 + sum(item_heights) + item_gap * max(0, len(bullets) - 1)

        draw.rounded_rectangle(
            [left, cur_y, left + max_w, cur_y + total_card_h],
            radius=28,
            fill=CARD_BG,
            outline=BORDER_STRONG,
            width=2,
        )
        # Top subtle accent bar on card
        draw.rounded_rectangle([left + 32, cur_y, left + max_w - 32, cur_y + 5], radius=3, fill=theme["glow1"])

        by = cur_y + card_pad_y
        for idx, (lines, ih) in enumerate(zip(wrapped_bullets, item_heights)):
            draw_checkmark_circle(draw, left + card_pad_x + 24, by + 24, 24, theme["glow1"])
            draw_multiline(draw, lines, left + card_pad_x + 70, by + 2, f_bullet, TEXT_PRIMARY, 1.24)
            by += ih + item_gap

    elif stype == "cta":
        # Big high-impact keyword card + WhatsApp CTA pill
        keyword = reel.get("keyword", "AHORRO" if lang == "es" else "SAVE")
        h_lines = wrap_text(draw, scene["headline"], f_head_lg, max_w)
        cur_y = draw_multiline(draw, h_lines, left, cur_y, f_head_lg, TEXT_PRIMARY, 1.15)
        cur_y += 46

        # Keyword callout box
        kw_label = "PALABRA CLAVE EN COMENTARIOS" if lang == "es" else "COMMENT KEYWORD FOR DM LINK"
        f_kw_lbl = load_font("bold", 24)
        f_kw = load_font("extrabold", 68)
        kw_card_h = 180
        draw.rounded_rectangle(
            [left, cur_y, left + max_w, cur_y + kw_card_h],
            radius=26,
            fill=CARD_ALT,
            outline=(*ACCENT_BLUE_LIGHT, 160),
            width=3,
        )
        draw.text((left + 36, cur_y + 28), kw_label, font=f_kw_lbl, fill=ACCENT_BLUE_LIGHT)
        draw.text((left + 36, cur_y + 72), f'"{keyword}"', font=f_kw, fill=TEXT_PRIMARY)
        cur_y += kw_card_h + 44

        # WhatsApp Green CTA Pill
        btn_text = scene.get("button", "WhatsApp")
        f_btn = load_font("extrabold", 40)
        btn_h = 108
        draw.rounded_rectangle(
            [left, cur_y, left + max_w, cur_y + btn_h],
            radius=24,
            fill=ACCENT_WA,
        )
        draw_whatsapp_glyph(draw, left + 62, cur_y + btn_h // 2, 24)
        tb = draw.textbbox((0, 0), btn_text, font=f_btn)
        th = tb[3] - tb[1]
        draw.text((left + 108, cur_y + (btn_h - th) // 2 - 4), btn_text, font=f_btn, fill=ACCENT_WA_INK)
        cur_y += btn_h + 36

        if scene.get("subtext"):
            f_note = load_font("medium", 32)
            s_lines = wrap_text(draw, scene["subtext"], f_note, max_w)
            draw_multiline(draw, s_lines, left, cur_y, f_note, TEXT_SECONDARY, 1.3)

    img.convert("RGB").save(out_path, "PNG", optimize=True)


def generate_ambient_bed(duration_sec: float, out_wav: Path, seed_offset: int = 0) -> None:
    """Synthesizes a warm, copyright-free corporate ambient music bed in pure Python."""
    sr = 44100
    n_samples = int(sr * (duration_sec + 1.0))
    # Gentle modern corporate chord progressions (Hz)
    progressions = [
        [(220.00, 261.63, 329.63, 392.00), (174.61, 220.00, 261.63, 329.63), (196.00, 246.94, 293.66, 392.00), (164.81, 196.00, 246.94, 329.63)],
        [(196.00, 246.94, 293.66, 369.99), (164.81, 196.00, 246.94, 293.66), (146.83, 185.00, 220.00, 293.66), (174.61, 220.00, 261.63, 329.63)],
    ]
    chords = progressions[seed_offset % len(progressions)]
    chord_len = 4.0  # seconds per chord
    beat_len = 0.5   # 120 BPM subtle pulse

    buf = bytearray(n_samples * 2)
    two_pi = 2.0 * math.pi
    fade_in = 0.6
    fade_out = 1.2

    for i in range(n_samples):
        t = i / sr
        chord = chords[int(t // chord_len) % len(chords)]
        chord_pos = (t % chord_len) / chord_len
        # Soft pad envelope
        pad_env = 0.72 + 0.28 * math.sin(math.pi * chord_pos)

        val = 0.0
        for f in chord:
            val += math.sin(two_pi * f * t) * 0.20
            val += math.sin(two_pi * (f * 0.5) * t) * 0.07
        val *= pad_env

        # Very gentle muted rhythmic pulse
        beat_pos = t % beat_len
        if beat_pos < 0.09:
            pulse = math.exp(-beat_pos * 38.0) * math.sin(two_pi * (72.0 - 250.0 * beat_pos) * beat_pos)
            val += pulse * 0.22

        # Overall fade in / fade out
        env = 1.0
        if t < fade_in:
            env = t / fade_in
        elif t > duration_sec - fade_out:
            env = max(0.0, (duration_sec - t) / fade_out)

        sample = max(-1.0, min(1.0, val * env * 0.30))
        struct.pack_into("<h", buf, i * 2, int(sample * 32767))

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(buf)


def get_audio_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


async def synth_voice(text: str, voice: str, out_mp3: Path, rate: str = "+6%") -> None:
    communicate = edge_tts.Communicate(text=text, voice=voice, rate=rate)
    await communicate.save(str(out_mp3))


def build_reel_video(reel: dict, out_mp4: Path, work_dir: Path) -> float:
    scenes = reel["scenes"]
    voice = reel["voice"]
    scene_pngs = []
    scene_audios = []
    scene_durs = []

    for idx, scene in enumerate(scenes):
        png_path = work_dir / f"scene_{idx}.png"
        mp3_path = work_dir / f"scene_{idx}.mp3"
        render_scene_frame(reel, scene, idx, len(scenes), png_path)
        asyncio.run(synth_voice(scene["narration"], voice, mp3_path))
        dur = get_audio_duration(mp3_path)
        # Add brief breathing room; slightly longer hold on final CTA screen
        pad = 0.95 if idx == len(scenes) - 1 else 0.45
        scene_pngs.append(png_path)
        scene_audios.append(mp3_path)
        scene_durs.append(max(2.2, dur + pad))

    # Concatenate voice tracks with matching silence padding per scene
    audio_inputs = []
    audio_filter_parts = []
    for idx, (mp3_path, target_dur) in enumerate(zip(scene_audios, scene_durs)):
        audio_inputs.extend(["-i", str(mp3_path)])
        audio_filter_parts.append(
            f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,"
            f"adelay=150|150,apad=whole_dur={target_dur:.3f}[va{idx}]"
        )

    concat_a = "".join(f"[va{i}]" for i in range(len(scenes)))
    total_dur = sum(scene_durs)
    bed_wav = work_dir / "ambient_bed.wav"
    generate_ambient_bed(total_dur, bed_wav, seed_offset=reel["day"])

    voice_idx_bed = len(scenes)
    audio_inputs.extend(["-i", str(bed_wav)])

    audio_fc = (
        ";".join(audio_filter_parts)
        + f";{concat_a}concat=n={len(scenes)}:v=0:a=1[voice]"
        + f";[{voice_idx_bed}:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.14[bed]"
        + ";[voice][bed]amix=inputs=2:duration=first:dropout_transition=1,loudnorm=I=-16:TP=-1.5:LRA=11[aout]"
    )

    mixed_audio = work_dir / "mixed_audio.m4a"
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            *audio_inputs,
            "-filter_complex",
            audio_fc,
            "-map",
            "[aout]",
            "-c:a",
            "aac",
            "-b:a",
            "160k",
            "-ar",
            "48000",
            str(mixed_audio),
        ],
        check=True,
    )

    # Build video stream with smooth crossfade transitions between scenes
    xfade_dur = 0.35
    v_inputs = []
    v_prep = []
    for idx, (png_path, dur) in enumerate(zip(scene_pngs, scene_durs)):
        # Extend intermediate scenes by xfade_dur so total timeline aligns perfectly with voiceover
        clip_dur = dur + (xfade_dur if idx < len(scenes) - 1 else 0.0)
        v_inputs.extend(["-loop", "1", "-t", f"{clip_dur:.3f}", "-i", str(png_path)])
        v_prep.append(f"[{idx}:v]fps={FPS},format=yuv420p,setsar=1[v{idx}]")

    v_chains = list(v_prep)
    prev_label = "v0"
    offset = 0.0
    transitions = ["fade", "slideleft", "smoothup"]
    for idx in range(1, len(scenes)):
        offset += scene_durs[idx - 1]
        trans = transitions[(idx - 1) % len(transitions)]
        out_label = f"xf{idx}" if idx < len(scenes) - 1 else "vout"
        v_chains.append(
            f"[{prev_label}][v{idx}]xfade=transition={trans}:duration={xfade_dur:.2f}:offset={offset:.3f}[{out_label}]"
        )
        prev_label = out_label

    video_fc = ";".join(v_chains)

    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-loglevel",
            "error",
            *v_inputs,
            "-i",
            str(mixed_audio),
            "-filter_complex",
            video_fc,
            "-map",
            f"[{prev_label}]",
            "-map",
            f"{len(scenes)}:a",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "20",
            "-pix_fmt",
            "yuv420p",
            "-c:a",
            "copy",
            "-movflags",
            "+faststart",
            "-shortest",
            str(out_mp4),
        ],
        check=True,
    )
    return total_dur


def parse_days(days_spec: str, max_day: int) -> list[int]:
    result = set()
    for part in days_spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            start_s, end_s = part.split("-", 1)
            for d in range(int(start_s), int(end_s) + 1):
                if 1 <= d <= max_day:
                    result.add(d)
        else:
            d = int(part)
            if 1 <= d <= max_day:
                result.add(d)
    return sorted(result)


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "_", text.lower()).strip("_")
    return s[:24] or "reel"


def write_calendars(
    selected: list[dict],
    filenames: dict[int, str],
    out_dir: Path,
    start_date: dt.date,
    post_time: str,
    site_url: str,
) -> None:
    csv_path = out_dir / "calendar_metricool.csv"
    md_path = out_dir / "captions_meta_business_suite.md"

    with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(
            [
                "Day",
                "Date",
                "Time",
                "Language",
                "Video File",
                "DM Keyword",
                "Instagram",
                "Facebook",
                "Instagram Reel",
                "Facebook Reel",
                "Text",
                "Landing Link",
            ]
        )
        for idx, reel in enumerate(selected):
            post_date = start_date + dt.timedelta(days=idx)
            lang_url = (
                f"{site_url.rstrip('/')}/?lang={reel['lang']}" if site_url else ""
            )
            writer.writerow(
                [
                    reel["day"],
                    post_date.strftime("%Y-%m-%d"),
                    post_time,
                    reel["lang"].upper(),
                    filenames[reel["day"]],
                    reel["keyword"],
                    "true",
                    "true",
                    "true",
                    "true",
                    reel["caption"],
                    lang_url,
                ]
            )

    lines = [
        "# Calendario de 30 Reels · MOBILYNK (Instagram & Facebook)",
        "",
        f"- **Fecha de inicio:** {start_date.strftime('%Y-%m-%d')} ({post_time} diario)",
        f"- **Enlace recomendado en Bio / DM:** {site_url or '(agrega tu enlace .netlify.app)'}",
        "- **Tip de conversión:** Configura en ManyChat o Meta Business Suite una respuesta automática por DM para las palabras clave de cada día (`AHORRO`, `SAVE`, `COTIZAR`, `QUOTE`, `FACTURA`, `AUDIT`, etc.) enviando el enlace directo a tu página.",
        "",
        "---",
        "",
    ]
    for idx, reel in enumerate(selected):
        post_date = start_date + dt.timedelta(days=idx)
        lang_tag = "Español" if reel["lang"] == "es" else "English"
        lang_url = f"{site_url.rstrip('/')}/?lang={reel['lang']}" if site_url else "(tu enlace de Netlify)"
        lines.extend(
            [
                f"## Día {reel['day']:02d} — {post_date.strftime('%Y-%m-%d')} {post_time} ({lang_tag})",
                f"- **Archivo MP4:** `{filenames[reel['day']]}`",
                f"- **Enfoque:** {reel['niche']}",
                f"- **Palabra clave DM:** `{reel['keyword']}` → responder con `{lang_url}`",
                "",
                "**Texto para copiar y pegar (Instagram & Facebook):**",
                "```text",
                reel["caption"],
                "```",
                "",
            ]
        )

    md_path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="MOBILYNK 30-Day Bilingual Reels Generator")
    parser.add_argument("--scripts", default="reels/scripts_30days.json", help="Path to scripts JSON")
    parser.add_argument("--days", default="1-30", help="Days to generate, e.g. '1-30' or '1,2'")
    parser.add_argument("--out", default="reels/output", help="Output directory")
    parser.add_argument(
        "--start-date",
        default=(dt.date.today() + dt.timedelta(days=1)).strftime("%Y-%m-%d"),
        help="First posting date (YYYY-MM-DD)",
    )
    parser.add_argument("--time", default="11:00", help="Daily scheduled posting time (HH:MM)")
    parser.add_argument("--site-url", default="", help="Landing page URL for bio/DM calendar notes")
    parser.add_argument("--workers", type=int, default=3, help="Number of parallel Reel render workers")
    args = parser.parse_args()

    scripts_path = Path(args.scripts)
    if not scripts_path.exists():
        print(f"Error: scripts file not found: {scripts_path}", file=sys.stderr)
        sys.exit(1)

    all_reels = json.loads(scripts_path.read_text(encoding="utf-8"))
    day_list = parse_days(args.days, len(all_reels))
    selected = [r for r in all_reels if r["day"] in day_list]

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    start_date = dt.date.fromisoformat(args.start_date)

    filenames: dict[int, str] = {}
    for reel in selected:
        filenames[reel["day"]] = f"day_{reel['day']:02d}_{reel['lang']}_{slugify(reel['keyword'])}.mp4"

    def _render_one(reel: dict) -> tuple[int, str, float, float]:
        fname = filenames[reel["day"]]
        out_mp4 = out_dir / fname
        with tempfile.TemporaryDirectory(prefix="mobilynk_reel_") as tmp:
            dur = build_reel_video(reel, out_mp4, Path(tmp))
            size_mb = out_mp4.stat().st_size / (1024 * 1024)
            return reel["day"], fname, dur, size_mb

    from concurrent.futures import ThreadPoolExecutor, as_completed

    workers = max(1, min(args.workers, len(selected)))
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(_render_one, r): r for r in selected}
        for fut in as_completed(futures):
            reel = futures[fut]
            day, fname, dur, size_mb = fut.result()
            print(f"[OK] Day {day:02d} ({reel['lang'].upper()}) -> {fname} ({dur:.1f}s, {size_mb:.2f} MB)", flush=True)

    write_calendars(selected, filenames, out_dir, start_date, args.time, args.site_url)
    print(f"\nDone! Generated {len(selected)} Reels + calendars in: {out_dir}")


if __name__ == "__main__":
    main()
