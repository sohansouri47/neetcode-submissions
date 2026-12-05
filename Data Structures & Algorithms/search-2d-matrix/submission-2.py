class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l=0
        r=len(matrix)-1
        rsidx=0
        while l<=r:

            row=(l+r)//2

            if target>matrix[row][-1]:
                l=row+1
            elif target<matrix[row][0]:
                r=row-1
            else:
                break
        if not (l<=r):
            return False

        row=(r+l)//2
        l,r=0,len(matrix[0])-1
        while l <= r:
            m = (l + r) // 2
            if target > matrix[row][m]:
                l = m + 1
            elif target < matrix[row][m]:
                r = m - 1
            else:
                return True
        return False
