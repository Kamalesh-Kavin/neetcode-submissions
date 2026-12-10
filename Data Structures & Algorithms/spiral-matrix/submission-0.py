from typing import List

class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1

        while top <= bottom and left <= right:
            for j in range(left, right + 1):          # left -> right along top row
                res.append(matrix[top][j])
            top += 1

            for i in range(top, bottom + 1):          # top -> bottom along right column
                res.append(matrix[i][right])
            right -= 1

            if top <= bottom:                         # bottom row still exists
                for j in range(right, left - 1, -1): # right -> left
                    res.append(matrix[bottom][j])
                bottom -= 1

            if left <= right:                         # left column still exists
                for i in range(bottom, top - 1, -1): # bottom -> top
                    res.append(matrix[i][left])
                left += 1

        return res