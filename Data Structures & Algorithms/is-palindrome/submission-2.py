class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1 # Establish left and right pointer l is start, r is end 

         # while the l pointer is not equal or greater than the right
        while l < r: 

            # while left pointer has not reached or greater than right pointer and is not a valid alpha or num
            while l < r and not self.isAlnum(s[l]): 
                l += 1 # move left pointer to the right 

            #while right pointer is greater than or equal to left pointer and not valid alpha or num 
            while r > l and not self.isAlnum(s[r]): 
                # move right pointer to the left
                r -= 1
            # compare both left and right lower case values and if they arent the same return Falsea
            if s[l].lower() != s[r].lower():
                return False
            # update pointer l move right, r move left
            l,r = l + 1, r - 1
        # If nothing happens then it must be a valid palindrome, return True
        return True

    # function to determine in charater is a valid alpha num by compareing ascii values 
    def isAlnum(self, c):
        return (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9'))
        