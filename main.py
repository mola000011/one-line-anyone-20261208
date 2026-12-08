# Body First: one line of advice for a fresh start, published verbatim.
import os

FRESH_START_LINE = "Make the bed, open a window, walk to the corner: on day one, let your body go first while your heart catches up."


def publish_fresh_start_line():
    # Gate is 1-120 UTF-8 characters; this line is 112.
    assert 1 <= len(FRESH_START_LINE) <= 120
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "wb") as entry:
        entry.write(FRESH_START_LINE.encode("utf-8"))
    with open(entry_path, "rb") as entry:
        assert entry.read() == FRESH_START_LINE.encode("utf-8")  # read-back proof


if __name__ == "__main__":
    publish_fresh_start_line()
