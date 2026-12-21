class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counter_s = Counter(s)
        counter_t = Counter(t)
        if len(counter_s) != len(counter_t):
            return False
        for letter in counter_s:
            if counter_t.get(letter, 0) != counter_s[letter]:
                return False
        return True