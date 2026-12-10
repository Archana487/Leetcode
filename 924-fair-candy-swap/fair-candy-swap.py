class Solution(object):
    def fairCandySwap(self, aliceSizes, bobSizes):
        suma=sum(aliceSizes)
        sumb=sum(bobSizes)
        diff=(suma-sumb)//2
        bobset=set(bobSizes)
        for a in aliceSizes:
            b=a-diff
            if b in bobset:
              return [a,b]

        