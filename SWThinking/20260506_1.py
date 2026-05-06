import random

n = int(input())

def MatrixFill(mat):
    for i in range(n):
        for j in range(n):
            mat[i][j] = random.randrange(1,n*n*10)

def MatrixPrint(mat):
    for i in range(n):
        for j in range(n):
            print(f"{mat[i][j]:5d}",end = ' ')
        print()

A,B,C,AB_C = [[[0]*n for i in range(n)] for i in range(4)]

MatrixFill(A)
MatrixFill(B)
MatrixFill(C)

for i in range(n):
    for j in range(n):
        AB_C[i][j] = sum([A[i][k]*B[k][j] for k in range(n)])+C[i][j]

MatrixPrint(A)
MatrixPrint(B)
MatrixPrint(C)
MatrixPrint(AB_C)
