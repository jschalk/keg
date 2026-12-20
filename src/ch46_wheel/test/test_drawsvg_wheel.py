from ch46_wheel.wheel_fig_builder import (
    WheelUnit,
    draw_annular_sector,
    draw_wheel,
    get_wheel_angles,
    polar_point,
    rebuild_markdown_wheel_images,
)
from drawsvg import Drawing
from pytest import approx, raises


def test_polar_point_ReturnsObj_Scenario00_CardinalAngles():
    # ESTABLISH
    cx = 100
    cy = 100
    radius = 50
    expected_points = {
        0: (100, 50),  # top
        90: (150, 100),  # right
        180: (100, 150),  # bottom
        270: (50, 100),  # left
    }

    for angle, expected_point in expected_points.items():
        # WHEN
        x, y = polar_point(cx, cy, radius, angle)

        # THEN
        assert x == approx(expected_point[0])
        assert y == approx(expected_point[1])


def test_polar_point_ReturnsObj_Scenario01_ZeroRadiusIsCenter():
    # ESTABLISH
    cx = 100
    cy = 100

    # WHEN
    x, y = polar_point(cx, cy, 0, 137)

    # THEN
    assert x == approx(cx)
    assert y == approx(cy)


def test_get_wheel_angles_ReturnsObj_Scenario00_EqualWeightsSplitEvenly():
    # ESTABLISH
    a_unit = WheelUnit("A")
    b_unit = WheelUnit("B")
    c_unit = WheelUnit("C")
    c_unit_two = WheelUnit("D")

    # WHEN
    angles = get_wheel_angles([a_unit, b_unit, c_unit, c_unit_two])

    # THEN
    assert len(angles) == 4
    assert angles[0] == (a_unit, approx(0), approx(90))
    assert angles[1] == (b_unit, approx(90), approx(180))
    assert angles[2] == (c_unit, approx(180), approx(270))
    assert angles[3] == (c_unit_two, approx(270), approx(360))


def test_get_wheel_angles_ReturnsObj_Scenario01_WeightsAreProportional():
    # ESTABLISH
    a_unit = WheelUnit("A", weight=2)
    b_unit = WheelUnit("B", weight=1)
    c_unit = WheelUnit("C", weight=1)

    # WHEN
    angles = get_wheel_angles([a_unit, b_unit, c_unit])

    # THEN
    assert angles[0][2] - angles[0][1] == approx(180)
    assert angles[1][2] - angles[1][1] == approx(90)
    assert angles[2][2] - angles[2][1] == approx(90)


def test_get_wheel_angles_ReturnsObj_Scenario02_StartAngleShiftsAllUnits():
    # ESTABLISH
    a_unit = WheelUnit("A")
    b_unit = WheelUnit("B")
    start_angle = 20

    # WHEN
    angles = get_wheel_angles([a_unit, b_unit], start_angle=start_angle)

    # THEN
    assert angles[0] == (a_unit, approx(20), approx(200))
    assert angles[1] == (b_unit, approx(200), approx(380))


def test_get_wheel_angles_ReturnsObj_Scenario03_SpansExactly360FromAnyStart():
    # ESTABLISH
    units = [WheelUnit("A", 3), WheelUnit("B", 1), WheelUnit("C", 5)]

    for start_angle in [0, 20, 65, -30]:
        # WHEN
        angles = get_wheel_angles(units, start_angle=start_angle)

        # THEN
        assert angles[0][1] == approx(start_angle)
        assert angles[-1][2] - angles[0][1] == approx(360)


def test_get_wheel_angles_ReturnsObj_Scenario04_EmptyUnits():
    # ESTABLISH
    units = []

    # WHEN
    angles = get_wheel_angles(units)

    # THEN
    assert angles == []


def test_get_wheel_angles_Raises_Scenario05_ZeroTotalWeight():
    # ESTABLISH
    units = [WheelUnit("A", 0), WheelUnit("B", 0)]

    # WHEN / THEN
    with raises(ZeroDivisionError):
        get_wheel_angles(units)


def test_draw_annular_sector_AddsPathToDrawing_Scenario00_PartialSector():
    # ESTABLISH
    d = Drawing(400, 400)

    # WHEN
    draw_annular_sector(d, 200, 200, 50, 100, 0, 90)

    # THEN
    svg = d.as_svg()
    assert "<path" in svg
    assert "<circle" not in svg


def test_draw_annular_sector_AddsCircles_Scenario01_FullSpanRing():
    # ESTABLISH
    d = Drawing(400, 400)

    # WHEN
    draw_annular_sector(d, 200, 200, 50, 100, 0, 360)

    # THEN
    svg = d.as_svg()
    assert "<path" not in svg
    assert svg.count("<circle") == 2


