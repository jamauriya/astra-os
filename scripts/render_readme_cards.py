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


def reduced_motion_css() -> str:
    if STATIC:
        return """
        .anim, .rise, .swing, .bar-grow, .dot-pulse, .arrow-nudge, .clover-pulse {
          animation: none !important;
          opacity: 1 !important;
          transform: none !important;
        }
        """
    return """
    @media (prefers-reduced-motion: reduce) {
      .anim, .rise, .swing, .bar-grow, .dot-pulse, .arrow-nudge, .clover-pulse {
        animation: none !important;
        opacity: 1 !important;
        transform: none !important;
      }
    }
    """


def render_hero() -> str:
    shine = "" if STATIC else '<animateTransform attributeName="gradientTransform" type="translate" from="-1 0" to="2 0" dur="4.2s" repeatCount="indefinite"/>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="248" viewBox="0 0 840 248" role="img" aria-label="Astra OS Five-Leaf Crimson Linux Desktop">
  <defs>
    <radialGradient id="heroGlow" cx="84%" cy="50%" r="48%">
      <stop offset="0%" stop-color="#e50914" stop-opacity="0.34"/>
      <stop offset="55%" stop-color="#9e060e" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#060608" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="titleShine" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#f7f3f0"/>
      <stop offset="42%" stop-color="#f7f3f0"/>
      <stop offset="50%" stop-color="#ff2a3c"/>
      <stop offset="58%" stop-color="#f7f3f0"/>
      <stop offset="100%" stop-color="#f7f3f0"/>
      {shine}
    </linearGradient>
    <linearGradient id="cloverRed" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ff2a3c"/>
      <stop offset="60%" stop-color="#e50914"/>
      <stop offset="100%" stop-color="#8c050c"/>
    </linearGradient>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
      .rise {{ opacity: 0; animation: rise 0.65s cubic-bezier(.22,1,.36,1) forwards; }}
      .d1 {{ animation-delay: 0.08s; }}
      .d2 {{ animation-delay: 0.18s; }}
      .d3 {{ animation-delay: 0.30s; }}
      .dot-pulse {{ animation: pulse 2.2s ease-in-out infinite; transform-origin: center; transform-box: fill-box; }}
      .clover-pulse {{ animation: breathe 4.5s ease-in-out infinite; transform-origin: center; transform-box: fill-box; }}
      @keyframes rise {{ from {{ opacity: 0; transform: translateY(14px); }} to {{ opacity: 1; transform: translateY(0); }} }}
      @keyframes pulse {{ 0%, 100% {{ opacity: 1; transform: scale(1); }} 50% {{ opacity: 0.45; transform: scale(1.45); }} }}
      @keyframes breathe {{ 0%, 100% {{ transform: scale(1); }} 50% {{ transform: scale(1.045); }} }}
      {reduced_motion_css()}
    </style>
  </defs>
  <rect width="840" height="248" rx="14" fill="#060608" stroke="#2a1c21" stroke-width="1.5"/>
  <rect width="840" height="248" rx="14" fill="url(#heroGlow)"/>
  <line x1="0" y1="2" x2="840" y2="2" stroke="#e50914" stroke-width="2.5"/>
  <g transform="translate(46, 52)">
    <g class="rise d1">
      <rect x="0" y="0" width="286" height="26" rx="4" fill="#170b0f" stroke="#5c1a22" stroke-width="1"/>
      <circle class="dot-pulse" cx="15" cy="13" r="4" fill="#e50914"/>
      <text x="28" y="17" class="mono" font-size="11" font-weight="700" fill="#ff8089" letter-spacing="1.2">DEBIAN TRIXIE  •  PLASMA 6  •  v0.1.34</text>
    </g>
    <text x="0" y="96" class="sans rise d2" font-size="56" font-weight="900" letter-spacing="2" fill="url(#titleShine)">ASTRA OS</text>
    <text x="0" y="130" class="sans rise d3" font-size="16" font-weight="500" fill="#c8bfc2">No bloat. Pure Anti-Magic speed. WindowGlass UI &amp; local AES-256 vault.</text>
    <text x="0" y="160" class="mono rise d3" font-size="12" fill="#8b7e83">astra-os.cv   ◆   info.veerr@gmail.com   ◆   GPL-3.0-or-later</text>
  </g>
  <g transform="translate(620, 32) scale(1.82)" class="clover-pulse">
    <g fill="url(#cloverRed)" stroke="#f7f3f0" stroke-width="1.4" stroke-linejoin="round">
      {CLOVER_PATHS}
    </g>
  </g>
