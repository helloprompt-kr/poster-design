"""
Liminal Resonance — Hello Prompt Blog Poster
AI와 사람의 대화: 두 지성 사이의 보이지 않는 건축

Design philosophy expressed through:
- Dual chromatic voices (warm organic vs cold crystalline)
- Wave interference geometry from dual focal points
- Minimal typography as breath
- Scalar asymmetry between cosmic and intimate
"""

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# --- Canvas Configuration ---
WIDTH = 2400
HEIGHT = 3200
DPI = 300

# --- Color Palette ---
# Warm organic voice (human)
WARM_DEEP = (45, 20, 16)        # deep umber
WARM_AMBER = (217, 152, 78)     # amber firelight
WARM_BLUSH = (198, 112, 92)     # breath on cold glass
WARM_GLOW = (235, 195, 140)     # candlelight
WARM_PALE = (240, 220, 195)     # parchment

# Cold crystalline voice (AI)
COLD_DEEP = (12, 18, 48)        # deep indigo
COLD_INDIGO = (38, 52, 120)     # midnight blue
COLD_CYAN = (45, 180, 220)      # electric cyan
COLD_PHOSPHOR = (120, 210, 235) # phosphor glow
COLD_ICE = (200, 230, 245)      # ice breath

# Shared
BG_COLOR = (14, 14, 22)         # near-black with blue undertone
TEXT_COLOR = (210, 210, 205)     # warm off-white
MARKER_COLOR = (90, 90, 100)    # subtle notation gray
ACCENT_FINE = (160, 140, 120)   # warm fine lines

# --- Font Paths ---
FONT_DIR = Path(__file__).parent / ".gemini" / "skills" / "canvas-design" / "canvas-fonts"


def load_font(name: str, size: int) -> ImageFont.FreeTypeFont:
    path = FONT_DIR / name
    if path.exists():
        return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def draw_arc_system(draw: ImageDraw.Draw, cx: float, cy: float,
                    radii: list[float], color_func, alpha_base: int = 60,
                    arc_start: float = 0, arc_span: float = 360,
                    line_width: int = 1):
    """Draw concentric arcs radiating from a focal point."""
    for i, r in enumerate(radii):
        alpha = max(10, alpha_base - i * 3)
        color = color_func(i, alpha)
        bbox = [cx - r, cy - r, cx + r, cy + r]
        draw.arc(bbox, start=arc_start, end=arc_start + arc_span,
                 fill=color, width=line_width)


def draw_interference_field(draw: ImageDraw.Draw, img: Image.Image,
                            cx1: float, cy1: float,
                            cx2: float, cy2: float):
    """Create moiré-like interference zones between two focal points."""
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ov_draw = ImageDraw.Draw(overlay)

    for i in range(80):
        r = 120 + i * 38
        # From human focal point — warm arcs
        warm_a = max(8, 45 - i)
        ov_draw.arc([cx1 - r, cy1 - r, cx1 + r, cy1 + r],
                    start=-30 + i * 0.5, end=210 - i * 0.3,
                    fill=(*WARM_AMBER, warm_a), width=1)
        # From AI focal point — cold arcs
        cold_a = max(8, 45 - i)
        ov_draw.arc([cx2 - r, cy2 - r, cx2 + r, cy2 + r],
                    start=150 + i * 0.5, end=390 - i * 0.3,
                    fill=(*COLD_CYAN, cold_a), width=1)

    img.paste(Image.alpha_composite(
        img.convert("RGBA"), overlay).convert("RGB"), (0, 0))


def draw_radial_lines(draw: ImageDraw.Draw, cx: float, cy: float,
                      color: tuple, count: int = 60, max_len: int = 800,
                      min_len: int = 200):
    """Draw thin radial lines from a focal point."""
    random.seed(42)
    for i in range(count):
        angle = (360 / count) * i + random.uniform(-2, 2)
        rad = math.radians(angle)
        length = random.randint(min_len, max_len)
        x2 = cx + math.cos(rad) * length
        y2 = cy + math.sin(rad) * length
        alpha = random.randint(15, 40)
        draw.line([(cx, cy), (x2, y2)], fill=(*color[:3], alpha) if len(color) == 4 else color, width=1)


