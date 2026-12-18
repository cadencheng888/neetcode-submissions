from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordSet = set(wordList)
        if beginWord in wordSet:
            wordSet.remove(beginWord)
        visited = set()
        if endWord not in wordSet:
            return 0
        q = deque([(beginWord, 1)])
        while q:
            word, length = q.popleft()
            visited.add(word)
            if word == endWord:
                return length
            for i in range(len(word)):
                for c in "abcdefghijklmnopqrstuvwxyz":
                    newWord = word[:i] + c + word[i + 1:]
                    if newWord in wordSet and newWord not in visited:
                        q.append((newWord, length + 1))

        return 0

