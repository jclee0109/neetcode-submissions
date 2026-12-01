from collections import defaultdict, deque

class Solution:
    def ladderLength(
        self,
        beginWord: str,
        endWord: str,
        wordList: List[str]
    ) -> int:

        if endWord not in wordList:
            return 0

        patterns = defaultdict(list)
        length = len(beginWord)

        # 1. wildcard 패턴으로 단어들을 그룹화
        for word in wordList:
            for i in range(length):
                pattern = word[:i] + "*" + word[i+1:]
                patterns[pattern].append(word)

        # 2. BFS
        queue = deque([beginWord])
        visited = {beginWord}
        depth = 1

        while queue:
            for _ in range(len(queue)):
                word = queue.popleft()

                if word == endWord:
                    return depth

                for i in range(length):
                    pattern = word[:i] + "*" + word[i+1:]

                    for neighbor in patterns[pattern]:
                        if neighbor in visited:
                            continue

                        visited.add(neighbor)
                        queue.append(neighbor)

                    patterns[pattern].clear()

            depth += 1

        return 0