class DoubleHash:
    def __init__(self, s):
        # we can formulate the hash by using biggest power in smallest pos to avoid using modular
        # inverses
        N = len(s)
        self.B1 = 31
        self.M1 = 10**9 + 7

        self.B2 = 53
        self.M2 = 10**9 + 9

        # prefix sums / prefix powers
        self.p1 = [1] * (N + 1)
        self.p2 = [1] * (N + 1)
        self.h1 = [0] * (N + 1)
        self.h2 = [0] * (N + 1)
        
        # init the prefix hashes
        for i in range(1, N + 1):
            # important to have +1 (unlike in numbers), so that 00000 is 
            # different from 000, handles leading zeros
            x = (ord(s[i - 1]) - ord("0")) + 1

            self.p1[i] = (self.p1[i - 1] * self.B1) % self.M1
            self.p2[i] = (self.p2[i - 1] * self.B2) % self.M2

            # NOTICE how we multiply the hash by base, NOT the entering char
            # we are making biggest pow on s[0] to avoid using modular inverses
            self.h1[i] = ((self.h1[i - 1] * self.B1) + x) % self.M1
            self.h2[i] = ((self.h2[i - 1] * self.B2) + x) % self.M2

    
    def get(self, l, r):
        # get the hash of s[l:r] (inclusive of l and r)
        length = r - l + 1

        # now subtract the head, leaving the tails for both hashes
        hash1 = (self.h1[r + 1] - (self.h1[l] * self.p1[length])) % self.M1
        hash2 = (self.h2[r + 1] - (self.h2[l] * self.p2[length])) % self.M2

        return (hash1, hash2)