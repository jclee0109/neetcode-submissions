class TrieNode:
    def __init__(self):
        self.is_end = False
        self.child = {} # {c: TrieNode}
        self.word = ''

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word:str):
        node = self.root
        for c in word:
            if c not in node.child:
                node.child[c] = TrieNode()
            node = node.child[c]
        
        node.is_end = True
        node.word = word
    
    def search(self, idx:int, word:str): # idx는 *을 의미한다고 가정
        result = []

        def dsf(i:int, node:Optional[TrieNode])->bool:
            if i == len(word):
                if word != node.word and node.is_end:
                    result.append(node.word)
                    return True                    

                return False
            
            if i == idx: # *인 node에 도착했다.
                for child in node.child.values():
                    if dsf(i+1, child):
                        return True

                return False

            if word[i] not in node.child:
                return False
            
            return dsf(i+1, node.child[word[i]])

        dsf(0, self.root)
        return result


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        trie = Trie()
        trie.insert(beginWord)
        
        adj = {beginWord: [], endWord: []}

        for word in wordList:
            trie.insert(word)
            adj[word] = []
            
            for i in range(len(word)):
                neighbors = trie.search(i, word)

                for neighbor in neighbors:
                    adj[word].append(neighbor)
                    adj[neighbor].append(word)

        def bfs(beginWord, endWord):
            queue = deque([beginWord])
            visited = {beginWord}
            depth = 0

            while queue:
                n = len(queue)
                depth += 1

                for _ in range(n):
                    cur = queue.popleft()
                    if cur == endWord:
                        return depth

                    for neighbor in adj[cur]:
                        if neighbor not in visited:
                            queue.append(neighbor)
                            visited.add(neighbor)
            return 0
        
        return bfs(beginWord, endWord)
                        


            
        
        