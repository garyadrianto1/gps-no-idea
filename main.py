import os

ENTRY = """I have selected the scenic route. On your left you will see the same grain silo three times, each from a slightly worse angle."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    # Guard: ensure the output directory exists and is writable.
    try:
        os.makedirs(out_dir, exist_ok=True)
        _probe = os.path.join(out_dir, ".write-probe")
        with open(_probe, "w", encoding="utf-8") as _pf:
            _pf.write("ok")
        os.remove(_probe)
    except OSError:
        out_dir = os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
