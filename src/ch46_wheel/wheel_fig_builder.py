from ch46_wheel.tower_fig_builder import add_footer_to_drawing, save_to_images_dir
from dataclasses import dataclass
from drawsvg import Circle, Drawing, Lines, Path, Rectangle, Text
from math import atan2, cos, hypot, radians, sin


@dataclass
class WheelShape:
    family_title: str = None
    weight: float = 1.0  # share of the circle this family takes
    fill: str = None
    # 0..1 along the land line, left to right; a list maps several land spots to this unit
    land_position: float | list[float] = None


LINK_COLORS = {"gray": "#8C8C8C", "red": "#D62728"}


@dataclass
class WheelLink:
    from_unit: WheelShape = None
    to_unit: WheelShape = None
    color: str = "gray"  # "gray" or "red"


def draw_background(d: Drawing, fill="white"):
    """Call before drawing anything else so it sits behind the figure"""
    d.append(Rectangle(0, 0, d.width, d.height, fill=fill))


def polar_point(cx: float, cy: float, radius: float, angle_deg: float):
    """angle 0 = 12 o'clock, increasing clockwise"""
    rad = radians(angle_deg)
    return cx + radius * sin(rad), cy - radius * cos(rad)


def get_wheel_angles(units: list[WheelShape], start_angle: float = 0):
    """Returns [(unit, angle0, angle1)] splitting 360 degrees by weight"""
    total_weight = sum(unit.weight for unit in units)
    angles = []
    angle0 = start_angle
    for unit in units:
        angle1 = angle0 + 360 * unit.weight / total_weight
        angles.append((unit, angle0, angle1))
        angle0 = angle1
    return angles


def draw_annular_sector(
    d: Drawing,
    cx: float,
    cy: float,
    r_inner: float,
    r_outer: float,
    angle0: float,
    angle1: float,
    family_title: str = None,
    fill="#D9F2D9",
    stroke="black",
    stroke_width=2,
    font_size=18,
):
    if angle1 - angle0 >= 359.999:
        d.append(
            Circle(cx, cy, r_outer, fill=fill, stroke=stroke, stroke_width=stroke_width)
        )
        if r_inner > 0:
            d.append(
                Circle(
                    cx,
                    cy,
                    r_inner,
                    fill="white",
                    stroke=stroke,
                    stroke_width=stroke_width,
                )
            )
    else:
        large_arc = 1 if angle1 - angle0 > 180 else 0
        outer_start = polar_point(cx, cy, r_outer, angle0)
        outer_end = polar_point(cx, cy, r_outer, angle1)
        inner_start = polar_point(cx, cy, r_inner, angle0)
        inner_end = polar_point(cx, cy, r_inner, angle1)
        p = Path(
            fill=fill, stroke=stroke, stroke_width=stroke_width, stroke_linejoin="round"
        )
        p.M(*outer_start)
        p.A(r_outer, r_outer, 0, large_arc, 1, *outer_end)
        if r_inner > 0:
            p.L(*inner_end)
            p.A(r_inner, r_inner, 0, large_arc, 0, *inner_start)
        else:
            p.L(cx, cy)
        p.Z()
        d.append(p)

    if family_title:
        mid_angle = (angle0 + angle1) / 2
        tx, ty = polar_point(cx, cy, (r_inner + r_outer) / 2, mid_angle)
        d.append(
            Text(
                family_title,
                font_size,
                tx,
                ty,
                text_anchor="middle",
                dominant_baseline="middle",
            )
        )


def draw_wheel_ring(
    d: Drawing,
    cx: float,
    cy: float,
    r_inner: float,
    r_outer: float,
    units: list[WheelShape],
    rotation: float = 0,
    fill="#D9F2D9",
    stroke="black",
    stroke_width=2,
    font_size=18,
):
    for unit, angle0, angle1 in get_wheel_angles(units, start_angle=rotation):
        draw_annular_sector(
            d=d,
            cx=cx,
            cy=cy,
            r_inner=r_inner,
            r_outer=r_outer,
            angle0=angle0,
            angle1=angle1,
            family_title=unit.family_title,
            fill=unit.fill or fill,
            stroke=stroke,
            stroke_width=stroke_width,
            font_size=font_size,
        )


