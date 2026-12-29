"""Writes one line to /output/entry.txt."""
import os
LINE="Monday ate my alarm, hid my keys in yesterday's coat, and left me negotiating with the snooze button like it owed me money."
def main():
    os.makedirs("/output",exist_ok=True)
    open("/output/entry.txt","w",encoding="utf-8").write(LINE)
if __name__=="__main__": main()
