class Solution:

    def isAlphaNum(self, c) -> bool:
        if (ord(c) >= ord("A") and ord(c) <= ord("Z")) or (ord(c) >= ord("a") and ord(c) <= ord("z")) or (ord(c) >= ord("0") and ord(c) <= ord("9")):
            return True
        return False

    def isPalindrome(self, s: str) -> bool:
        characters = []
        for c in s:
            if self.isAlphaNum(c):
                characters.append(c.lower())
        string = "".join(characters)
        return string == string[::-1]

