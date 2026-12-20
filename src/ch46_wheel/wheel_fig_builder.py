from ch46_wheel.tower_fig_builder import save_to_images_dir
from dataclasses import dataclass
from drawsvg import Circle, Drawing, Lines, Path, Text
from math import cos, radians, sin


@dataclass
class WheelUnit:
    family_title: str = None
    weight: float = 1.0  # share of the circle this family takes
    fill: str = None


def polar_point(cx: float, cy: float, radius: float, angle_deg: float):
    """angle 0 = 12 o'clock, increasing clockwise"""
    rad = radians(angle_deg)
    return cx + radius * sin(rad), cy - radius * cos(rad)


def get_wheel_angles(units: list[WheelUnit], start_angle: float = 0):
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
    units: list[WheelUnit],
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


def draw_wheel(
    d: Drawing,
    cx: float,
    cy: float,
    hub_radius: float,
    gap: float,
    ring_width: float,
    stable_units: list[WheelUnit],
    turning_units: list[WheelUnit],
    turn_rotation: float = 0,
    stable_fill="#D9F2D9",
    turning_fill="#D9E6F7",
    stroke="black",
    stroke_width=2,
    font_size=18,
    arrow_degrees: float = 50,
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


if __name__ == "__main__":
    size = 700
    cx = cy = size / 2

    # Figure 1: hub in 3 families, ring in 5
    d = Drawing(size, size)
    draw_wheel(
        d=d,
        cx=cx,
        cy=cy,
        hub_radius=130,
        gap=14,
        ring_width=130,
        stable_units=[
            WheelUnit("Stable A", 2),
            WheelUnit("Stable B", 1),
            WheelUnit("Stable C", 1),
        ],
        turning_units=[
            WheelUnit("Turn 1", 1),
            WheelUnit("Turn 2", 2),
            WheelUnit("Turn 3", 1),
            WheelUnit("Turn 4", 1),
            WheelUnit("Turn 5", 1),
        ],
        turn_rotation=20,
    )
    d.save_svg("wheel_a.svg")

    # Figure 2: same wheel, ring turned further
    d = Drawing(size, size)
    draw_wheel(
        d=d,
        cx=cx,
        cy=cy,
        hub_radius=130,
        gap=14,
        ring_width=130,
        stable_units=[
            WheelUnit("Stable A", 2),
            WheelUnit("Stable B", 1),
            WheelUnit("Stable C", 1),
        ],
        turning_units=[
            WheelUnit("Turn 1", 1),
            WheelUnit("Turn 2", 2),
            WheelUnit("Turn 3", 1),
            WheelUnit("Turn 4", 1),
            WheelUnit("Turn 5", 1),
        ],
        turn_rotation=65,
    )
    d.save_svg("wheel_b.svg")


def get_markdown_wheel_theory_drawings() -> dict[str, Drawing]:
    return {}


#     t_str = "am i a good father?"
#     low_trust_str = "Families on the Land"
#     fig0_0_dict = {
#         "fig_title_str": t_str,
#         "fig_title_font_size": 18,
#         "fig_title_margin": 20,
#         "footer_str": "fig0_0",
#         "fig_width": 370,
#         "fig_height": 180,
#         "infinity_contacts": {
#             0: {"x0": 120, "y0": 70, "contact_name": "son", "face_status": "Face"}
#         },
#     }
#     fig0_1_dict = {
#         "fig_title_str": t_str,
#         "fig_title_font_size": 18,
#         "footer_str": "fig0_1",
#         "fig_height": 180,
#         "infinity_contacts": {
#             0: {"x0": 70, "y0": 50, "contact_name": "son     ", "face_status": "Face"},
#             1: {"x0": 330, "y0": 50, "contact_name": "daughter", "face_status": "Face"},
#         },
#     }
#     return {
#         "wheel_fig0_0": get_wheel_fig(fig0_0_dict),
#         "wheel_fig0_1": get_wheel_fig(fig0_1_dict),
#         "wheel_fig0_2": get_wheel_fig(fig0_2_dict),
#         "wheel_fig0_3": get_wheel_fig(fig0_3_dict),
#         "wheel_fig0_4": get_wheel_fig(fig0_4_dict),
#         "wheel_fig0_5": get_wheel_fig(fig0_5_dict),
#         "wheel_fig0_6": get_wheel_fig(fig0_6_dict),
#         "wheel_fig0_7": get_wheel_fig(fig0_7_dict),
#         "wheel_fig0_8": get_wheel_fig(fig0_8_dict),
#         "wheel_fig1_00": get_wheel_fig(fig1_00_dict),
#         "wheel_fig1_01": get_wheel_fig(fig1_01_dict),
#         "wheel_fig1_02": get_wheel_fig(fig1_02_dict),
#         "wheel_fig1_03": get_wheel_fig(fig1_03_dict),
#         "wheel_fig1_04": get_wheel_fig(fig1_04_dict),
#         "wheel_fig1_05": get_wheel_fig(fig1_05_dict),
#         "wheel_fig1_06": get_wheel_fig(fig1_06_dict),
#         "wheel_fig1_07": get_wheel_fig(fig1_07_dict),
#         "wheel_fig1_08": get_wheel_fig(fig1_08_dict),
#         "wheel_fig1_09": get_wheel_fig(fig1_09_dict),
#         "wheel_fig1_10": get_wheel_fig(fig1_10_dict),
#         "wheel_fig1_11": get_wheel_fig(fig1_11_dict),
#     }


def rebuild_markdown_wheel_images() -> list[str]:
    image_file_paths = []
    for filebasename, drawing in get_markdown_wheel_theory_drawings().items():
        image_file_path = save_to_images_dir(drawing, filebasename)
        image_file_paths.append(image_file_path)
    return image_file_paths
