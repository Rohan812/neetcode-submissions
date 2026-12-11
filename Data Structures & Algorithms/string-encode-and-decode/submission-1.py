class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for word in strs:
            encoded.append(str(len(word)) + "#" + word)
        return "".join(encoded)

    def decode(self, s: str) -> List[str]:
        left, right = 0,0
        decoded = []
        while right < len(s):
            if s[right] == "#":
                len_word = int(s[left: right])
                right += 1
                decoded.append(s[right:right + len_word])
                right += len_word
                left = right
            right +=1
        return decoded