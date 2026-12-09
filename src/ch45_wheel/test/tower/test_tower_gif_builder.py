from ch45_wheel.tower_gif_builder import HEIGHT, OUTER_START_OFFSET, WIDTH, draw_frame
from PIL import Image

# TODO if this PIL import works bring image changer into repo


def test_draw_frame_ReturnsObj_Scenario00_ReturnsImage():
    # ESTABLISH
    outer_offset = OUTER_START_OFFSET

    # WHEN
    frame = draw_frame(outer_offset)

    # THEN
    assert isinstance(frame, Image.Image)
    assert frame.size == (WIDTH, HEIGHT)
