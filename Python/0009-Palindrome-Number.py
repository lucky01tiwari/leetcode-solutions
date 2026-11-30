class Solution:
    def isPalindrome(self, x: int) -> bool:
        num = x
        if x<0:
            return False
        rev=0
        while x>0:
            d=x%10
            rev=rev*10+d
            x=x//10
        return rev==num