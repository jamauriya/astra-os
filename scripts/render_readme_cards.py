#!/usr/bin/env python3
import os
from pathlib import Path

STATIC = os.environ.get("STATIC") == "1"
OUT = Path(__file__).resolve().parent.parent / "cards"
OUT.mkdir(parents=True, exist_ok=True)

CLOVER_PATHS = """
  <path d="M50 47 L38 20 L50 6 L62 20 Z"/>
  <path d="M47 49 L19 42 L6 31 L14 48 L36 53 Z"/>
  <path d="M53 49 L81 42 L94 31 L86 48 L64 53 Z"/>
  <path d="M48 52 L24 68 L22 83 L39 76 L49 58 Z"/>
  <path d="M52 52 L76 68 L78 83 L61 76 L51 58 Z"/>
  <path d="M50 22 L53 47 L50 93 L47 47 Z" fill="#f7f3f0"/>
"""


def rm_css() -> str:
    if STATIC:
        return ".rise,.swing,.grow,.pop,.pulse,.nudge,.breathe{animation:none!important;opacity:1!important;transform:none!important}"
    return "@media(prefers-reduced-motion:reduce){.rise,.swing,.grow,.pop,.pulse,.nudge,.breathe{animation:none!important;opacity:1!important;transform:none!important}}"


def render_hero() -> str:
    shine = "" if STATIC else '<animateTransform attributeName="gradientTransform" type="translate" from="-1 0" to="2 0" dur="3.8s" repeatCount="indefinite"/>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="260" viewBox="0 0 840 260" role="img" aria-label="Astra OS">
  <defs>
    <radialGradient id="hg" cx="83%" cy="50%" r="46%">
      <stop offset="0%" stop-color="#e50914" stop-opacity="0.38"/>
      <stop offset="58%" stop-color="#8c050c" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#060608" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ts" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#f7f3f0"/>
      <stop offset="40%" stop-color="#f7f3f0"/>
      <stop offset="50%" stop-color="#ff2a3c"/>
      <stop offset="60%" stop-color="#f7f3f0"/>
      <stop offset="100%" stop-color="#f7f3f0"/>
      {shine}
    </linearGradient>
    <linearGradient id="cr" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ff2a3c"/>
      <stop offset="60%" stop-color="#e50914"/>
      <stop offset="100%" stop-color="#8c050c"/>
    </linearGradient>
    <style>
      .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}}
      .sans{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif}}
      .rise{{opacity:0;animation:rise .65s cubic-bezier(.22,1,.36,1) forwards}}
      .d1{{animation-delay:.08s}}.d2{{animation-delay:.20s}}.d3{{animation-delay:.34s}}
      .pulse{{animation:pulse 2s ease-in-out infinite;transform-origin:center;transform-box:fill-box}}
      .breathe{{animation:breathe 4.4s ease-in-out infinite;transform-origin:center;transform-box:fill-box}}
      @keyframes rise{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:translateY(0)}}}}
      @keyframes pulse{{0%,100%{{opacity:1;transform:scale(1)}}50%{{opacity:.4;transform:scale(1.5)}}}}
      @keyframes breathe{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.05)}}}}
      {rm_css()}
    </style>
  </defs>
  <rect width="840" height="260" rx="14" fill="#060608" stroke="#2a1c21" stroke-width="1.5"/>
  <rect width="840" height="260" rx="14" fill="url(#hg)"/>
  <line x1="0" y1="2" x2="840" y2="2" stroke="#e50914" stroke-width="3"/>
  <g transform="translate(48,54)">
    <g class="rise d1">
      <rect width="318" height="26" rx="4" fill="#180b10" stroke="#661c25" stroke-width="1"/>
      <circle class="pulse" cx="15" cy="13" r="4" fill="#e50914"/>
      <text x="28" y="17" class="mono" font-size="11" font-weight="700" fill="#ff8089" letter-spacing="1.1">ASTRA OS v0.1.34  •  DEBIAN TRIXIE  •  AMD64</text>
    </g>
    <text x="0" y="98" class="sans rise d2" font-size="60" font-weight="900" letter-spacing="2.5" fill="url(#ts)">ASTRA OS</text>
    <text x="0" y="132" class="sans rise d3" font-size="16" font-weight="500" fill="#c8bfc2">Five-Leaf Crimson Linux Desktop. Lean, glass-clean, hardware ready.</text>
    <text x="0" y="164" class="mono rise d3" font-size="12" fill="#8b7e83">astra-os.cv  ◆  info.veerr@gmail.com  ◆  GPL-3.0-or-later</text>
  </g>
  <g transform="translate(612,34) scale(1.92)" class="breathe">
    <g fill="url(#cr)" stroke="#f7f3f0" stroke-width="1.4" stroke-linejoin="round">{CLOVER_PATHS}</g>
  </g>