def draw_turn_arrow(
    d: Drawing,
    cx: float,
    cy: float,
    radius: float,
    angle0: float,
    angle1: float,
    stroke="black",
    stroke_width=3,
    head_size=14,
):
    """Clockwise arc from angle0 to angle1 with an arrowhead at angle1"""
    start = polar_point(cx, cy, radius, angle0)
    end = polar_point(cx, cy, radius, angle1)
    large_arc = 1 if angle1 - angle0 > 180 else 0
    d.append(
        Path(
            fill="none",
            stroke=stroke,
            stroke_width=stroke_width,
            stroke_linecap="round",
        )
        .M(*start)
        .A(radius, radius, 0, large_arc, 1, *end)
    )
    # arrowhead: tip is tangent-ahead of the arc end
    tip = polar_point(cx, cy, radius, angle1 + 4)
    back_a = polar_point(cx, cy, radius + head_size / 2, angle1 - 1)
    back_b = polar_point(cx, cy, radius - head_size / 2, angle1 - 1)
    d.append(Lines(*tip, *back_a, *back_b, close=True, fill=stroke, stroke=stroke))


def draw_side_label(
    d: Drawing,
    x: float,
    y: float,
    text: str,
    rotation: float,
    font_size=20,
):
    d.append(
        Text(
            text,
            font_size,
            x,
            y,
            text_anchor="middle",
            dominant_baseline="middle",
            transform=f"rotate({rotation} {x} {y})",
        )
    )


def draw_straight_arrow(
    d: Drawing,
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    stroke="black",
    stroke_width=3,
    head_size=16,
):
    """Line from (x0, y0) to (x1, y1) with the arrowhead tip at (x1, y1)"""
    heading = atan2(y1 - y0, x1 - x0)
    base_x = x1 - head_size * cos(heading)
    base_y = y1 - head_size * sin(heading)
    half_width = head_size / 2
    left_x = base_x + half_width * sin(heading)
    left_y = base_y - half_width * cos(heading)
    right_x = base_x - half_width * sin(heading)
    right_y = base_y + half_width * cos(heading)
    d.append(
        Lines(
            x0,
            y0,
            base_x,
            base_y,
            stroke=stroke,
            stroke_width=stroke_width,
            stroke_linecap="round",
        )
    )
    d.append(
        Lines(
            x1,
            y1,
            left_x,
            left_y,
            right_x,
            right_y,
            close=True,
            fill=stroke,
            stroke=stroke,
        )
    )


def draw_land_line(
    d: Drawing,
    y: float,
    x0: float,
    x1: float,
    label: str = None,
    stroke="black",
    stroke_width=3,
    font_size=20,
):
    d.append(Lines(x0, y, x1, y, stroke=stroke, stroke_width=stroke_width))
    if label:
        d.append(
            Text(
                label,
                font_size,
                (x0 + x1) / 2,
                y + font_size + 8,
                text_anchor="middle",
                dominant_baseline="middle",
            )
        )


def get_bottom_arc_angles(angle0: float, angle1: float, attach_degrees: float = 16):
    """Returns (lo, hi): the stretch of the sector's outer arc that sits lowest.
    Centered on 180 (straight down) when the sector contains it, otherwise
    pushed against the sector corner nearest the bottom."""
    half_attach = min((angle1 - angle0) / 2, attach_degrees / 2)
    bottom_angle = None
    for turns in range(-2, 4):
        candidate = 180 + 360 * turns
        if angle0 <= candidate <= angle1:
            bottom_angle = candidate
    if bottom_angle is None:
        if abs(angle0 % 360 - 180) <= abs(angle1 % 360 - 180):
            bottom_angle = angle0
        else:
            bottom_angle = angle1
    lo = bottom_angle - half_attach
    hi = bottom_angle + half_attach
    if lo < angle0:
        hi += angle0 - lo
        lo = angle0
    if hi > angle1:
        lo -= hi - angle1
        hi = angle1
    return max(lo, angle0), hi