</svg>
"""


def render_tile(title: str, big: str, sub: str, bg: str, border: str, accent: str, delay: str) -> str:
    shine = "" if STATIC else '<animate attributeName="x" from="-180" to="340" dur="4.6s" begin="1.2s" repeatCount="indefinite"/>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="270" height="148" viewBox="0 0 270 148" role="img" aria-label="{title}">
  <defs>
    <linearGradient id="sw" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="clip"><rect width="270" height="148" rx="12"/></clipPath>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
      .swing {{ opacity: 0; animation: swing 0.7s cubic-bezier(.22,1,.36,1) {delay} forwards; transform-origin: bottom center; transform-box: fill-box; }}
      .arrow-nudge {{ animation: nudge 2.2s ease-in-out infinite; }}
      @keyframes swing {{ from {{ opacity: 0; transform: translateY(18px) rotate(-1.5deg); }} to {{ opacity: 1; transform: translateY(0) rotate(0deg); }} }}
      @keyframes nudge {{ 0%, 100% {{ transform: translateX(0); }} 50% {{ transform: translateX(4px); }} }}
      {reduced_motion_css()}
    </style>
  </defs>
  <g class="swing" clip-path="url(#clip)">
    <rect width="270" height="148" rx="12" fill="{bg}" stroke="{border}" stroke-width="1.5"/>
    <rect x="-180" y="0" width="120" height="148" fill="url(#sw)" transform="skewX(-20)">{shine}</rect>
    <text x="22" y="34" class="mono" font-size="11" font-weight="700" fill="{accent}" letter-spacing="1.4">{title}</text>
    <text x="22" y="88" class="sans" font-size="36" font-weight="900" fill="#f7f3f0">{big}</text>
    <text x="22" y="122" class="sans" font-size="13" font-weight="500" fill="#e5dadc">{sub}</text>
    <text x="230" y="35" class="sans arrow-nudge" font-size="18" font-weight="700" fill="{accent}">→</text>
  </g>
</svg>
"""


