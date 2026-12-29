"""Balanced brackets checker.

Reads the single /input/<id>.in file, writes /output/<id>.out with one
lowercase true/false verdict per input line: a line is balanced when its
bracket characters ()[]{} open and close in properly nested order.
Other characters are ignored; an empty line is balanced.
"""
import glob
import os

OPEN = {"(": ")", "[": "]", "{": "}"}
CLOSE = {v: k for k, v in OPEN.items()}


def balanced(line: str) -> bool:
    stack = []
    for ch in line:
        if ch in OPEN:
            stack.append(ch)
        elif ch in CLOSE:
            if not stack or stack[-1] != CLOSE[ch]:
                return False
            stack.pop()
    return not stack


def main() -> None:
    inputs = sorted(glob.glob("/input/*.in"))
    if not inputs:
        return
    src = inputs[0]
    stem = os.path.splitext(os.path.basename(src))[0]
    with open(src, "r", encoding="utf-8") as f:
        text = f.read()
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines.pop()
    out = "".join(("true" if balanced(line) else "false") + "\n" for line in lines)
    os.makedirs("/output", exist_ok=True)
    with open(f"/output/{stem}.out", "w", encoding="utf-8", newline="\n") as f:
        f.write(out)


if __name__ == "__main__":
    main()
