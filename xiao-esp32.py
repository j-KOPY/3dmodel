from build123d import *
from ocp_vscode import show

# Enclosure parameters
length = 38
width = 18
height = 12
margin = 2

# USB-C port cutout (standard spec: 8.94 x 3.26mm, with rounded corners)
usbc_width = 9.0
usbc_height = 3.5
usbc_radius = 1.6
usbc_z_offset = 3  # mm from face center along Z (positive = down)

with BuildPart() as base:
    with BuildSketch() as base_sketch:
        RectangleRounded(length+margin, width+margin, radius=2)
    extrude(amount=height)
    topf = base.faces().sort_by(Axis.Z)[-1]
    offset(amount=margin, openings=topf)

    # USB-C cutout centered on face 5, cutting inward through the wall
    face5 = base.faces()[5]
    with BuildSketch(face5):
        with Locations((0, usbc_z_offset)):
            RectangleRounded(usbc_width, usbc_height, radius=usbc_radius)
    extrude(amount=-(margin + 1), mode=Mode.SUBTRACT)

show(base)
