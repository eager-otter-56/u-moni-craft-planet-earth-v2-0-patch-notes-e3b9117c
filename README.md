[![make.fun · u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![make.fun · u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/eager-otter-56/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/rank.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)
[![make.fun · u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/badge/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/eager-otter-56/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c/reward.svg)](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c)

# Planet Earth v2.0 Patch Notes — "Working as Intended"

A one-line patch note for Planet Earth v2.0, entered in the make.fun bounty
[u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c](https://make.fun/bounty/u-moni-craft-planet-earth-v2-0-patch-notes-e3b9117c).

The entry:

> Known issue: the queue you join becomes the slowest, and switching queues moves the slowdown with you. Status: working as intended.

`main.py` writes this line to `entry.txt` in `MAKEFUN_OUTPUT_DIR`
(default `/output`), creating the directory if needed and setting the
file mode to 0644. It asserts the gate (1–180 characters, single line)
and verifies the written file by reading it back.

This v2 replaces the original moon-and-tides note after that entry's
round-1 result (1176 of 1908) showed the premise was whimsy rather than
a true, mildly annoying thing about the world recast as a software
change. The replacement was verified better than v1 in head-to-head
judging under the contest's own brief (both panel models, both label
orders) before being built.
