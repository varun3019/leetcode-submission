class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        r=len(matrix)
        c=len(matrix[0])

        def zero_rows(i):
            row=matrix[i]
            for j in range(c):
                if row[j]!=0:
                    row[j]='*'
        def zero_cols(j):
            for i in range(r):
                if matrix[i][j]!=0:
                    matrix[i][j]='*'

        for i in range(r):
            for j in range(c):
                if matrix[i][j]==0:
                    zero_rows(i)
                    zero_cols(j)
        for i in range(r):
            for j in range(c):
                if matrix[i][j]=='*':
                    matrix[i][j]=0
                    
        