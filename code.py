class Solution:
    def reverseBits(self, n: int) -> int:
        p=[]
        while n>0:
            p.append(n%2)
            n//=2
        while len(p)<32:
            p.append(0)
        
        d=len(p)
        h=0
        for i in range(d):
            h+=p[i]*(2**(d-i-1))
        
        return(h)

        
