import json, os, pathlib, sys

CAP = 140


def load(stage):
    src = pathlib.Path(stage["root"]) / "entry.txt"
    stage["text"] = src.read_text(encoding="utf-8").strip()


def inspect(stage):
    if not stage["text"] or len(stage["text"]) > CAP:
        sys.exit("houseplant complaint rejected")
    stage["chars"] = len(stage["text"])


def publish(stage):
    dest = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_bytes(stage["text"].encode("utf-8") + b"\n")


def main():
    stage = {"root": pathlib.Path(__file__).resolve().parent}
    for step in (load, inspect, publish):
        step(stage)
    print(json.dumps({"voice": "houseplant", "chars": stage["chars"], "drama": "staged", "tag": "dqhp-r62"}))


if __name__ == "__main__":
    main()
