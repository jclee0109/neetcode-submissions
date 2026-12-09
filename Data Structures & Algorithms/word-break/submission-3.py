from functools import cache

class TrieNode:
    def __init__(self):
        self.child = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
        self.root.is_end = True
    
    def insert(self, word):
        node = self.root
        for c in word:
            if c not in node.child:
                node.child[c] = TrieNode()
            node = node.child[c]
        
        node.is_end = True

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        trie = Trie()
        
        for word in wordDict:
            trie.insert(word)
        
        @cache
        def find_word(start:int) -> bool:
            node = trie.root
            idx = start
            while idx < len(s):
                c = s[idx]
                if c not in node.child:
                    return False
                
                node = node.child[c]
                if node.is_end: # dict에 있는거 찾음
                    if len(node.child) > 0:
                        if find_word(idx+1):
                            return True
                        else:
                            idx+=1
                            continue
                    else:
                        return find_word(idx+1)         
                idx += 1
            return node.is_end

        
        return find_word(0)
