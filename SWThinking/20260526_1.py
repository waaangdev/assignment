import os

with os.scandir("testdir") as it:
    for i in it:
        print(i.name)