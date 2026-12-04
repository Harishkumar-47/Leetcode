class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        
        @lru_cache(None)
        def find(i,j):
            if j<0 or j>=len(matrix):
                return float("inf")
            if i==len(matrix)-1:
                return matrix[i][j]
            l=find(i+1,j+1)
            d=find(i+1,j)
            r=find(i+1,j-1)

            return matrix[i][j]+min(l,d,r)

        a=float("inf")
        for i in range(len(matrix)):
            a=min(a,find(0,i))
        return a