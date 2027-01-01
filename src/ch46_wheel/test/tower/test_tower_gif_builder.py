from ch46_wheel.tower_gif_builder import (
    GROUND_Y,
    HEIGHT,
    TRAP_HEIGHT,
    WIDTH,
    Placement,
    assign_colors,
    create_familyunit_lifting_gif,
    create_tower_gif_file,
    create_tower_gif_frames,
    draw_frame,
    interpolate_positions,
    layout_positions,
    layout_state,
    validate_states,
)
from pathlib import Path
from PIL import Image
from pytest import raises

SQUEEZE_STATES = [[["f0", "f1", "f2"]], [["f0", "f2"], ["f1"]]]


def test_draw_frame_ReturnsObj_Scenario00_ReturnsImage():
    # ESTABLISH
    colors = assign_colors(SQUEEZE_STATES)
    positions = layout_positions(layout_state(SQUEEZE_STATES[0]))

    # WHEN
    frame = draw_frame(positions, colors)

    # THEN
    assert isinstance(frame, Image.Image)
    assert frame.size == (WIDTH, HEIGHT)


def test_layout_state_ReturnsObj_Scenario00_SpreadsOneLevel():
    # ESTABLISH
    state = SQUEEZE_STATES[0]

    # WHEN
    layout = layout_state(state)

    # THEN
    assert layout == {
        "f0": Placement(90, 0),
        "f1": Placement(240, 0),
        "f2": Placement(390, 0),
    }


def test_layout_state_ReturnsObj_Scenario01_PacksSupportingLevel():
    # ESTABLISH
    state = SQUEEZE_STATES[1]

    # WHEN
    layout = layout_state(state)

    # THEN
    assert layout == {
        "f0": Placement(185, 0),
        "f2": Placement(295, 0),
        "f1": Placement(240, 1),
    }


def test_interpolate_positions_ReturnsObj_Scenario00_EndsAtIntendedLayout():
    # ESTABLISH
    start = layout_state(SQUEEZE_STATES[0])
    end = layout_state(SQUEEZE_STATES[1])

    # WHEN
    positions = interpolate_positions(start, end, 1.0)

    # THEN
    assert positions == layout_positions(end)


def test_interpolate_positions_ReturnsObj_Scenario01_MiddleStaysOnGroundUntilSqueezed():
    # ESTABLISH
    start = layout_state(SQUEEZE_STATES[0])
    end = layout_state(SQUEEZE_STATES[1])

    # WHEN
    positions = interpolate_positions(start, end, 0.1)

    # THEN
    assert abs(positions["f1"][1] - GROUND_Y) < 0.5


def test_interpolate_positions_ReturnsObj_Scenario02_MiddleLiftsWhileSqueezed():
    # ESTABLISH
    start = layout_state(SQUEEZE_STATES[0])
    end = layout_state(SQUEEZE_STATES[1])

    # WHEN
    positions = interpolate_positions(start, end, 0.6)

    # THEN
    assert GROUND_Y - TRAP_HEIGHT < positions["f1"][1] < GROUND_Y


def test_validate_states_Raises_Scenario00_NoStates():
    # ESTABLISH
    states = []

    # WHEN / THEN
    with raises(ValueError):
        validate_states(states)


def test_validate_states_Raises_Scenario01_NamesDifferBetweenStates():
    # ESTABLISH
    states = [[["f0", "f1"]], [["f0"], ["f2"]]]

    # WHEN / THEN
    with raises(ValueError):
        validate_states(states)


def test_validate_states_Raises_Scenario02_DuplicateNameInState():
    # ESTABLISH
    states = [[["f0", "f0"]]]

    # WHEN / THEN
    with raises(ValueError):
        validate_states(states)


def test_create_tower_gif_frames_ReturnsObj_Scenario00_ReturnsImages():
    # ESTABLISH
    states = SQUEEZE_STATES

    # WHEN
    frames = create_tower_gif_frames(states)

    # THEN
    assert len(frames) > 0
    for frame in frames:
        assert isinstance(frame, Image.Image)


def test_create_tower_gif_file_WritesFile_Scenario00_WritesAnimatedGif(tmp_path):
    # ESTABLISH
    gif_path = tmp_path / "out.gif"

    # WHEN
    create_tower_gif_file(SQUEEZE_STATES, str(gif_path))

    # THEN
    assert gif_path.exists()
    with Image.open(gif_path) as gif:
        assert gif.n_frames > 1


def test_rebuild_tower_gifs_SpecialCreateGifs(rebuild_docs):
    # ESTABLISH / WHEN / THEN
    # sourcery skip: no-conditionals-in-tests
    if rebuild_docs:
        create_familyunit_lifting_gif()