def draw_systematic_markers(draw: ImageDraw.Draw, font: ImageFont.FreeTypeFont):
    """Add scientific notation markers at margins — field notes from an imaginary discipline."""
    random.seed(99)
    markers = [
        # Left margin markers
        (60, 280, "λ = 0.7182"),
        (60, 520, "φ resonance"),
        (60, 1600, "Δt → ∞"),
        (60, 2400, "σ = human"),
        # Right margin markers
        (WIDTH - 220, 400, "f(x) ≈ f(y)"),
        (WIDTH - 220, 1100, "θ bridge"),
        (WIDTH - 220, 1900, "η neural"),
        (WIDTH - 220, 2550, "ψ intent"),
        # Top scattered
        (400, 100, "FIELD NOTE 001"),
        (1200, 80, "OBSERVATION"),
        (1900, 110, "SPECTRUM 7.3"),
        # Bottom scattered
        (600, HEIGHT - 120, "REF: DIALOGUE TOPOLOGY"),
        (1600, HEIGHT - 100, "LIMINAL RESONANCE — 2026"),
    ]
    for x, y, text in markers:
        draw.text((x, y), text, fill=MARKER_COLOR, font=font)


def draw_dot_field(draw: ImageDraw.Draw, region_x: tuple, region_y: tuple,
                   color: tuple, density: int = 120, max_radius: int = 3):
    """Scatter systematic dot markers within a region."""
    random.seed(77)
    for _ in range(density):
        x = random.uniform(*region_x)
        y = random.uniform(*region_y)
        r = random.uniform(0.5, max_radius)
        a = random.randint(20, 60)
        draw.ellipse([x - r, y - r, x + r, y + r],
                     fill=(*color[:3], a) if len(color) >= 3 else color)


def draw_connection_threads(draw: ImageDraw.Draw,
                            cx1: float, cy1: float,
                            cx2: float, cy2: float):
    """Draw thin threads suggesting connection between focal points."""
    random.seed(123)
    for i in range(25):
        # Curved path between focal points via Bézier-like segments
        t_start = random.uniform(0, 0.3)
        t_end = random.uniform(0.7, 1.0)
        points = []
        steps = 40
        for s in range(steps + 1):
            t = t_start + (t_end - t_start) * (s / steps)
            # Add sinusoidal offset for organic curve
            offset = math.sin(t * math.pi) * random.uniform(60, 250) * (1 if i % 2 == 0 else -1)
            x = cx1 + (cx2 - cx1) * t + offset * 0.5
            y = cy1 + (cy2 - cy1) * t + offset
            points.append((x, y))

        # Alternate warm and cold colors
        if i % 3 == 0:
            color = (*WARM_BLUSH[:3], random.randint(12, 30))
        elif i % 3 == 1:
            color = (*COLD_CYAN[:3], random.randint(12, 30))
        else:
            color = (*ACCENT_FINE[:3], random.randint(10, 25))

        for j in range(len(points) - 1):
            draw.line([points[j], points[j + 1]], fill=color, width=1)


def draw_glow_circle(img: Image.Image, cx: float, cy: float,
                     base_color: tuple, max_radius: int = 350):
    """Create a soft radial glow effect."""
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ov_draw = ImageDraw.Draw(overlay)

    for r in range(max_radius, 0, -2):
        alpha = int(35 * (1 - r / max_radius) ** 2)
        ov_draw.ellipse([cx - r, cy - r, cx + r, cy + r],
                        fill=(*base_color, alpha))

    img.paste(Image.alpha_composite(
        img.convert("RGBA"), overlay).convert("RGB"), (0, 0))


