from collections import deque, defaultdict

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # 와일드카드 dict
        patterns = defaultdict(list)

        for word in wordList:
            for i in range(len(word)):
                wildcard_word = word[:i] + "*" + word[i+1:]
                patterns[wildcard_word].append(word)
        
        queue = deque()
        # bsf
        for i in range(len(word)):
            wildcard_word = beginWord[:i] + "*" + beginWord[i+1:]
            queue.append(wildcard_word)
        
        visited = set([beginWord])
        cnt = 1

        while queue:
            n = len(queue)

            for _ in range(n):
                wildcard = queue.popleft()
                words = patterns[wildcard]

                for word in words:
                    if word == endWord:
                        return cnt + 1

                    if word not in visited:
                        for i in range(len(word)):
                            wildcard_word = word[:i] + "*" + word[i+1:]
                            queue.append(wildcard_word)
                            visited.add(word)
            cnt += 1
        
        return 0
