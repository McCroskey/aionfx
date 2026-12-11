#!/usr/bin/env python3
"""Generate an Inkscape SVG drill layout for a pedal from a layout YAML file.

Usage:
    generate_layout.py Pedals/Ceres/layout.yaml [-o OUTPUT] [--palette GPL]

The SVG uses inches as its user unit (1 user unit == 1 inch) and is written
next to the YAML file as "<pedal.name>.svg" unless -o is given.
"""

import argparse
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path

import yaml

SVG_NS = "http://www.w3.org/2000/svg"
INKSCAPE_NS = "http://www.inkscape.org/namespaces/inkscape"
SODIPODI_NS = "http://sodipodi.sourceforge.net/DTD/sodipodi-0.dtd"
OSB_NS = "http://www.openswatchbook.org/uri/2009/osb"

ET.register_namespace("", SVG_NS)
ET.register_namespace("inkscape", INKSCAPE_NS)
ET.register_namespace("sodipodi", SODIPODI_NS)
ET.register_namespace("osb", OSB_NS)

PALETTE_FILENAME = "Ref-ColorPalette-LightBurnLayerColorsInkscapeGIMP.gpl"
SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
DEFAULT_PALETTE_PATHS = [
    REPO_ROOT / "assets" / PALETTE_FILENAME,
    REPO_ROOT.parent / "assets" / PALETTE_FILENAME,
]

# Enclosure face dimensions (width, height) in inches, portrait orientation.
ENCLOSURES = {
    "125B": (2.6, 4.8),
    "1590A": (1.52, 3.65),
    "1590B": (2.38, 4.42),
    "1590BB": (3.70, 4.70),
}

# LightBurn palette entry used for each SVG layer.
LAYER_COLORS = {
    "Layout Guides": "Layer 01",
    "Drill Guides": "Layer 02",
}

STROKE_WIDTH = 0.01  # in
CROSSHAIR_LENGTH = 0.25  # in
CENTER_DOT_DIAMETER = 0.02  # in


def svg(tag):
    return f"{{{SVG_NS}}}{tag}"


def ink(attr):
    return f"{{{INKSCAPE_NS}}}{attr}"


def sodi(attr):
    return f"{{{SODIPODI_NS}}}{attr}"


def fmt(value):
    """Format a float compactly for SVG attributes."""
    return f"{value:.6f}".rstrip("0").rstrip(".") or "0"


def parse_dimension(value):
    """Parse a decimal or fractional (e.g. '9/32', '1 1/4') value into inches."""
    if isinstance(value, (int, float)):
        return float(value)
    text = str(value).strip()
    try:
        return float(sum(Fraction(part) for part in text.replace("-", " ").split()))
    except (ValueError, ZeroDivisionError) as exc:
        raise ValueError(f"Cannot parse dimension {value!r}") from exc


def load_palette(path):
    """Return an ordered dict of palette entry name -> '#rrggbb' from a GIMP .gpl file."""
    colors = {}
    lines = Path(path).read_text().splitlines()
    if not lines or lines[0].strip() != "GIMP Palette":
        raise ValueError(f"{path} is not a GIMP palette file")
    for line in lines[1:]:
        line = line.strip()
        if not line or line.startswith("#") or ":" in line.split()[0]:
            continue
        parts = line.split(None, 3)
        if len(parts) < 3:
            continue
        r, g, b = (int(p) for p in parts[:3])
        name = parts[3] if len(parts) > 3 else f"#{r:02x}{g:02x}{b:02x}"
        colors[name] = f"#{r:02x}{g:02x}{b:02x}"
    return colors


def find_palette(explicit):
    candidates = [Path(explicit)] if explicit else DEFAULT_PALETTE_PATHS
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    sys.exit("Palette file not found. Looked in:\n  " + "\n  ".join(str(c) for c in candidates))


def add_layer(parent, layer_id, label):
    return ET.SubElement(
        parent,
        svg("g"),
        {"id": layer_id, ink("groupmode"): "layer", ink("label"): label},
    )


