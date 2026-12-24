class Solution:
    def isPalindrome(self, s: str) -> bool:
        copy = ''
        for i in s:
            if i.isalnum():
                copy += i.lower()
        return copy == copy[::-1]

        
            

        