"""Writes one sentence to /output/entry.txt."""
import os
LINE="I survived a hundred drizzles for you, but that sideways gust outside the station hit my one loose rib and I chose dignity over drowning in a puddle on the way to your meeting."
def main():
    os.makedirs("/output",exist_ok=True)
    open("/output/entry.txt","w",encoding="utf-8").write(LINE)
if __name__=="__main__": main()
