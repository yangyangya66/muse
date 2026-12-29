"""Writes one line to /output/entry.txt."""
import os
LINE="\"Auld Lang Syne\" — the first wobbling notes before the crowd joins in, every December, because my headphones remember every year I almost forgot."
def main():
    os.makedirs("/output",exist_ok=True)
    open("/output/entry.txt","w",encoding="utf-8").write(LINE)
if __name__=="__main__": main()
