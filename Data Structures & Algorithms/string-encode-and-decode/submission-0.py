class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for word in strs:
            encoded.append(str(len(word))+"#"+word)
        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        left, right = 0,0
        decoded = []
        while right < len(s):
            if s[right] == "#":
                n = int(s[left:right])
                decoded.append(s[right+1:right+n+1])
                right = right + n +1
                left = right
            right += 1
        return decoded
