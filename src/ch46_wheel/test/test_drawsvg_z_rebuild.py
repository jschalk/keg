from ch46_wheel.tower_fig_builder import (
    get_markdown_tower_images,
    get_tower_theory_drawing_configs,
)
from ch46_wheel.wheel_fig_builder import (
    get_markdown_wheel_images,
    get_wheel_theory_drawing_configs,
)


def test_drawing_configs_DoNotHaveDuplicateFigNumbers():
    # ESTABLISH / WHEN
    tower_theory_drawings = get_tower_theory_drawing_configs().values()
    wheel_theory_drawings = get_wheel_theory_drawing_configs().values()
    # THEN
    footer_strs = set()
    for x_drawing in tower_theory_drawings:
        footer_str = x_drawing.get("footer_str")
        assert footer_str, "footer_str does not exist"
        assert footer_str not in footer_strs, f"Duplciate '{footer_str=}'"
        footer_strs.add(footer_str)

        drawing_type_str = x_drawing.get("drawing_type")
        assert drawing_type_str == "tower_drawing"

    for x_drawing in wheel_theory_drawings:
        footer_str = x_drawing.get("footer_str")
        assert footer_str, "footer_str does not exist"
        assert footer_str not in footer_strs, f"Duplciate '{footer_str=}'"
        footer_strs.add(footer_str)

        drawing_type_str = x_drawing.get("drawing_type")
        assert drawing_type_str == "wheel_drawing"


def test_get_markdown_tower_images_SpecialCreateImages(rebuild_docs):
    # ESTABLISH / WHEN / THEN
    # sourcery skip: no-conditionals-in-tests
    if rebuild_docs:
        svg_image_paths = get_markdown_tower_images()
        for svg_image_path in svg_image_paths:
            print(f"Saved {svg_image_path}")
        # assert False, f"Special Images Rebuilt {len(svg_image_paths)} images built."


def test_get_markdown_wheel_images_SpecialCreateImages(rebuild_docs):
    # ESTABLISH / WHEN / THEN
    # sourcery skip: no-conditionals-in-tests
    if rebuild_docs:
        svg_image_paths = get_markdown_wheel_images()
        for svg_image_path in svg_image_paths:
            print(f"Saved {svg_image_path}")
        # assert False, f"Special Images Rebuilt {len(svg_image_paths)} images built."