</svg>"""


def render_grid() -> str:
    cols, rows = 36, 7
    palette = ["#170f13", "#3a1017", "#6e131e", "#b50914", "#ff2a3c"]
    rects = []
    for c in range(cols):
        for r in range(rows):
            lvl = (c * 7 + r * 11 + (c // 3) * 5) % 10
            color = palette[0] if lvl < 3 else palette[1] if lvl < 5 else palette[2] if lvl < 7 else palette[3] if lvl < 9 else palette[4]
            x = 28 + c * 22
            y = 54 + r * 18
            delay = f"{0.02 * c + 0.015 * r:.3f}s"
            rects.append(f'<rect class="pop" x="{x}" y="{y}" width="16" height="13" rx="2.5" fill="{color}" style="animation-delay:{delay}"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="196" viewBox="0 0 840 196" role="img" aria-label="Astra OS Crimson Activity Graph">
  <defs>
    <style>
      .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}}
      .pop{{opacity:0;animation:pop .38s cubic-bezier(.22,1,.36,1) forwards;transform-origin:center;transform-box:fill-box}}
      @keyframes pop{{from{{opacity:0;transform:scale(.4)}}to{{opacity:1;transform:scale(1)}}}}
      {rm_css()}
    </style>
  </defs>
  <rect width="840" height="196" rx="14" fill="#0b080a" stroke="#2a1c21" stroke-width="1.5"/>
  <text x="28" y="34" class="mono" font-size="11.5" font-weight="700" fill="#ff8089" letter-spacing="1.5">BUILD ACTIVITY  //  FIVE-LEAF CRIMSON GRAPH</text>
  <text x="812" y="34" text-anchor="end" class="mono" font-size="11" fill="#8b7e83">51 packages  •  GPL-3.0</text>
  {''.join(rects)}
</svg>"""


def render_tile(title: str, big: str, sub: str, bg: str, border: str, accent: str, delay: str) -> str:
    shine = "" if STATIC else '<animate attributeName="x" from="-180" to="340" dur="4.2s" begin="1.1s" repeatCount="indefinite"/>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="270" height="150" viewBox="0 0 270 150" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="sw" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#fff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#fff" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#fff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="cl"><rect width="270" height="150" rx="12"/></clipPath>
    <style>
      .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}}
      .sans{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif}}
      .swing{{opacity:0;animation:swing .7s cubic-bezier(.22,1,.36,1) {delay} forwards;transform-origin:bottom center;transform-box:fill-box}}
      .nudge{{animation:nudge 2.1s ease-in-out infinite}}
      @keyframes swing{{from{{opacity:0;transform:translateY(20px) rotate(-1.8deg)}}to{{opacity:1;transform:translateY(0) rotate(0deg)}}}}
      @keyframes nudge{{0%,100%{{transform:translateX(0)}}50%{{transform:translateX(4px)}}}}
      {rm_css()}
    </style>
  </defs>
  <g class="swing" clip-path="url(#cl)">
    <rect width="270" height="150" rx="12" fill="{bg}" stroke="{border}" stroke-width="1.5"/>
    <rect x="-180" y="0" width="110" height="150" fill="url(#sw)" transform="skewX(-20)">{shine}</rect>
    <text x="22" y="34" class="mono" font-size="11" font-weight="700" fill="{accent}" letter-spacing="1.4">{title}</text>
    <text x="22" y="90" class="sans" font-size="36" font-weight="900" fill="#f7f3f0">{big}</text>
    <text x="22" y="124" class="sans" font-size="13" font-weight="500" fill="#e5dadc">{sub}</text>
    <text x="228" y="36" class="sans nudge" font-size="18" font-weight="700" fill="{accent}">→</text>
  </g>
</svg>"""


def render_bars() -> str:
    data = [
        ("RAM", 1.6, "1.6 GiB", "#e50914"),
        ("ISO", 2.6, "2.6 GB", "#ff2a3c"),
        ("ZRAM", 3.8, "3.8 GiB", "#ff5c68"),
        ("MIN RAM", 4.0, "4 GB", "#9e060e"),
        ("REC RAM", 8.0, "8 GB+", "#f7f3f0"),
    ]
    bars = []
    for i, (lbl, val, txt, col) in enumerate(data):
        h = int((val / 8.5) * 92)
        x = 64 + i * 150
        y = 148 - h
        d = f"{0.18 + i * 0.12:.2f}s"
        bars.append(f"""
        <rect class="grow" x="{x}" y="{y}" width="84" height="{h}" rx="5" fill="{col}" style="animation-delay:{d}"/>
        <text x="{x + 42}" y="{y - 8}" text-anchor="middle" class="mono rise" font-size="11.5" font-weight="700" fill="#f7f3f0" style="animation-delay:{d}">{txt}</text>
        <text x="{x + 42}" y="168" text-anchor="middle" class="mono" font-size="11" fill="#8b7e83">{lbl}</text>
        """)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="190" viewBox="0 0 840 190" role="img" aria-label="Astra OS Memory and Size Chart">
  <defs>
    <style>
      .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}}
      .grow{{transform-origin:bottom center;transform-box:fill-box;animation:grow .8s cubic-bezier(.22,1,.36,1) both}}
      .rise{{opacity:0;animation:rise .5s ease forwards}}
      @keyframes grow{{from{{transform:scaleY(0)}}to{{transform:scaleY(1)}}}}
      @keyframes rise{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:translateY(0)}}}}
      {rm_css()}
    </style>
  </defs>
  <rect width="840" height="190" rx="14" fill="#0e0b0e" stroke="#2a1c21" stroke-width="1.5"/>
  <text x="28" y="34" class="mono" font-size="11.5" font-weight="700" fill="#ff8089" letter-spacing="1.5">SYSTEM FOOTPRINT  //  ASTRA OS 0.1.34</text>
  <line x1="28" y1="148" x2="812" y2="148" stroke="#2a1c21" stroke-width="1.2"/>
  {''.join(bars)}
</svg>"""


