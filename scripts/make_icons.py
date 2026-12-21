"""Generate the small favicon set for Infra Feature Radar (Pillow)."""
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "infra_radar" / "static"
BG = (24, 26, 31, 255)
PAPER = (247, 244, 236, 255)
ORANGE = (245, 158, 11, 255)
TEAL = (20, 184, 166, 255)


def draw_icon(size: int) -> Image.Image:
    scale = 4
    n = size * scale
    image = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    radius = int(n * 0.22)
    draw.rounded_rectangle((0, 0, n - 1, n - 1), radius=radius, fill=BG)
    width = max(2, int(n * 0.055))
    # A small graph: three nodes and their connecting branches.
    p1 = (int(n * 0.31), int(n * 0.34))
    p2 = (int(n * 0.69), int(n * 0.34))
    p3 = (int(n * 0.50), int(n * 0.68))
    draw.line([p1, p2], fill=PAPER, width=width)
    draw.line([p1, p3], fill=PAPER, width=width)
    draw.line([p2, p3], fill=PAPER, width=width)
    r = max(2, int(n * 0.095))
    for point, color in ((p1, ORANGE), (p2, TEAL), (p3, PAPER)):
        draw.ellipse(
            (point[0] - r, point[1] - r, point[0] + r, point[1] + r),
            fill=color,
        )
    return image.resize((size, size), Image.LANCZOS)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for size, name in (
        (16, "favicon-16x16.png"),
        (32, "favicon-32x32.png"),
        (192, "favicon-192.png"),
        (512, "favicon-512.png"),
        (180, "apple-touch-icon.png"),
    ):
        draw_icon(size).save(OUT / name)
    draw_icon(64).save(
        OUT / "favicon.ico",
        format="ICO",
        sizes=[(16, 16), (32, 32), (48, 48), (64, 64)],
    )
    (OUT / "favicon.svg").write_text(
        """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64" role="img" aria-label="Infra Feature Radar">
  <rect width="64" height="64" rx="14" fill="#181a1f"/>
  <rect x="0.5" y="0.5" width="63" height="63" rx="13.5" fill="none" stroke="#ffffff" stroke-opacity=".10"/>
  <g fill="none" stroke="#f7f4ec" stroke-width="3.2" stroke-linecap="round">
    <path d="M20 22h24"/>
    <path d="M20 22l12 21"/>
    <path d="M44 22L32 43"/>
  </g>
  <circle cx="20" cy="22" r="6" fill="#f59e0b"/>
  <circle cx="44" cy="22" r="6" fill="#14b8a6"/>
  <circle cx="32" cy="43" r="6" fill="#f7f4ec"/>
</svg>
""",
        encoding="utf-8",
    )
    print("wrote", OUT)


if __name__ == "__main__":
    main()
