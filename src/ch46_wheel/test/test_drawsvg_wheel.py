from ch46_wheel.wheel_fig_builder import (
    LINK_COLORS,
    WheelLink,
    WheelShape,
    draw_annular_sector,
    draw_background,
    draw_land_line,
    draw_land_mappings,
    draw_straight_arrow,
    draw_unit_links,
    draw_wheel,
    get_bottom_arc_angles,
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
    a_unit = WheelShape("A")
    b_unit = WheelShape("B")
    c_unit = WheelShape("C")
    c_unit_two = WheelShape("D")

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
    a_unit = WheelShape("A", weight=2)
    b_unit = WheelShape("B", weight=1)
    c_unit = WheelShape("C", weight=1)

    # WHEN
    angles = get_wheel_angles([a_unit, b_unit, c_unit])

    # THEN
    assert angles[0][2] - angles[0][1] == approx(180)
    assert angles[1][2] - angles[1][1] == approx(90)
    assert angles[2][2] - angles[2][1] == approx(90)


def test_get_wheel_angles_ReturnsObj_Scenario02_StartAngleShiftsAllUnits():
    # ESTABLISH
    a_unit = WheelShape("A")
    b_unit = WheelShape("B")
    start_angle = 20

    # WHEN
    angles = get_wheel_angles([a_unit, b_unit], start_angle=start_angle)

    # THEN
    assert angles[0] == (a_unit, approx(20), approx(200))
    assert angles[1] == (b_unit, approx(200), approx(380))


def test_get_wheel_angles_ReturnsObj_Scenario03_SpansExactly360FromAnyStart():
    # ESTABLISH
    units = [WheelShape("A", 3), WheelShape("B", 1), WheelShape("C", 5)]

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
    units = [WheelShape("A", 0), WheelShape("B", 0)]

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


def test_draw_background_AddsRectangle_Scenario00_FillsWholeDrawing():
    # ESTABLISH
    d = Drawing(400, 300)

    # WHEN
    draw_background(d)

    # THEN
    svg = d.as_svg()
    assert svg.count("<rect") == 1
    assert 'width="400"' in svg.split("<rect")[1]
    assert 'height="300"' in svg.split("<rect")[1]
    assert 'fill="white"' in svg


def test_draw_land_line_AddsLineAndLabel_Scenario00_LabelBelowLine():
    # ESTABLISH
    d = Drawing(700, 800)

    # WHEN
    draw_land_line(d, y=700, x0=40, x1=660, label="land")

    # THEN
    svg = d.as_svg()
    assert "<path" in svg or "<polyline" in svg or "<line" in svg
    _, label_y = _get_text_xy(svg, "land")
    assert float(label_y) > 700


def test_draw_land_line_NoLabel_Scenario01_NoTextWhenLabelNone():
    # ESTABLISH
    d = Drawing(700, 800)

    # WHEN
    draw_land_line(d, y=700, x0=40, x1=660)

    # THEN
    assert "<text" not in d.as_svg()


def test_draw_straight_arrow_AddsShaftAndHead_Scenario00_TwoPaths():
    # ESTABLISH
    d = Drawing(700, 800)

    # WHEN
    draw_straight_arrow(d, x0=350, y0=100, x1=350, y1=200)

    # THEN
    assert d.as_svg().count("<path") == 2


def test_draw_straight_arrow_TipAtEnd_Scenario01_DownwardArrowHeadPoints():
    # ESTABLISH
    d = Drawing(700, 800)

    # WHEN
    draw_straight_arrow(d, x0=350, y0=100, x1=350, y1=200, head_size=16)

    # THEN
    svg = d.as_svg()
    assert "M350,200" in svg  # head starts at the tip
    assert "M350,100" in svg  # shaft starts at the tail


def test_get_bottom_arc_angles_ReturnsObj_Scenario00_SectorContainingBottomIsCentered():
    # ESTABLISH
    angle0 = 100
    angle1 = 260

    # WHEN
    lo, hi = get_bottom_arc_angles(angle0, angle1, attach_degrees=16)

    # THEN
    assert lo == approx(172)
    assert hi == approx(188)


def test_get_bottom_arc_angles_ReturnsObj_Scenario01_SectorNotContainingBottomUsesNearestCorner():
    # ESTABLISH / WHEN / THEN
    # sector in the lower right: corner at 150 is closest to straight down
    lo, hi = get_bottom_arc_angles(60, 150, attach_degrees=16)
    assert lo == approx(134)
    assert hi == approx(150)

    # sector in the lower left: corner at 210 is closest to straight down
    lo, hi = get_bottom_arc_angles(210, 300, attach_degrees=16)
    assert lo == approx(210)
    assert hi == approx(226)


def test_get_bottom_arc_angles_ReturnsObj_Scenario02_NarrowSectorUsesWholeSector():
    # ESTABLISH
    angle0 = 175
    angle1 = 181

    # WHEN
    lo, hi = get_bottom_arc_angles(angle0, angle1, attach_degrees=16)

    # THEN
    assert lo == approx(175)
    assert hi == approx(181)


def test_get_bottom_arc_angles_ReturnsObj_Scenario03_WorksAfterFullTurn():
    # ESTABLISH
    angle0 = 100 + 360
    angle1 = 260 + 360

    # WHEN
    lo, hi = get_bottom_arc_angles(angle0, angle1, attach_degrees=16)

    # THEN
    assert lo == approx(172 + 360)
    assert hi == approx(188 + 360)


def test_draw_land_mappings_AddsNothing_Scenario00_NoLandPositions():
    # ESTABLISH
    d = Drawing(700, 820)
    stable_units = [WheelShape("Stable A"), WheelShape("Stable B")]
    turning_units = [WheelShape("Turn 1"), WheelShape("Turn 2")]

    # WHEN
    draw_land_mappings(
        d, 350, 350, 130, 274, stable_units, turning_units, 0, 714, 40, 660
    )

    # THEN
    assert "<path" not in d.as_svg()


def test_draw_land_mappings_AddsOneShapePerMappedUnit_Scenario01_HubAndRingUnits():
    # ESTABLISH
    d = Drawing(700, 820)
    stable_units = [WheelShape("Stable A", land_position=0.25), WheelShape("Stable B")]
    turning_units = [WheelShape("Turn 1"), WheelShape("Turn 2", land_position=0.75)]

    # WHEN
    draw_land_mappings(
        d, 350, 350, 130, 274, stable_units, turning_units, 0, 714, 40, 660
    )

    # THEN
    svg = d.as_svg()
    assert svg.count("<path") == 2
    assert "<circle" not in svg


def test_draw_land_mappings_LandsOnLandLine_Scenario02_PositionAndWidthMapToX():
    # ESTABLISH
    d = Drawing(700, 820)
    stable_units = [WheelShape("Stable A")]
    turning_units = [WheelShape("Turn 1", land_position=0.5)]
    land_y = 714
    land_width = 0.1  # 0.1 * (660 - 40) = 62 wide, centered on 350

    # WHEN
    draw_land_mappings(
        d,
        350,
        350,
        130,
        274,
        stable_units,
        turning_units,
        0,
        land_y,
        40,
        660,
        land_width=land_width,
    )

    # THEN
    svg = d.as_svg()
    assert f"319.0,{land_y}" in svg
    assert f"381.0,{land_y}" in svg


def test_draw_land_mappings_AddsOneShapePerLandSpot_Scenario05_SameUnitManyLandSpots():
    # ESTABLISH
    d = Drawing(700, 920)
    stable_units = [WheelShape("Stable A")]
    turning_units = [WheelShape("Turn 1", land_position=[0.1, 0.5, 0.9])]
    land_y = 814
    land_width = 0.1  # 62 wide

    # WHEN
    draw_land_mappings(
        d,
        350,
        350,
        130,
        274,
        stable_units,
        turning_units,
        0,
        land_y,
        40,
        660,
        land_width=land_width,
    )

    # THEN
    svg = d.as_svg()
    assert svg.count("<path") == 3
    for land_center in [102.0, 350.0, 598.0]:  # 40 + position * 620
        assert f"{land_center - 31}," in svg and f"{land_center + 31}," in svg


def test_draw_land_mappings_NoCrossing_Scenario06_SlotsOrderedLikeLandSpots():
    # ESTABLISH
    d = Drawing(700, 920)
    stable_units = [WheelShape("Stable A")]
    turning_units = [WheelShape("Turn 1", land_position=[0.9, 0.1, 0.5])]
    land_y = 814

    # WHEN
    draw_land_mappings(
        d, 350, 350, 130, 274, stable_units, turning_units, 0, land_y, 40, 660
    )

    # THEN
    top_xs = []
    for path in d.as_svg().split('d="M')[1:]:
        top_xs.append(float(path.split(",")[0]))
    land_xs = []
    for path in d.as_svg().split('d="M')[1:]:
        land_xs.append(float(path.split(" L")[1].split(",")[0]))
    top_order = sorted(range(3), key=lambda i: top_xs[i])
    land_order = sorted(range(3), key=lambda i: land_xs[i])
    assert top_order == land_order


def test_draw_land_mappings_StartsAtBottomOfUnit_Scenario03_StartsBelowWheelCenter():
    # ESTABLISH
    d = Drawing(700, 820)
    stable_units = [WheelShape("Stable A")]
    turning_units = [WheelShape("Turn 1", land_position=0.5)]
    cy = 350
    ring_outer = 274

    # WHEN
    draw_land_mappings(
        d, 350, cy, 130, ring_outer, stable_units, turning_units, 0, 714, 40, 660
    )

    # THEN
    start = d.as_svg().split('d="M')[1].split(" ")[0]
    start_y = float(start.split(",")[1])
    assert start_y == approx(cy + ring_outer * 0.9903, abs=1)  # cos(8 degrees)


def test_draw_land_mappings_UsesTurnRotation_Scenario04_RingShapeMoves():
    # ESTABLISH
    stable_units = [WheelShape("Stable A")]
    turning_units = [
        WheelShape("Turn 1", land_position=0.5),
        WheelShape("Turn 2"),
        WheelShape("Turn 3"),
    ]
    d_zero = Drawing(700, 820)
    d_turned = Drawing(700, 820)

    # WHEN
    draw_land_mappings(
        d_zero, 350, 350, 130, 274, stable_units, turning_units, 0, 714, 40, 660
    )
    draw_land_mappings(
        d_turned, 350, 350, 130, 274, stable_units, turning_units, 90, 714, 40, 660
    )

    # THEN
    assert d_zero.as_svg() != d_turned.as_svg()


def test_draw_unit_links_AddsDottedCurveAndTwoDots_Scenario00_OneLink():
    # ESTABLISH
    d = Drawing(700, 920)
    stable_unit = WheelShape("Stable A")
    turning_unit = WheelShape("Turn 1")
    link = WheelLink(stable_unit, turning_unit, "gray")

    # WHEN
    draw_unit_links(
        d,
        350,
        350,
        130,
        274,
        [stable_unit],
        [turning_unit, WheelShape("Turn 2")],
        0,
        [link],
    )

    # THEN
    svg = d.as_svg()
    assert svg.count("<path") == 1
    assert svg.count("<circle") == 2
    assert "stroke-dasharray" in svg
    assert LINK_COLORS["gray"] in svg


def test_draw_unit_links_UsesColor_Scenario01_GrayAndRed():
    # ESTABLISH
    stable_unit = WheelShape("Stable A")
    turning_unit = WheelShape("Turn 1")
    other_unit = WheelShape("Turn 2")

    for color in ["gray", "red"]:
        d = Drawing(700, 920)
        link = WheelLink(stable_unit, turning_unit, color)
        other_color = "red" if color == "gray" else "gray"

        # WHEN
        draw_unit_links(
            d, 350, 350, 130, 274, [stable_unit], [turning_unit, other_unit], 0, [link]
        )

        # THEN
        assert LINK_COLORS[color] in d.as_svg()
        assert LINK_COLORS[other_color] not in d.as_svg()


def test_draw_unit_links_AddsOneCurvePerLink_Scenario02_MixedColors():
    # ESTABLISH
    d = Drawing(700, 920)
    stable_a = WheelShape("Stable A")
    stable_b = WheelShape("Stable B")
    turn_1 = WheelShape("Turn 1")
    turn_2 = WheelShape("Turn 2")
    links = [
        WheelLink(stable_a, turn_1, "gray"),
        WheelLink(stable_b, turn_2, "red"),
        WheelLink(turn_1, turn_2, "red"),
    ]

    # WHEN
    draw_unit_links(
        d, 350, 350, 130, 274, [stable_a, stable_b], [turn_1, turn_2], 0, links
    )

    # THEN
    svg = d.as_svg()
    assert svg.count("<path") == 3
    assert svg.count("<circle") == 6
    assert svg.count(LINK_COLORS["red"]) == 2 * 3  # path + 2 dots, twice
    assert svg.count(LINK_COLORS["gray"]) == 3


def test_draw_unit_links_UsesTurnRotation_Scenario03_RingEndMoves():
    # ESTABLISH
    stable_unit = WheelShape("Stable A")
    turning_units = [WheelShape("Turn 1"), WheelShape("Turn 2"), WheelShape("Turn 3")]
    link = WheelLink(stable_unit, turning_units[0], "red")
    d_zero = Drawing(700, 920)
    d_turned = Drawing(700, 920)

    # WHEN
    draw_unit_links(d_zero, 350, 350, 130, 274, [stable_unit], turning_units, 0, [link])
    draw_unit_links(
        d_turned, 350, 350, 130, 274, [stable_unit], turning_units, 90, [link]
    )

    # THEN
    assert d_zero.as_svg() != d_turned.as_svg()


def test_draw_unit_links_Raises_Scenario04_UnknownColor():
    # ESTABLISH
    d = Drawing(700, 920)
    stable_unit = WheelShape("Stable A")
    turning_unit = WheelShape("Turn 1")
    link = WheelLink(stable_unit, turning_unit, "blue")

    # WHEN / THEN
    with raises(ValueError):
        draw_unit_links(d, 350, 350, 130, 274, [stable_unit], [turning_unit], 0, [link])


def test_draw_unit_links_Raises_Scenario05_SameUnitOnBothEnds():
    # ESTABLISH
    d = Drawing(700, 920)
    stable_unit = WheelShape("Stable A")
    turning_unit = WheelShape("Turn 1")
    link = WheelLink(turning_unit, turning_unit, "gray")

    # WHEN / THEN
    with raises(ValueError):
        draw_unit_links(d, 350, 350, 130, 274, [stable_unit], [turning_unit], 0, [link])


def test_draw_unit_links_Raises_Scenario06_UnitNotInWheel():
    # ESTABLISH
    d = Drawing(700, 920)
    stable_unit = WheelShape("Stable A")
    turning_unit = WheelShape("Turn 1")
    stranger = WheelShape("Turn 1")  # equal title, different object
    link = WheelLink(stable_unit, stranger, "gray")

    # WHEN / THEN
    with raises(ValueError):
        draw_unit_links(d, 350, 350, 130, 274, [stable_unit], [turning_unit], 0, [link])


def test_draw_wheel_AddsAllFamilies_Scenario00_TitlesPresent():
    # ESTABLISH
    d = Drawing(700, 700)
    stable_units = [WheelShape("Stable A", 2), WheelShape("Stable B", 1)]
    turning_units = [WheelShape("Turn 1"), WheelShape("Turn 2"), WheelShape("Turn 3")]

    # WHEN
    draw_wheel(d, 350, 350, 130, 14, 130, stable_units, turning_units)

    # THEN
    svg = d.as_svg()
    for title in ["Stable A", "Stable B", "Turn 1", "Turn 2", "Turn 3"]:
        assert f">{title}</text>" in svg


def test_draw_wheel_AddsSideLabels_Scenario03_LeftAndRightLabels():
    # ESTABLISH
    d_labeled = Drawing(700, 700)
    d_unlabeled = Drawing(700, 700)
    stable_units = [WheelShape("Stable A")]
    turning_units = [WheelShape("Turn 1"), WheelShape("Turn 2")]

    # WHEN
    draw_wheel(
        d_labeled,
        350,
        350,
        130,
        14,
        130,
        stable_units,
        turning_units,
        left_label="winning",
        right_label="losing",
    )
    draw_wheel(d_unlabeled, 350, 350, 130, 14, 130, stable_units, turning_units)

    # THEN
    labeled_x_winning, _ = _get_text_xy(d_labeled.as_svg(), "winning")
    labeled_x_losing, _ = _get_text_xy(d_labeled.as_svg(), "losing")
    assert float(labeled_x_winning) < 350 < float(labeled_x_losing)
    assert ">winning</text>" not in d_unlabeled.as_svg()
    assert ">losing</text>" not in d_unlabeled.as_svg()


def test_draw_wheel_KeepsStableSvgFixed_Scenario01_TurnRotationOnlyMovesRing():
    # ESTABLISH
    stable_units = [WheelShape("Stable A", 2), WheelShape("Stable B", 1)]
    turning_units = [WheelShape("Turn 1"), WheelShape("Turn 2"), WheelShape("Turn 3")]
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
