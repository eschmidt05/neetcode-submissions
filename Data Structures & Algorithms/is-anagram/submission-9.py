class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter_s = {}
        counter_t = {}
        for c in s:
            counter_s[c] = counter_s.get(c, 0) + 1
        for c in t:
            counter_t[c] = counter_t.get(c, 0) + 1

        if len(counter_s) != len(counter_t):
            return False
        for letter in counter_s:
            if counter_t.get(letter, 0) != counter_s[letter]:
                return False
        return True