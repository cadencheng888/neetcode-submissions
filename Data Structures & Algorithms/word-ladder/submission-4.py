from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordSet = set(wordList)
        if endWord not in wordSet:
            return 0

        q = deque([(beginWord, 1)])
        visited = set()
        while q:
            word, length = q.popleft()
            visited.add(word)
            if word == endWord:
                return length
            for i in range(len(word)):
                for c in 'abcdefghijklmnopqrstuvwxyz':
                    newWord = word[:i] + c + word[i + 1:]
                    print()
                    if newWord in wordSet and newWord not in visited:

                        visited.add(newWord)
                        q.append([newWord, length + 1])
                        print("new word:", newWord)
                        print("q:", q)
        return 0