def render_features() -> str:
    items = [
        ("PAGE I", "WindowGlass UI", "Dark obsidian &amp; crisp Win11 light glass."),
        ("PAGE II", "Dock &amp; Stipple", "1.30x hover zoom &amp; KWin bloom motion."),
        ("PAGE III", "Icon Switcher", "Fluent vs macOS Glass squircle tiles."),
        ("PAGE IV", "Astra Vault 2.0", "Carrier-bound AES-256 vault &amp; auto-lock."),
        ("PAGE V", "zram + earlyoom", "Focus Boost trims cache smoothly."),
        ("PAGE VI", "Hardware Ready", "Intel, AMD, NVIDIA open, Wi-Fi &amp; SOF."),
    ]
    cells = []
    for i, (num, title, desc) in enumerate(items):
        x = 24 + (i % 3) * 268
        y = 58 + (i // 3) * 82
        d = f"{0.10 + i * 0.08:.2f}s"
        cells.append(f"""
        <g class="rise" style="animation-delay:{d}">
          <rect x="{x}" y="{y}" width="256" height="70" rx="8" fill="#130e12" stroke="#2a1c21" stroke-width="1"/>
          <rect x="{x}" y="{y}" width="3.5" height="70" rx="2" fill="#e50914"/>
          <text x="{x+14}" y="{y+20}" class="mono" font-size="10" font-weight="700" fill="#ff8089" letter-spacing="1.2">{num}</text>
          <text x="{x+14}" y="{y+40}" class="sans" font-size="14" font-weight="700" fill="#f7f3f0">{title}</text>
          <text x="{x+14}" y="{y+57}" class="sans" font-size="11" fill="#b4a8ad">{desc}</text>
        </g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="232" viewBox="0 0 840 232" role="img" aria-label="Astra OS Core Features">
  <defs>
    <style>
      .mono{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}}
      .sans{{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif}}
      .rise{{opacity:0;animation:rise .55s cubic-bezier(.22,1,.36,1) forwards}}
      @keyframes rise{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:translateY(0)}}}}
      {rm_css()}
    </style>
  </defs>
  <rect width="840" height="232" rx="14" fill="#060608" stroke="#2a1c21" stroke-width="1.5"/>
  <text x="24" y="34" class="mono" font-size="11.5" font-weight="700" fill="#ff8089" letter-spacing="1.5">GRIMOIRE PAGES  //  CORE CAPABILITIES</text>
  <line x1="24" y1="44" x2="816" y2="44" stroke="#2a1c21" stroke-width="1"/>
  {''.join(cells)}
</svg>"""


def main() -> None:
    (OUT / "hero.svg").write_text(render_hero(), encoding="utf-8")
    (OUT / "grid.svg").write_text(render_grid(), encoding="utf-8")
    (OUT / "bars.svg").write_text(render_bars(), encoding="utf-8")
    (OUT / "tile-download.svg").write_text(render_tile("DOWNLOAD ISO", "2.6 GB", "Astra OS 0.1.34 (amd64)", "#b80710", "#ff2a3c", "#ffe4e6", "0.16s"), encoding="utf-8")
    (OUT / "tile-website.svg").write_text(render_tile("OFFICIAL SITE", "astra-os.cv", "Docs, verify &amp; release", "#130e12", "#4a252d", "#ff8089", "0.28s"), encoding="utf-8")
    (OUT / "tile-vault.svg").write_text(render_tile("ASTRA VAULT", "v2.0.0", "AES-256 carrier vault", "#1c0d12", "#6e1c26", "#ff8089", "0.40s"), encoding="utf-8")
    (OUT / "features.svg").write_text(render_features(), encoding="utf-8")
    print("REBUILT_ALL_7_CARDS_OK")


if __name__ == "__main__":
    main()
