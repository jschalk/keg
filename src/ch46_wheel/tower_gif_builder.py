from dataclasses import dataclass
from pathlib import Path
from PIL import (
    Image as PIL_Image,
    ImageDraw as PIL_ImageDraw,
    ImageFont as PIL_ImageFont,
)

LABEL_COLOR = (0, 0, 0)
LABEL_SIZE = 20
WIDTH = 480
HEIGHT = 300
GROUND_Y = 250
BACKGROUND = (245, 243, 238)
GROUND_COLOR = (90, 90, 90)
PALETTE = [
    (66, 133, 244),
    (234, 88, 12),
    (34, 160, 90),
    (150, 80, 200),
    (200, 140, 0),
    (200, 50, 90),
]
TRAP_WIDTH = 110
TRAP_HEIGHT = 60
TOP_INSET = 22
SLOPE = TRAP_HEIGHT / TOP_INSET
CENTER_X = 240
SPREAD_SPACING = 150
FRAME_MS = 40
HOLD_FRAMES = 14
END_HOLD_FRAMES = 30
TRANSITION_FRAMES = 40


@dataclass(frozen=True)
class Placement:
    x: float
    level: int


def trapezoid_points(center_x, bottom_y) -> list[tuple]:
    """Return the four corners of an upright trapezoid."""
    half_wide = TRAP_WIDTH / 2
    half_narrow = TRAP_WIDTH / 2 - TOP_INSET
    top_y = bottom_y - TRAP_HEIGHT
    return [
        (center_x - half_wide, bottom_y),
        (center_x + half_wide, bottom_y),
        (center_x + half_narrow, top_y),
        (center_x - half_narrow, top_y),
    ]


def ease_in_out(t):
    return t * t * (3 - 2 * t)


def validate_states(states):
    """Raise ValueError unless states is non-empty and every state holds the same
    unique trapezoid names."""
    if not states:
        raise ValueError("states must hold at least one state")
    first_names = None
    for state in states:
        names = [name for level in state for name in level]
        if len(names) != len(set(names)):
            raise ValueError("a trapezoid name appears twice in one state")
        if first_names is None:
            first_names = set(names)
        elif set(names) != first_names:
            raise ValueError("every state must contain the same trapezoid names")


def assign_colors(states) -> dict[str, tuple[int, int, int]]:
    names = sorted(name for level in states[0] for name in level)
    return {name: PALETTE[index % len(PALETTE)] for index, name in enumerate(names)}


def layout_state(state) -> dict:
    """Map each name to a Placement.

    state is a list of levels, bottom to top; each level is a list of names,
    left to right. A level that supports another level is packed with its
    trapezoids touching; a level with nothing above it is spread out.
    """
    placements = {}
    for level, names in enumerate(state):
        supports_above = level + 1 < len(state) and len(state[level + 1]) > 0
        spacing = TRAP_WIDTH if supports_above else SPREAD_SPACING
        for index, name in enumerate(names):
            x = CENTER_X + (index - (len(names) - 1) / 2) * spacing
            placements[name] = Placement(x, level)
    return placements


def layout_positions(layout) -> dict[str, tuple]:
    return {
        name: (placement.x, GROUND_Y - placement.level * TRAP_HEIGHT)
        for name, placement in layout.items()
    }


def interpolate_positions(start, end, t) -> dict:
    """Return {name: (x, bottom_y)} part way from layout start to layout end.

    A trapezoid that rises is pushed up by the slanted sides of same-level
    trapezoids that stay put in height, as they close in on it.
    """
    eased = ease_in_out(t)
    xs = {name: start[name].x + (end[name].x - start[name].x) * eased for name in start}
    positions = {}
    for name in start:
        start_level = start[name].level
        rise = (end[name].level - start_level) * TRAP_HEIGHT
        base_y = GROUND_Y - start_level * TRAP_HEIGHT
        neighbors = [
            other
            for other in start
            if other != name
            and start[other].level == start_level
            and end[other].level == start_level
        ]
        if rise > 0 and neighbors:
            squeeze = max(
                (TRAP_WIDTH - abs(xs[name] - xs[other])) * SLOPE for other in neighbors
            )
            lift = max(squeeze, rise * eased**4)
            lift = max(0.0, min(float(rise), lift))
        else:
            lift = rise * eased
        positions[name] = (xs[name], base_y - lift)
    return positions


def draw_frame(positions, colors) -> PIL_Image:
    image = PIL_Image.new("RGB", (WIDTH, HEIGHT), BACKGROUND)
    draw = PIL_ImageDraw.Draw(image)
    draw.line([(0, GROUND_Y), (WIDTH, GROUND_Y)], fill=GROUND_COLOR, width=3)
    font = PIL_ImageFont.load_default(size=LABEL_SIZE)
    for name in sorted(positions):
        x, bottom_y = positions[name]
        draw.polygon(trapezoid_points(x, bottom_y), fill=colors[name])
        draw.text(
            (x, bottom_y - TRAP_HEIGHT / 2),
            name,
            fill=LABEL_COLOR,
            font=font,
            anchor="mm",
        )
    return image


def create_tower_gif_frames(states) -> list[PIL_Image.Image]:
    validate_states(states)
    colors = assign_colors(states)
    layouts = [layout_state(state) for state in states]
    frames = []
    first_frame = draw_frame(layout_positions(layouts[0]), colors)
    for _ in range(HOLD_FRAMES):
        frames.append(first_frame)
    for index in range(1, len(layouts)):
        start = layouts[index - 1]
        end = layouts[index]
        for step in range(1, TRANSITION_FRAMES + 1):
            positions = interpolate_positions(start, end, step / TRANSITION_FRAMES)
            frames.append(draw_frame(positions, colors))
        is_last = index == len(layouts) - 1
        hold_frame = draw_frame(layout_positions(end), colors)
        for _ in range(END_HOLD_FRAMES if is_last else HOLD_FRAMES):
            frames.append(hold_frame)
    return frames


def create_tower_gif_file(states: list[list[str]], file_path):
    frames = create_tower_gif_frames(states)
    frames[0].save(
        file_path,
        save_all=True,
        append_images=frames[1:],
        duration=FRAME_MS,
        loop=0,
    )


def create_familyunit_lifting_gif():
    project_dir = Path(__file__).resolve().parent
    lifting_file_path = project_dir / "images" / "tower_familyunit_lifting.gif"

    states = [[["f0", "f1", "f2"]], [["f0", "f2"], ["f1"]]]
    create_tower_gif_file(states, lifting_file_path)
