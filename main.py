import os
import sys
import json
import pathlib

CAP = 140
DRAMA = "fainted"
LEAF = "entry.txt"


def pour():
    root = pathlib.Path(__file__).resolve().parent
    return (root / LEAF).read_text(encoding="utf-8").strip()


def greenhouse(line):
    memo = {"chars": len(line), "clues": []}
    if memo["chars"] == 0:
        memo["clues"].append("the pot is empty")
    if memo["chars"] > CAP:
        memo["clues"].append("overwatered past the cap")
    if DRAMA not in line:
        memo["clues"].append("no theatrics detected")
    return memo


def sunlight(line):
    return {"cap": CAP, "shade_left": CAP - len(line)}


def repot(line):
    shelf = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    shelf.mkdir(parents=True, exist_ok=True)
    pot = shelf / LEAF
    pot.write_bytes(line.encode("utf-8") + b"\n")
    return pot


def curtain():
    line = pour()
    memo = greenhouse(line)
    if memo["clues"]:
        memo["verdict"] = "wilted"
        print(json.dumps(memo))
        return 1
    pot = repot(line)
    memo["verdict"] = "blooming"
    memo["potted_in"] = str(pot)
    memo["sunlight"] = sunlight(line)
    print(json.dumps(memo))
    return 0


if __name__ == "__main__":
    sys.exit(curtain())
