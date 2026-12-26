"""Edge of Breakfast -- a wordless rescue at the kitchen counter.

The joke I wanted is not the usual heist, where the hamster is simply
stealing breakfast and getting away with it. Here breakfast is already
half lost. The croissant has slid so far across the wooden counter that
its heavy curved tip hangs out over the drop to the kitchen floor,
crumbs peeling off and fluttering down toward the rug. One more inch
and the whole golden, flaky treasure is gone.

So the tiny hamster has turned rescuer. It has looped a length of
kitchen twine around the croissant's middle, knotted it tight, and
planted itself in the sink like a sailor bracing against a storm,
feet wedged on the steel rim, both paws wrapped around the rope,
leaning its whole round body backwards against a pastry many times
its own weight. The cheeks are puffed, the eyes are wide, and the
expression says everything a caption would only spoil: hold on,
hold on, do not let breakfast fall.

That tension is the whole gag. The rope is a straight diagonal line
of effort between two absurdly mismatched opponents -- a palm-sized
rodent in a sink and a croissant the size of a sofa cushion -- while
the cozy morning kitchen, the daisies in the jug, the butter dish and
the checked tea towel all carry on calmly around the emergency, as if
this were a perfectly ordinary Tuesday.

No words appear anywhere in the picture. The strain, the scale and
the teetering pastry have to tell the story on their own, at a glance,
even as a thumbnail.

This program simply copies the finished picture, entry.png, which
ships beside it in the repository, into the output directory the
grader provides, under the name entry.png.
"""

import os
import shutil

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # the gate caps the picture at 1 MiB


def check_picture(path):
    """Refuse to ship anything that is not a whole, in-cap PNG.

    The rescue only works if the picture actually arrives, so verify
    the file exists, starts with the PNG signature, and stays under
    the size cap before copying it anywhere.
    """
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, outside the gate cap")
    with open(path, "rb") as handle:
        if handle.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise SystemExit("entry.png does not start with a PNG signature")
    return size


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    size = check_picture(source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({size} bytes)")


if __name__ == "__main__":
    main()
