class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordset = set(wordList)

        if endWord not in wordset:
            return 0
        
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        q = deque([beginWord])
        depth = 1

        while q:
            for _ in range(len(q)):
                word = q.popleft()
                for i in range(len(word)):
                    for c in alphabet:
                        if c == word[i]:
                            continue
                        
                        next_word = word[:i] + c + word[i + 1:]

                        if next_word == endWord:
                            return depth + 1
                        if next_word in wordset:
                            q.append(next_word)
                            wordset.remove(next_word)
            depth +=1
        return 0