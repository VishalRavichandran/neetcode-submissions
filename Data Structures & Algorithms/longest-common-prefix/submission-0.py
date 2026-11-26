class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        first_word = strs[0]
        for i, ch in enumerate(first_word):
            for word in strs[1:]:
                if i == len(word) or word[i] != ch:
                    return first_word[:i]
        return first_word