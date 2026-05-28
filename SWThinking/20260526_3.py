import os
dirs = [input(),input()]
sets = [set(),set()]
for i in range(2):
    with os.scandir(dirs[i]) as d:
        for ent in d:
            if(ent.is_file()):
                with open(ent.path,"rb") as f:
                    tmp=''
                    byte = f.read(1)
                    while byte != b"":
                        tmp+=str(byte)
                        byte = f.read(1)
                    sets[i].add((ent.name,ent.stat().st_size,tmp))
if(sets[0]==sets[1]):
    print("같음")
else:
    print("다름")