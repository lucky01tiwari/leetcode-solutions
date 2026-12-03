class Solution:
    def lastRemaining(self, n: int) -> int:
        first=1
        gap=1
        remaining=n
        left=True

        while remaining>1:
            if left==True or remaining%2==1:
                first+=gap
            gap*=2
            remaining//=2
            left=not left
        return first