def render_specs() -> str:
    bars = [
        ("IDLE RAM", "~1.6 GiB", 0.28, "#e50914", "0.2s"),
        ("ISO SIZE", "2.6 GB", 0.52, "#ff2a3c", "0.35s"),
        ("MIN DISK", "40 GB", 0.72, "#ff5c68", "0.5s"),
        ("TELEMETRY", "0%", 0.04, "#f7f3f0", "0.65s"),
    ]
    rows = []
    for idx, (label, val, frac, col, delay) in enumerate(bars):
        y = 66 + idx * 32
        w = max(8, int(frac * 510))
        rows.append(f"""
        <text x="30" y="{y + 13}" class="mono" font-size="12" font-weight="700" fill="#c8bfc2">{label}</text>
        <rect x="150" y="{y}" width="510" height="16" rx="4" fill="#181115" stroke="#2d1d23" stroke-width="1"/>
        <rect x="150" y="{y}" width="{w}" height="16" rx="4" fill="{col}" class="bar-grow" style="animation-delay:{delay}"/>
        <text x="680" y="{y + 13}" class="mono" font-size="12" font-weight="700" fill="#f7f3f0">{val}</text>
        """)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="206" viewBox="0 0 840 206" role="img" aria-label="Astra OS System Metrics">
  <defs>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      .bar-grow {{ transform-origin: left center; transform-box: fill-box; animation: grow 0.85s cubic-bezier(.22,1,.36,1) both; }}
      @keyframes grow {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
      {reduced_motion_css()}
    </style>
  </defs>
  <rect width="840" height="206" rx="14" fill="#0e0b0e" stroke="#2a1c21" stroke-width="1.5"/>
  <text x="30" y="38" class="mono" font-size="12" font-weight="700" fill="#ff8089" letter-spacing="1.6">RELEASE METRICS  //  ASTRA OS 0.1.34 (AMD64)</text>
  <line x1="30" y1="48" x2="810" y2="48" stroke="#2a1c21" stroke-width="1"/>
  {''.join(rows)}
</svg>
"""


def render_features() -> str:
    items = [
        ("PAGE I", "WindowGlass UI", "Frosted dark &amp; Win11 light glass across shell."),
        ("PAGE II", "Dock &amp; Stipple", "1.30x cosine hover &amp; KWin bloom transitions."),
        ("PAGE III", "Icon Switcher", "Live Fluent vs macOS Glass squircle tiles."),
        ("PAGE IV", "Astra Vault 2.0", "Carrier-bound AES-256 vault &amp; auto-lock."),
        ("PAGE V", "zram + earlyoom", "Focus Boost trims cache for smooth gaming."),
        ("PAGE VI", "Drivers Ready", "Intel, AMD, NVIDIA open, Wi-Fi &amp; SOF audio."),
    ]
    cells = []
    for i, (num, title, desc) in enumerate(items):
        col = i % 3
        row = i // 3
        x = 24 + col * 268
        y = 58 + row * 82
        delay = f"{0.12 + i * 0.09:.2f}s"
        cells.append(f"""
        <g class="rise" style="animation-delay:{delay}">
          <rect x="{x}" y="{y}" width="256" height="70" rx="8" fill="#130e12" stroke="#2a1c21" stroke-width="1"/>
          <rect x="{x}" y="{y}" width="3.5" height="70" rx="2" fill="#e50914"/>
          <text x="{x + 14}" y="{y + 20}" class="mono" font-size="10" font-weight="700" fill="#ff8089" letter-spacing="1.2">{num}</text>
          <text x="{x + 14}" y="{y + 40}" class="sans" font-size="14" font-weight="700" fill="#f7f3f0">{title}</text>
          <text x="{x + 14}" y="{y + 57}" class="sans" font-size="11" fill="#b4a8ad">{desc}</text>
        </g>
        """)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="840" height="232" viewBox="0 0 840 232" role="img" aria-label="Astra OS Core Features">
  <defs>
    <style>
      .mono {{ font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      .sans {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }}
      .rise {{ opacity: 0; animation: rise 0.55s cubic-bezier(.22,1,.36,1) forwards; }}
      @keyframes rise {{ from {{ opacity: 0; transform: translateY(10px); }} to {{ opacity: 1; transform: translateY(0); }} }}
      {reduced_motion_css()}
    </style>
  </defs>
  <rect width="840" height="232" rx="14" fill="#060608" stroke="#2a1c21" stroke-width="1.5"/>
  <text x="24" y="34" class="mono" font-size="12" font-weight="700" fill="#ff8089" letter-spacing="1.6">GRIMOIRE PAGES  //  CORE CAPABILITIES</text>
  <line x1="24" y1="44" x2="816" y2="44" stroke="#2a1c21" stroke-width="1"/>
  {''.join(cells)}
</svg>
"""


def main() -> None:
    (OUT / "hero.svg").write_text(render_hero(), encoding="utf-8")
    (OUT / "tile-download.svg").write_text(
        render_tile("DOWNLOAD ISO", "2.6 GB", "Astra OS 0.1.34 (amd64)", "#b80710", "#ff2a3c", "#ffe4e6", "0.18s"),
        encoding="utf-8",
    )
    (OUT / "tile-website.svg").write_text(
        render_tile("OFFICIAL SITE", "astra-os.cv", "Docs, checksums &amp; news", "#130e12", "#4a252d", "#ff8089", "0.30s"),
        encoding="utf-8",
    )
    (OUT / "tile-vault.svg").write_text(
        render_tile("ASTRA VAULT", "v2.0.0", "AES-256 carrier encryption", "#1c0d12", "#6e1c26", "#ff8089", "0.42s"),
        encoding="utf-8",
    )
    (OUT / "specs.svg").write_text(render_specs(), encoding="utf-8")
    (OUT / "features.svg").write_text(render_features(), encoding="utf-8")
    print("RENDERED_CARDS_OK:", sorted(p.name for p in OUT.glob("*.svg")))


if __name__ == "__main__":
    main()
