class Solution:
    def trailingZeroes(self, n: int) -> int:
        fact=1
        count=0
        for i in range(1,n+1):
            fact*=i 
        d=0
        while d<=0:
            d=fact%10
            fact//=10
            if d==0:
                count+=1
            else:
                break
        return count