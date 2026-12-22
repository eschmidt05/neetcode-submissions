class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "@" + s
        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []
        l = 0
        r = 1
        while r < len(s):
            if s[r] == "@":
                length = int(s[l:r])
                word = s[r + 1: r + 1 + length]
                decoded.append(word)
                l = r + 1 + length
                r = l + 1
            else:
                r += 1
        return decoded

