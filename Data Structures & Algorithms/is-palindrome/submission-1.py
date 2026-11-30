class Solution:
    def isPalindrome(self, s: str) -> bool:
        alpha = {"a", "b", "c", "d","e", "f", "g", "h","i", "j", "k", "l","m", "n", "o", "p","q", "r", "s", "t","u", "v", "w", "x","y", "z", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"}
        chars = ""
        for char in s:
            if char.lower() not in alpha:
                pass
            else:
                chars = chars + char.lower()
        for i in range(int(len(chars)/2)):
            if chars[i] != chars[len(chars) - 1 - i]:
                return False
        return True
        