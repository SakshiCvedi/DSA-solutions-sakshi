def isValidSudoku(self, board: list[list[str]]) -> bool:
        # Approach 1 - using hashmap - time - O(n^2) space - O(n^2)
        row_size=len(board)
        col_size=len(board[0])
        row_set = [set() for _ in range(row_size)]
        col_set = [set() for _ in range(col_size)]
        grid_set = [set() for _ in range(9)]

        # Traverse through board
        for i in range(row_size):
            for j in range(col_size):
                num = board[i][j]
                if(num=="."):
                    continue
                grid_index = ((i//3)*3)+(j//3)
                if(num in row_set[i] or num in col_set[j] or num in grid_set[grid_index]):
                    return False
                row_set[i].add(num)
                col_set[j].add(num)
                grid_set[grid_index].add(num)
        return True

        # Approach 2 - Optimise space to O(n) using one set only