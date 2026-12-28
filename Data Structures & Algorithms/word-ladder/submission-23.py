from collections import deque
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        # begin = cat, end = bop, set = cot, bot, bop
        # q = cat, word = cat
        # i = 0, curr = a 

        word_set = set(wordList)
        if endWord not in word_set:
            return 0
        count = 0
        q = deque()
        q.append([beginWord, 1])
        visited = set()
        letters = "abcdefghijklmnopqrstuvwxyz"

        while q:
            word, length = q.popleft()
            visited.add(word)
            if word == endWord:
                return length
            for i in range(len(word)):
                for letter in letters:
                    curr = word[:i] + letter + word[i + 1:]
                    if curr in word_set and curr not in visited:
                        q.append([curr, length + 1])

        return 0