MOD, MAX = 1000000007, 100001
pow = [1] * MAX
for i in range(1, MAX):
    pow[i] = (pow[i - 1] * 10) % MOD

class Solution:
    def sumAndMultiply(self, s: str, queries: list[list[int]]) -> list[int]:
        n, res = len(s), []
        A, B, Len = [[0] * (n + 1) for _ in range(3)]

        for i in range(n):
            d = int(s[i])
            A[i + 1] = A[i] + d
            B[i + 1] = (B[i] * 10 + d) % MOD if d else B[i]
            Len[i + 1] = Len[i] + (d > 0)

        res = []

        for l, r in queries:
            r += 1

            sub = (B[l] * pow[Len[r] - Len[l]]) % MOD
            x = (B[r] - sub) % MOD

            res.append((x * (A[r] - A[l])) % MOD)

        return res
        
        # li=[]
        # MOD = 10**9 + 7
        # for l,r in queries:
        #     st=s[l:r+1]
        #     c=0
        #     su=""
        #     for j in st:
        #         if j != '0':
        #             su+=j
        #             c+=int(j)
        #     if su:
        #         li.append((int(su) * c)%MOD)
        #     else:
        #         li.append(0)
        # return li


        # li = []
        # MOD = 10**9 + 7

        # for l, r in queries:
        #     st = s[l:r+1]
        #     c = 0
        #     num = 0

        #     for ch in st:
        #         if ch != '0':
        #             d = int(ch)
        #             num = (num * 10 + d) % MOD
        #             c += d

        #     if c:
        #         li.append((num * c) % MOD)
        #     else:
        #         li.append(0)

        # return li
        
        

