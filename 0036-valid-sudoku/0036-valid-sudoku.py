import math
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # hash set for every row , col, box
        # iterate and check corresponding hashset,
            # if repeating return false
            # else add to the hash set an continue the iteration

        row = [set() for _ in range(len(board))] # [[5,3,7],[6,1,9,7]]
        col = [set() for _ in range(len(board))] # [[5,6],[3],[1], [7,9],[5]]
        box_size = int(sqrt(len(board)))
        print(box_size)
        box = [[set() for _ in range(box_size)]  for _ in range(box_size)]
        
        for i in range(len(board)):
            for j in range(len(board)):
                if board[i][j] != '.': 
                    curr = board[i][j] # 5
                    if curr in row[i]: #
                        return False
                    elif curr in col[j]:
                        return False
                    elif curr in box[i//box_size][j//box_size]:
                        return False
                    row[i].add(curr)
                    col[j].add(curr)
                    box[i//box_size][j//box_size].add(curr)

        return True

        