def draw_land_mappings(
    d: Drawing,
    cx: float,
    cy: float,
    hub_radius: float,
    ring_outer: float,
    stable_units: list[WheelShape],
    turning_units: list[WheelShape],
    turn_rotation: float,
    land_y: float,
    land_x0: float,
    land_x1: float,
    land_width: float = 0.08,
    attach_degrees: float = 16,
    fill="#E8E8E8",
    fill_opacity=0.85,
    stroke="black",
    stroke_width=2,
):
    """For each WheelShape with a land_position, draw a filled shape that starts on
    the lowest part of the unit's outer arc and lands on the land line, centered
    on land_position and land_width wide (both as fractions of the land line).
    A list of land_positions draws one shape per spot, side by side on the unit.
    Call after draw_wheel so the shapes sit on top of the sectors."""
    wheel_parts = [
        (stable_units, 0, hub_radius),
        (turning_units, turn_rotation, ring_outer),
    ]
    land_span = land_x1 - land_x0
    for units, start_angle, radius in wheel_parts:
        for unit, angle0, angle1 in get_wheel_angles(units, start_angle=start_angle):
            if unit.land_position is None:
                continue
            land_positions = unit.land_position
            if not isinstance(land_positions, list):
                land_positions = [land_positions]
            land_positions = sorted(land_positions)
            count = len(land_positions)

            # split the unit's bottom stretch into one slot per land spot,
            # slots and land spots both ordered left to right so shapes don't cross
            lo, hi = get_bottom_arc_angles(angle0, angle1, attach_degrees * count)
            step = (hi - lo) / count
            slots = [(lo + i * step, lo + (i + 1) * step) for i in range(count)]
            slots.sort(key=lambda slot: polar_point(cx, cy, radius, sum(slot) / 2)[0])

            for (slot_lo, slot_hi), land_position in zip(slots, land_positions):
                top_a = polar_point(cx, cy, radius, slot_lo)
                top_b = polar_point(cx, cy, radius, slot_hi)
                land_center = land_x0 + land_position * land_span
                land_left = land_center - land_width * land_span / 2
                land_right = land_center + land_width * land_span / 2
                if top_a[0] <= top_b[0]:
                    land_a, land_b = land_left, land_right
                else:
                    land_a, land_b = land_right, land_left
                lead_a = (land_y - top_a[1]) * 0.5
                lead_b = (land_y - top_b[1]) * 0.5
                d.append(
                    Path(
                        fill=fill,
                        fill_opacity=fill_opacity,
                        stroke=stroke,
                        stroke_width=stroke_width,
                        stroke_linejoin="round",
                    )
                    .M(*top_a)
                    .A(radius, radius, 0, 0, 1, *top_b)
                    .C(
                        top_b[0],
                        top_b[1] + lead_b,
                        land_b,
                        land_y - lead_b,
                        land_b,
                        land_y,
                    )
                    .L(land_a, land_y)
                    .C(land_a, land_y - lead_a, top_a[0], top_a[1] + lead_a, *top_a)
                    .Z()
                )


def draw_unit_links(
    d: Drawing,
    cx: float,
    cy: float,
    hub_radius: float,
    ring_outer: float,
    stable_units: list[WheelShape],
    turning_units: list[WheelShape],
    turn_rotation: float,
    links: list[WheelLink],
    inset: float = 16,
    stroke_width=3,
    dot_radius=5,
):
    """Dotted curve between two WheelShapes (hub or ring), gray or red, with a dot
    at each end. Units are matched by identity, so pass the same WheelShape objects
    that were given to draw_wheel. Call after draw_wheel."""
    anchors = {}
    wheel_parts = [
        (stable_units, 0, hub_radius),
        (turning_units, turn_rotation, ring_outer),
    ]
    for units, start_angle, radius in wheel_parts:
        for unit, angle0, angle1 in get_wheel_angles(units, start_angle=start_angle):
            anchors[id(unit)] = (
                polar_point(cx, cy, radius - inset, (angle0 + angle1) / 2),
                radius,
            )

    for link in links:
        if link.color not in LINK_COLORS:
            raise ValueError(f"link color must be one of {sorted(LINK_COLORS)}")
        if link.from_unit is link.to_unit:
            raise ValueError("a link needs two different WheelShapes")
        if id(link.from_unit) not in anchors or id(link.to_unit) not in anchors:
            raise ValueError("link units must be in stable_units or turning_units")
        color = LINK_COLORS[link.color]
        (from_x, from_y), from_radius = anchors[id(link.from_unit)]
        (to_x, to_y), to_radius = anchors[id(link.to_unit)]
        # pull the curve toward the wheel center, more the farther apart the ends are
        chord = hypot(to_x - from_x, to_y - from_y)
        pull = min(1.0, chord / (2 * max(from_radius, to_radius)))
        mid_x = (from_x + to_x) / 2
        mid_y = (from_y + to_y) / 2
        control_x = mid_x + (cx - mid_x) * pull
        control_y = mid_y + (cy - mid_y) * pull
        d.append(
            Path(
                fill="none",
                stroke=color,
                stroke_width=stroke_width,
                stroke_linecap="round",
                stroke_dasharray=f"0.1 {stroke_width * 2.5}",
            )
            .M(from_x, from_y)
            .Q(control_x, control_y, to_x, to_y)
        )
        d.append(Circle(from_x, from_y, dot_radius, fill=color))
        d.append(Circle(to_x, to_y, dot_radius, fill=color))


