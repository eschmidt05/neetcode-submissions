class Solution:

    def isAlphaNum(self, c) -> bool:
        if (ord("A") <= ord(c) <= ord("Z") or 
            ord("a") <= ord(c) <= ord("z") or 
            ord("0") <= ord(c) <= ord("9")):
            return True
        return False

    def isPalindrome(self, s: str) -> bool:
        characters = []
        for c in s:
            if self.isAlphaNum(c):
                characters.append(c.lower())
        string = "".join(characters)
        return string == string[::-1]

