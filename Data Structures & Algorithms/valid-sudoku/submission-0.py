class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_freq = [1] * 9
        cols_freq = [[1] * 9 for _ in range(9)]
        section = [[1] * 9 for _ in range(9)]

        for row in range(len(board)):
            for col in range(len(board[row])):
                curr = board[row][col] 
                if curr != ".":
                    freq_index = int(curr) - 1
                    if row_freq[freq_index] == 0:
                        return False
                    row_freq[freq_index] = 0;

                    if cols_freq[col][freq_index] == 0:
                        return False
                    cols_freq[col][freq_index] = 0;

                    if section[col // 3 + (row // 3) * 3][freq_index] == 0:
                        return False
                    section[col // 3 + (row // 3) * 3][freq_index] = 0
            row_freq = [1] * 9
        
        return True


                    



        