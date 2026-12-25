"""One-Line Recipe for the Perfect Bowl of Ramen, for make.fun."""

import os

LINE = (
    "Simmer 1L chicken stock, ginger, garlic and a parmesan rind 20 min; "
    "season with soy, miso and chili oil, cook noodles 90 seconds in it, "
    "top with a 6.5-min egg, scallions and sesame, finish with lime."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(out_dir):
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
