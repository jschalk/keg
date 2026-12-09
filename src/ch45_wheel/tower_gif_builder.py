from PIL import Image, ImageDraw

WIDTH = 480
HEIGHT = 300
GROUND_Y = 250
BACKGROUND = (245, 243, 238)
GROUND_COLOR = (90, 90, 90)
OUTER_COLOR = (66, 133, 244)
MIDDLE_COLOR = (234, 88, 12)
TRAP_WIDTH = 110
TRAP_HEIGHT = 60
TOP_INSET = 22
FRAME_MS = 40
CENTER_X = 240
OUTER_START_OFFSET = 150
OUTER_END_OFFSET = 55
CONTACT_OFFSET = 110
SLOPE = TRAP_HEIGHT / TOP_INSET


def trapezoid_points(center_x, bottom_y, inverted=False):
    """Return four corners; inverted puts the wide edge on top."""
    half_wide = TRAP_WIDTH / 2
    half_narrow = TRAP_WIDTH / 2 - TOP_INSET
    top_y = bottom_y - TRAP_HEIGHT
    if inverted:
        return [
            (center_x - half_narrow, bottom_y),
            (center_x + half_narrow, bottom_y),
            (center_x + half_wide, top_y),
            (center_x - half_wide, top_y),
        ]
    return [
        (center_x - half_wide, bottom_y),
        (center_x + half_wide, bottom_y),
        (center_x + half_narrow, top_y),
        (center_x - half_narrow, top_y),
    ]


def ease_in_out(t):
    return t * t * (3 - 2 * t)


def wedge_lift(outer_offset):
    """Height the middle wedge is pushed up by the outer trapezoids' slanted edges."""
    lift = (CONTACT_OFFSET - outer_offset) * SLOPE
    return max(0.0, min(float(TRAP_HEIGHT), lift))


def draw_frame(outer_offset):
    image = Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    draw = ImageDraw.Draw(image)
    draw.line([(0, GROUND_Y), (WIDTH, GROUND_Y)], fill=GROUND_COLOR, width=3)
    lift = wedge_lift(outer_offset)
    draw.polygon(trapezoid_points(CENTER_X, GROUND_Y - lift), fill=MIDDLE_COLOR)
    draw.polygon(trapezoid_points(CENTER_X - outer_offset, GROUND_Y), fill=OUTER_COLOR)
    draw.polygon(trapezoid_points(CENTER_X + outer_offset, GROUND_Y), fill=OUTER_COLOR)
    return image


def build_frames():
    frames = []
    for _ in range(14):
        frames.append(draw_frame(OUTER_START_OFFSET))

    squeeze_frames = 40
    for i in range(1, squeeze_frames + 1):
        t = ease_in_out(i / squeeze_frames)
        offset = OUTER_START_OFFSET + (OUTER_END_OFFSET - OUTER_START_OFFSET) * t
        frames.append(draw_frame(offset))

    for _ in range(30):
        frames.append(draw_frame(OUTER_END_OFFSET))

    return frames


def main():
    frames = build_frames()
    frames[0].save(
        "squeeze_trapezoids.gif",
        save_all=True,
        append_images=frames[1:],
        duration=FRAME_MS,
        loop=0,
    )


if __name__ == "__main__":
    main()