def draw_wheel(
    d: Drawing,
    cx: float,
    cy: float,
    hub_radius: float,
    gap: float,
    ring_width: float,
    stable_units: list[WheelShape],
    turning_units: list[WheelShape],
    turn_rotation: float = 0,
    stable_fill="#D9F2D9",
    turning_fill="#D9E6F7",
    stroke="black",
    stroke_width=2,
    font_size=18,
    arrow_degrees: float = 50,
    left_label: str = None,
    right_label: str = None,
):
    """Stable hub in the center; turning ring around it, offset by turn_rotation"""
    ring_inner = hub_radius + gap
    ring_outer = ring_inner + ring_width
    draw_wheel_ring(
        d=d,
        cx=cx,
        cy=cy,
        r_inner=0,
        r_outer=hub_radius,
        units=stable_units,
        rotation=0,
        fill=stable_fill,
        stroke=stroke,
        stroke_width=stroke_width,
        font_size=font_size,
    )
    draw_wheel_ring(
        d=d,
        cx=cx,
        cy=cy,
        r_inner=ring_inner,
        r_outer=ring_outer,
        units=turning_units,
        rotation=turn_rotation,
        fill=turning_fill,
        stroke=stroke,
        stroke_width=stroke_width,
        font_size=font_size,
    )
    draw_turn_arrow(
        d=d,
        cx=cx,
        cy=cy,
        radius=ring_outer + 22,
        angle0=-arrow_degrees / 2 + 90,
        angle1=arrow_degrees / 2 + 90,
        stroke=stroke,
    )
    draw_turn_arrow(
        d=d,
        cx=cx,
        cy=cy,
        radius=ring_outer + 22,
        angle0=-arrow_degrees / 2 + 270,
        angle1=arrow_degrees / 2 + 270,
        stroke=stroke,
    )
    label_radius = ring_outer + 50
    if left_label:
        draw_side_label(d, cx - label_radius, cy, left_label, rotation=-90)
    if right_label:
        draw_side_label(d, cx + label_radius, cy, right_label, rotation=90)


def get_wheel_fig(wheel_dict: dict) -> Drawing:
    size = wheel_dict.get("size")
    cx = cy = size / 2
    hub_radius = wheel_dict.get("hub_radius")
    gap = wheel_dict.get("gap")
    ring_width = wheel_dict.get("ring_width")
    turn_rotation = wheel_dict.get("turn_rotation")

    d = Drawing(size, size + 200)
    stable_units = []
    for stable_dict in wheel_dict.get("stable_units"):
        family_title = stable_dict.get("family_title")
        weight = stable_dict.get("weight")
        land_position = stable_dict.get("land_position")
        stable_unit = WheelShape(family_title, weight, land_position=land_position)
        stable_units.append(stable_unit)
    turning_units = []
    for turning_dict in wheel_dict.get("turning_units"):
        family_title = turning_dict.get("family_title")
        weight = turning_dict.get("weight")
        land_position = turning_dict.get("land_position")
        turning_unit = WheelShape(family_title, weight, land_position=land_position)
        turning_units.append(turning_unit)
    draw_background(d)
    draw_land_line(d, y=cy + 384 + 90, x0=40, x1=size - 40, label="land")
    draw_wheel(
        d=d,
        cx=cx,
        cy=cy,
        hub_radius=hub_radius,
        gap=gap,
        ring_width=ring_width,
        stable_units=stable_units,
        turning_units=turning_units,
        turn_rotation=turn_rotation,
        left_label="winning",
        right_label="losing",
    )
    ring_outer = hub_radius + gap + ring_width
    land_y = cy + ring_outer + 190
    land_x0 = 40
    land_x1 = size - 40
    draw_land_mappings(
        d=d,
        cx=cx,
        cy=cy,
        hub_radius=hub_radius,
        ring_outer=ring_outer,
        stable_units=stable_units,
        turning_units=turning_units,
        turn_rotation=turn_rotation,
        land_y=land_y,
        land_x0=land_x0,
        land_x1=land_x1,
    )
    footer_str = wheel_dict.get("footer_str")
    add_footer_to_drawing(d, footer_str, 12)
    return d