def build_document(pedal, palette):
    enclosure = str(pedal["enclosure"])
    if enclosure not in ENCLOSURES:
        raise ValueError(f"Unknown enclosure {enclosure!r}; valid options: {', '.join(ENCLOSURES)}")
    width, height = ENCLOSURES[enclosure]
    flip_y = str(pedal.get("coordinate_style", "")).lower() == "aionfx"
    margin = parse_dimension(pedal.get("safety_margin", 0))
    cx0, cy0 = width / 2, height / 2

    def to_svg(x, y):
        """Convert center-relative layout coordinates to SVG document coordinates."""
        return cx0 + x, cy0 + (-y if flip_y else y)

    for layer, color_name in LAYER_COLORS.items():
        if color_name not in palette:
            raise ValueError(f"Palette has no entry {color_name!r} for layer {layer!r}")

    root = ET.Element(
        svg("svg"),
        {
            "width": f"{fmt(width)}in",
            "height": f"{fmt(height)}in",
            "viewBox": f"0 0 {fmt(width)} {fmt(height)}",
            "version": "1.1",
            "id": "svg1",
            sodi("docname"): f"{pedal['name']}.svg",
        },
    )
    ET.SubElement(
        root,
        sodi("namedview"),
        {
            "id": "namedview1",
            "pagecolor": "#ffffff",
            "bordercolor": "#000000",
            "borderopacity": "0.25",
            ink("document-units"): "in",
            ink("current-layer"): "layer-drill-guides",
        },
    )

    # Embed the LightBurn palette as Inkscape document swatches.
    defs = ET.SubElement(root, svg("defs"), {"id": "defs1"})
    for i, (name, hex_color) in enumerate(palette.items()):
        swatch = ET.SubElement(
            defs,
            svg("linearGradient"),
            {
                "id": f"swatch-{i:02d}",
                f"{{{OSB_NS}}}paint": "solid",
                ink("label"): name,
                ink("swatch"): "solid",
            },
        )
        ET.SubElement(swatch, svg("stop"), {"offset": "0", "style": f"stop-color:{hex_color};stop-opacity:1"})

    stroke = f"stroke-width:{fmt(STROKE_WIDTH)};stroke-linecap:butt;stroke-linejoin:miter"

    # Layout Guides: safety margin rectangle and center crosshair.
    guide_color = palette[LAYER_COLORS["Layout Guides"]]
    guides = add_layer(root, "layer-layout-guides", "Layout Guides")
    ET.SubElement(
        guides,
        svg("rect"),
        {
            "id": "safety-margin",
            ink("label"): "Safety Margin",
            "x": fmt(margin),
            "y": fmt(margin),
            "width": fmt(width - 2 * margin),
            "height": fmt(height - 2 * margin),
            "style": f"fill:none;stroke:{guide_color};{stroke};"
            f"stroke-dasharray:{fmt(STROKE_WIDTH)},{fmt(STROKE_WIDTH * 3)}",
        },
    )
    half = CROSSHAIR_LENGTH / 2
    ET.SubElement(
        guides,
        svg("path"),
        {
            "id": "center-crosshair",
            ink("label"): "Center",
            "d": f"M {fmt(cx0 - half)},{fmt(cy0)} H {fmt(cx0 + half)} "
            f"M {fmt(cx0)},{fmt(cy0 - half)} V {fmt(cy0 + half)}",
            "style": f"fill:none;stroke:{guide_color};{stroke}",
        },
    )

    # Drill Guides: one hole outline plus center dot per control.
    drill_color = palette[LAYER_COLORS["Drill Guides"]]
    drills = add_layer(root, "layer-drill-guides", "Drill Guides")
    for i, control in enumerate(pedal.get("controls") or []):
        name = control.get("name", f"Control {i + 1}")
        x, y = to_svg(parse_dimension(control.get("x", 0)), parse_dimension(control.get("y", 0)))
        diameter = parse_dimension(control["diameter"])
        group = ET.SubElement(drills, svg("g"), {"id": f"control-{i}", ink("label"): name})
        ET.SubElement(
            group,
            svg("circle"),
            {
                "id": f"control-{i}-hole",
                ink("label"): f"{name} Hole",
                "cx": fmt(x),
                "cy": fmt(y),
                "r": fmt(diameter / 2),
                "style": f"fill:none;stroke:{drill_color};{stroke}",
            },
        )
        ET.SubElement(
            group,
            svg("circle"),
            {
                "id": f"control-{i}-center",
                ink("label"): f"{name} Center",
                "cx": fmt(x),
                "cy": fmt(y),
                "r": fmt(CENTER_DOT_DIAMETER / 2),
                "style": f"fill:{drill_color};stroke:none",
            },
        )

    return ET.ElementTree(root)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("layout", type=Path, help="Path to the pedal layout YAML file")
    parser.add_argument("-o", "--output", type=Path, help="Output SVG path (default: <yaml dir>/<pedal.name>.svg)")
    parser.add_argument("--palette", help="Path to the LightBurn GIMP palette (.gpl)")
    args = parser.parse_args()

    data = yaml.safe_load(args.layout.read_text())
    pedal = (data or {}).get("pedal")
    if not pedal or "name" not in pedal or "enclosure" not in pedal:
        sys.exit(f"{args.layout}: expected a 'pedal' section with 'name' and 'enclosure'")

    palette = load_palette(find_palette(args.palette))
    try:
        tree = build_document(pedal, palette)
    except (KeyError, ValueError) as exc:
        sys.exit(f"{args.layout}: {exc}")

    output = args.output or args.layout.parent / f"{pedal['name']}.svg"
    ET.indent(tree, space="  ")
    tree.write(output, encoding="UTF-8", xml_declaration=True)
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
