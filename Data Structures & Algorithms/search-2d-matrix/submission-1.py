class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #Brute force method: time: O(n * m), Space: O(1)
        # Linear Search
        # m will act as the number of rows of the matrix
        m = len(matrix)
        # n will act as the number of columns of the matrix
        n = len(matrix[0])
        # two for loop to go throught the whole matrix rows and columns
        for i in range(m):
            for j in range(n):
                # if an element in the matrix is equal to the target we return True 
                if matrix[i][j] == target:
                    return True
        #when we exit the loop and we havent found the target value, return False
        return False
            



        
        