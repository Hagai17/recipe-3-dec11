import os

# Revised after local duels: exact amounts and timing, crisp/molten
# contrast, and hazelnut brown butter beat the vaguer first draft.
LINE = (
    "12 Medjool dates, 40g butter, flaky salt: fry 90 sec/side, skins crisp, "
    "centers molten; spoon hazelnut brown butter over, salt—sticky-toffee luxury in 3 min."
)


def main():
    out = os.environ.get("OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
