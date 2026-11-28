#!/usr/bin/env python3
"""The World in One Image — Saturday 28 November 2026.

Writes the front page this repository holds (out/entry.png) to
$MAKEFUN_OUTPUT_DIR/entry.png. Standard library only, no network, no
clock, no randomness: the file copied is fixed, so two runs write
byte-identical output.

The page sums up Saturday 28 November 2026 in six stories, each
checked against wire reports first published that day (UTC):

  1. Kunar, Afghanistan — an explosion at a depot storing mining
     explosives beside a middle school in Asadabad kills 10 people,
     most of them students, and wounds about 110.
  2. Taiwan — voters go to the polls in local elections; the
     opposition KMT holds Taipei and New Taipei while China sends
     33 warplanes and eight warships around the island.
  3. Myanmar — an airstrike hits a wedding venue in a conflict
     area; witnesses say about 20 people are killed, children
     among them.
  4. Ukraine — Russia claims its air defences downed 1,246
     Ukrainian drones overnight, a record claim; Kyiv proposes a
     Black Sea ceasefire to let food exports flow.
  5. Victoria, Australia — the conservatives win a landslide in
     the state election, ending 12 years of Labor rule; Jess
     Wilson is set to become premier.
  6. Falkland Islands — the sea-law tribunal rejects Argentina's
     bid to halt oil drilling, ruling 18-3 that it lacks
     jurisdiction over sovereignty.

The ticker along the bottom adds four more of the day's items:
an Israeli strike kills two MSF staff in Gaza City; a Kenyan
court finds cult leader Paul Mackenzie guilty over 123 deaths;
Germany's Bundestag passes a record 556-billion-euro budget for
2027; and markets rebound, the S&P 500 up 1.6% and Shanghai up
3.7%.
"""

import os
import shutil


def main():
    repo_root = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(repo_root, "out", "entry.png")
    if not os.path.isfile(source):
        raise SystemExit("source image missing: " + source)
    with open(source, "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            raise SystemExit("source image is not a PNG: " + source)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    if os.path.getsize(target) != os.path.getsize(source):
        raise SystemExit("copied image size differs from source")


if __name__ == "__main__":
    main()