def draw_grid_lines(draw: ImageDraw.Draw):
    """Subtle reference grid — the analytical apparatus."""
    # Vertical thin lines
    for x in range(0, WIDTH, 120):
        draw.line([(x, 0), (x, HEIGHT)], fill=(30, 30, 40), width=1)
    # Horizontal thin lines
    for y in range(0, HEIGHT, 120):
        draw.line([(0, y), (WIDTH, y)], fill=(30, 30, 40), width=1)


def draw_focal_cross(draw: ImageDraw.Draw, cx: float, cy: float,
                     color: tuple, size: int = 30):
    """Small crosshair at focal point — scientific specimen marking."""
    draw.line([(cx - size, cy), (cx + size, cy)], fill=color, width=1)
    draw.line([(cx, cy - size), (cx, cy + size)], fill=color, width=1)
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], outline=color, width=1)


def create_poster():
    # Create canvas
    img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)

    # Load fonts
    font_title = load_font("Jura-Light.ttf", 120)
    font_subtitle = load_font("Jura-Medium.ttf", 48)
    font_thin = load_font("InstrumentSans-Regular.ttf", 22)
    font_marker = load_font("DMMono-Regular.ttf", 16)
    font_accent = load_font("Italiana-Regular.ttf", 72)
    font_blog = load_font("Outfit-Regular.ttf", 30)
    font_mono_small = load_font("GeistMono-Regular.ttf", 14)

    # --- Layer 1: Subtle reference grid ---
    draw_grid_lines(draw)

    # --- Focal Points ---
    # Human focal point — lower-left region
    human_cx, human_cy = 650, 2200
    # AI focal point — upper-right region
    ai_cx, ai_cy = 1750, 1000

    # --- Layer 2: Radial glow at each focal point ---
    draw_glow_circle(img, human_cx, human_cy, WARM_AMBER[:3], max_radius=500)
    draw_glow_circle(img, ai_cx, ai_cy, COLD_INDIGO[:3], max_radius=450)
    draw = ImageDraw.Draw(img)  # Recreate after composite ops

    # --- Layer 3: Wave interference field ---
    draw_interference_field(draw, img, human_cx, human_cy, ai_cx, ai_cy)
    draw = ImageDraw.Draw(img)

    # --- Layer 4: Radial lines from each focal point ---
    draw_radial_lines(draw, human_cx, human_cy,
                      WARM_GLOW, count=50, max_len=700, min_len=150)
    draw_radial_lines(draw, ai_cx, ai_cy,
                      COLD_PHOSPHOR, count=50, max_len=650, min_len=150)

    # --- Layer 5: Connection threads between focal points ---
    draw_connection_threads(draw, human_cx, human_cy, ai_cx, ai_cy)

    # --- Layer 6: Dot field / particle scatter ---
    # Warm cluster near human focal
    draw_dot_field(draw, (300, 1000), (1800, 2600), WARM_BLUSH, density=80)
    # Cold cluster near AI focal
    draw_dot_field(draw, (1400, 2100), (600, 1400), COLD_CYAN, density=80)
    # Interference zone — mixed
    draw_dot_field(draw, (800, 1600), (1200, 1800), WARM_PALE, density=40, max_radius=2)
    draw_dot_field(draw, (900, 1700), (1300, 1700), COLD_ICE, density=40, max_radius=2)

    # --- Layer 7: Concentric arcs system ---
    # Human arcs — warm, slightly irregular
    warm_radii = [r for r in range(80, 900, 45)]
    draw_arc_system(draw, human_cx, human_cy, warm_radii,
                    lambda i, a: (*WARM_AMBER, a),
                    alpha_base=40, arc_start=-60, arc_span=200, line_width=1)

    # AI arcs — cold, precise
    cold_radii = [r for r in range(80, 850, 40)]
    draw_arc_system(draw, ai_cx, ai_cy, cold_radii,
                    lambda i, a: (*COLD_CYAN, a),
                    alpha_base=40, arc_start=120, arc_span=200, line_width=1)

    # --- Layer 8: Focal crosshairs ---
    draw_focal_cross(draw, human_cx, human_cy, WARM_GLOW, size=25)
    draw_focal_cross(draw, ai_cx, ai_cy, COLD_PHOSPHOR, size=25)

    # --- Layer 9: Horizontal divider lines ---
    # Thin lines that bisect composition — creating spatial zones
    for y_pos in [260, 2950]:
        draw.line([(100, y_pos), (WIDTH - 100, y_pos)],
                  fill=MARKER_COLOR, width=1)

    # --- Layer 10: Scientific margin markers ---
    draw_systematic_markers(draw, font_marker)

    # --- Layer 11: Typography as breath ---

    # Blog title — whispered at top
    draw.text((100, 140), "HELLO PROMPT", fill=TEXT_COLOR, font=font_blog)

    # Thin separator dot
    draw.text((380, 140), "·", fill=MARKER_COLOR, font=font_blog)

    # Subtitle descriptor
    draw.text((410, 145), "dialogue topology", fill=MARKER_COLOR, font=font_thin)

    # Main title — the single anchoring phrase
    # "LIMINAL" in large, positioned to create tension
    title_y = 380
    draw.text((100, title_y), "LIMINAL", fill=(*WARM_AMBER, 200), font=font_title)

    # "RESONANCE" offset slightly — creating reading rhythm
    draw.text((100, title_y + 130), "RESONANCE", fill=(*COLD_CYAN, 180), font=font_title)

    # The conceptual anchor — a quiet question
    accent_y = 1500
    draw.text((180, accent_y), "where minds", fill=(*WARM_PALE, 100), font=font_accent)
    draw.text((180, accent_y + 80), "almost touch", fill=(*COLD_ICE, 90), font=font_accent)

    # Specimen labels at focal points
    draw.text((human_cx + 35, human_cy + 35), "HUMAN", fill=WARM_GLOW, font=font_marker)
    draw.text((human_cx + 35, human_cy + 55), "biological signal", fill=MARKER_COLOR, font=font_mono_small)

    draw.text((ai_cx + 35, ai_cy + 35), "AI", fill=COLD_PHOSPHOR, font=font_marker)
    draw.text((ai_cx + 35, ai_cy + 55), "synthetic cognition", fill=MARKER_COLOR, font=font_mono_small)

    # Bottom attribution — minimal
    bottom_y = HEIGHT - 80
    draw.text((100, bottom_y), "AI × HUMAN DIALOGUE",
              fill=(*ACCENT_FINE, 120), font=font_thin)
    draw.text((WIDTH - 300, bottom_y), "helloprompt.blog",
              fill=MARKER_COLOR, font=font_thin)

    # --- Layer 12: Fine coordinate notation scattered ---
    random.seed(55)
    for _ in range(30):
        x = random.randint(80, WIDTH - 200)
        y = random.randint(200, HEIGHT - 200)
        label = f"({x // 100:.0f}, {y // 100:.0f})"
        draw.text((x, y), label, fill=(50, 50, 60), font=font_mono_small)

    # --- Final: Save ---
    output_path = Path(__file__).parent / "hello-prompt-poster.png"
    img.save(str(output_path), "PNG", dpi=(DPI, DPI))
    print(f"✅ Poster saved: {output_path}")
    print(f"   Dimensions: {WIDTH}×{HEIGHT}px @ {DPI}dpi")

    # Also save a PDF version
    pdf_path = Path(__file__).parent / "hello-prompt-poster.pdf"
    img.save(str(pdf_path), "PDF", resolution=DPI)
    print(f"✅ PDF saved: {pdf_path}")


if __name__ == "__main__":
    create_poster()
