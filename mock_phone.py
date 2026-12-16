"""
SAMPLE: a stand-in for the phone control step.

The original automation remote-controlled an iPhone: it moved through the
attendee list in the Hannover Messe event app and captured each screen. This
mock replays that loop against saved sample screens so the whole pipeline can
run on a laptop with no phone attached. It does not control a real device.

Usage:
    python src/mock_phone.py sample/screens captured/
"""
import argparse
import glob
import os
import shutil
import time


def swipe_and_capture(screens, out_dir, delay=0.0):
    os.makedirs(out_dir, exist_ok=True)
    for n, png in enumerate(sorted(glob.glob(os.path.join(screens, "*.png"))), start=1):
        # On the real setup this is where the automation swiped to the next
        # part of the list and took a screenshot.
        dest = os.path.join(out_dir, f"capture-{n:03d}.png")
        shutil.copy(png, dest)
        print(f"swipe -> capture {os.path.basename(dest)}")
        time.sleep(delay)


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("screens_dir")
    p.add_argument("out_dir")
    a = p.parse_args()
    swipe_and_capture(a.screens_dir, a.out_dir)
