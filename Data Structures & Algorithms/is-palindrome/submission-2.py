class Solution:
    def isPalindrome(self, s: str) -> bool:
        characters = []
        for c in s:
            if c.isalnum():
                characters.append(c.lower())
        string = "".join(characters)
        return string == string[::-1]