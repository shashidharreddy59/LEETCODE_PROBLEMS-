class Solution:
    def countLargestGroup(self, n: int) -> int:
        groups={}
        for i in range(1,n+1):
            s=sum(map(int,str(i)))
            groups[s]=groups.get(s,0)+1
        largest=max(groups.values())
        return list(groups.values()).count(largest)