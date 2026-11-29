class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded=""
        for word in strs:
            encoded = encoded+ str(len(word)) + "#" + word
        return encoded

    def decode(self, s: str) -> List[str]:
        strs = []
        length = 0
        i = 0
        while i < len(s) - 1:
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            strs.append(s[j+1:j+1+length])
            i = j + length + 1
        return strs

   
