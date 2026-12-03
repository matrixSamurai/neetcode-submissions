class Solution:
    def isValidSudokuMultipleHashmaps(self, board: List[List[str]]) -> bool:

        ## Use the Hashmap of the set to solve this

        rowMap = defaultdict(set)
        colMap = defaultdict(set)
        subMap = defaultdict(set)

        ROW, COL = len(board), len(board[0])

        for i in range(ROW):
            for j in range(COL):

                element = board[i][j]

                if element == ".":
                    continue

                subRow, subCol = (i // 3), (j // 3)

                if element in rowMap[i]:
                    return False
                else:
                    rowMap[i].add(element)
                
                if element in colMap[j]:
                    return False
                else:
                    colMap[j].add(element)

                if element in subMap[(subRow, subCol)]:
                    return False
                else:
                    subMap[(subRow, subCol)].add(element)
        
        return True
    
    ## No need to use the Hashmap here
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        seen = set()
        ROW, COL = len(board), len(board[0])

        for i in range(ROW):
            for j in range(COL):

                element = board[i][j]

                if element == ".":
                    continue

                keys = [('r', i, element), ('c', j, element), ('d', i // 3, j // 3, element)]

                for key in keys:
                    if key in seen:
                        return False
                    else:
                        seen.add(key)
        
        return True






        