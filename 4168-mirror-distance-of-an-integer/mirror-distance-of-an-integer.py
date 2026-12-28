class Solution:
    def mirrorDistance(self, n: int) -> int:
        sum=0
        temp=n
        while temp!=0:
            r=temp%10
            sum=sum*10+r
            temp=temp//10
        return abs(n-sum)