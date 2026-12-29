"""Reads /input/<id>.in, writes /output/<id>.out: field count per CSV line."""
import glob,os
def count(line):
    n=1;inq=False;i=0
    while i<len(line):
        c=line[i]
        if inq:
            if c=='"':
                if i+1<len(line) and line[i+1]=='"': i+=1
                else: inq=False
        elif c=='"': inq=True
        elif c==',': n+=1
        i+=1
    return n
def main():
    ins=sorted(glob.glob("/input/*.in"))
    if not ins: return
    src=ins[0]; stem=os.path.splitext(os.path.basename(src))[0]
    lines=open(src,encoding="utf-8").read().splitlines()
    os.makedirs("/output",exist_ok=True)
    open(f"/output/{stem}.out","w",encoding="utf-8").write("".join(f"{count(l)}\n" for l in lines))
if __name__=="__main__": main()
