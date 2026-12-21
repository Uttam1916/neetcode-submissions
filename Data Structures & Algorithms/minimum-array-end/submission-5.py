class Solution:
    def minEnd(self, n: int, x: int) -> int:
        res = list(format(x, 'b'))
        nbin = format(n - 1, 'b')
        
        j = len(nbin) - 1
        for i in range(len(res) - 1, -1, -1):
            if j < 0:
                break
            if res[i] == '0':
                res[i] = nbin[j]
                j -= 1
                
        remaining = nbin[:j + 1] if j >= 0 else ""
        return int(remaining + "".join(res), 2)


        