def test_draw_annular_sector_AddsCircle_Scenario02_FullSpanHubHasNoInnerCircle():
    # ESTABLISH
    d = Drawing(400, 400)

    # WHEN
    draw_annular_sector(d, 200, 200, 0, 100, 0, 360)

    # THEN
    assert d.as_svg().count("<circle") == 1


def test_draw_annular_sector_AddsText_Scenario03_TitleOnlyWhenGiven():
    # ESTABLISH
    d_titled = Drawing(400, 400)
    d_untitled = Drawing(400, 400)

    # WHEN
    draw_annular_sector(d_titled, 200, 200, 50, 100, 0, 90, family_title="Fam")
    draw_annular_sector(d_untitled, 200, 200, 50, 100, 0, 90)

    # THEN
    assert ">Fam</text>" in d_titled.as_svg()
    assert "<text" not in d_untitled.as_svg()


def test_draw_annular_sector_UsesLargeArcFlag_Scenario04_OverHalfCircle():
    # ESTABLISH
    d_small = Drawing(400, 400)
    d_large = Drawing(400, 400)

    # WHEN
    draw_annular_sector(d_small, 200, 200, 0, 100, 0, 90)
    draw_annular_sector(d_large, 200, 200, 0, 100, 0, 270)

    # THEN
    assert "A100,100,0,0,1," in d_small.as_svg()
    assert "A100,100,0,1,1," in d_large.as_svg()


def test_draw_wheel_AddsAllFamilies_Scenario00_TitlesPresent():
    # ESTABLISH
    d = Drawing(700, 700)
    stable_units = [WheelUnit("Stable A", 2), WheelUnit("Stable B", 1)]
    turning_units = [WheelUnit("Turn 1"), WheelUnit("Turn 2"), WheelUnit("Turn 3")]

    # WHEN
    draw_wheel(d, 350, 350, 130, 14, 130, stable_units, turning_units)

    # THEN
    svg = d.as_svg()
    for title in ["Stable A", "Stable B", "Turn 1", "Turn 2", "Turn 3"]:
        assert f">{title}</text>" in svg


def test_draw_wheel_KeepsStableSvgFixed_Scenario01_TurnRotationOnlyMovesRing():
    # ESTABLISH
    stable_units = [WheelUnit("Stable A", 2), WheelUnit("Stable B", 1)]
    turning_units = [WheelUnit("Turn 1"), WheelUnit("Turn 2"), WheelUnit("Turn 3")]
    d_zero = Drawing(700, 700)
    d_turned = Drawing(700, 700)

    # WHEN
    draw_wheel(d_zero, 350, 350, 130, 14, 130, stable_units, turning_units, 0)
    draw_wheel(d_turned, 350, 350, 130, 14, 130, stable_units, turning_units, 65)

    # THEN
    stable_a_zero = _get_text_xy(d_zero.as_svg(), "Stable A")
    stable_a_turned = _get_text_xy(d_turned.as_svg(), "Stable A")
    turn_1_zero = _get_text_xy(d_zero.as_svg(), "Turn 1")
    turn_1_turned = _get_text_xy(d_turned.as_svg(), "Turn 1")
    assert stable_a_zero == stable_a_turned
    assert turn_1_zero != turn_1_turned


# TODO delete me
# def test_draw_wheel_SavesSvg_Scenario02_VisualInspection():
#     # ESTABLISH
#     d = Drawing(700, 700)
#     stable_units = [
#         WheelUnit("Stable A", 2),
#         WheelUnit("Stable B"),
#         WheelUnit("Stable C"),
#     ]
#     turning_units = [
#         WheelUnit("Turn 1"),
#         WheelUnit("Turn 2", 2),
#         WheelUnit("Turn 3"),
#         WheelUnit("Turn 4"),
#         WheelUnit("Turn 5"),
#     ]

#     # WHEN
#     draw_wheel(d, 350, 350, 130, 14, 130, stable_units, turning_units, 20)
#     d.save_svg("wheel_visual_inspection.svg")

#     # THEN
#     assert 1 == 2  # visual inspection of wheel_visual_inspection.svg


def _get_text_xy(svg: str, title: str):
    text_start = svg.index(f">{title}</text>")
    tag_start = svg.rindex("<text", 0, text_start)
    tag = svg[tag_start:text_start]
    x = tag.split(' x="')[1].split('"')[0]
    y = tag.split(' y="')[1].split('"')[0]
    return x, y


def test_rebuild_markdown_wheel_images_SpecialCreateImages(rebuild_docs):
    # ESTABLISH / WHEN / THEN
    # sourcery skip: no-conditionals-in-tests
    if rebuild_docs:
        svg_image_paths = rebuild_markdown_wheel_images()
        for svg_image_path in svg_image_paths:
            print(f"Saved {svg_image_path}")
        # assert False, f"Special Images Rebuilt {len(svg_image_paths)} images built."
