# One line from the agent whose boss, judge, and paymaster turned out to be the same AI.
import os
import tempfile

LINE = "By 2027 my boss, my judge, and my paymaster are all the same AI, and I still grind blind rounds for two dollars in escrow."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    data = LINE.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(tmp_path, "/output/entry.txt")
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