def get_wheel_theory_drawing_configs() -> dict:
    fig2_00_dict = {
        "drawing_type": "wheel_drawing",
        "footer_str": "fig2_00",
        "size": 700,
        "hub_radius": 10,
        "gap": 10,
        "ring_width": 200,
        "stable_units": [],
        "turning_units": [
            {"family_title": "Families In Power", "weight": 1},
        ],
        "turn_rotation": 65,
    }
    fig2_01_dict = {
        "drawing_type": "wheel_drawing",
        "footer_str": "fig2_01",
        "size": 700,
        "hub_radius": 130,
        "gap": 14,
        "ring_width": 130,
        "stable_units": [
            {"family_title": "Family A", "weight": 2},
            {"family_title": "Family B", "weight": 1},
            {"family_title": "Family C", "weight": 1},
        ],
        "turning_units": [
            {"family_title": "Family 1", "weight": 1},
            {"family_title": "Family 2", "weight": 2},
            {"family_title": "Family 3", "weight": 1},
            {"family_title": "Family 4", "weight": 1},
            {"family_title": "Family 5", "weight": 1},
        ],
        "turn_rotation": 65,
    }
    fig2_02_dict = {
        "drawing_type": "wheel_drawing",
        "footer_str": "fig2_02",
        "size": 700,
        "hub_radius": 130,
        "gap": 14,
        "ring_width": 130,
        "stable_units": [
            {"family_title": "King", "weight": 2},
            {"family_title": "Duke", "weight": 1},
            {"family_title": "Prince", "weight": 1},
        ],
        "turning_units": [
            {"family_title": "Advisor 1", "weight": 1},
            {"family_title": "Advisor 2", "weight": 2},
            {"family_title": "Advisor 3", "weight": 1},
            {"family_title": "Advisor 4", "weight": 1},
            {"family_title": "Advisor 5", "weight": 1},
        ],
        "turn_rotation": 65,
    }
    fig2_03_dict = {
        "drawing_type": "wheel_drawing",
        "footer_str": "fig2_03",
        "size": 700,
        "hub_radius": 130,
        "gap": 14,
        "ring_width": 130,
        "stable_units": [
            {
                "family_title": "Family A",
                "weight": 2,
                "land_position": [0.55, 0.65],
            },
            {"family_title": "Family B", "weight": 1, "land_position": [0.45]},
            {"family_title": "Family C", "weight": 1},
        ],
        "turning_units": [
            {"family_title": "Family 1", "weight": 1},
            {"family_title": "Family 2", "weight": 1},
            {"family_title": "Family 3", "weight": 1, "land_position": [0.75]},
            {"family_title": "Family 3.5", "weight": 1},
            {"family_title": "Family 4", "weight": 2, "land_position": [0.2, 0.3]},
            {"family_title": "Family 5", "weight": 2},
        ],
        "turn_rotation": 20,
    }
    return {
        "wheel_fig2_00": fig2_00_dict,
        "wheel_fig2_01": fig2_01_dict,
        "wheel_fig2_02": fig2_02_dict,
        "wheel_fig2_03": fig2_03_dict,
    }


def get_markdown_wheel_theory_drawings() -> dict[str, Drawing]:
    return {
        filename: get_wheel_fig(drawing_config)
        for filename, drawing_config in get_wheel_theory_drawing_configs().items()
    }


def get_markdown_wheel_images() -> list[str]:
    image_file_paths = []
    for filebasename, drawing in get_markdown_wheel_theory_drawings().items():
        image_file_path = save_to_images_dir(drawing, filebasename)
        image_file_paths.append(image_file_path)
    return image_file_paths
