import os
path = input()

def sol(path):
    with os.scandir(path) as it:
        for i in it:
            if(i.is_dir()):
                sol(i.path)
            else:
                if(os.path.splitext(i.path)[1]=='.txt'):
                    with open(i.path) as f:
                        print(''.join(f.readlines()))
sol(path)