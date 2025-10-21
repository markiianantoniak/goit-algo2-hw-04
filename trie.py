class Trie:
    def __init__(self):
        self.root = {}
        self.value = None

    def put(self, key, val):
        node = self.root
        for ch in key:
            if ch not in node:
                node[ch] = {}
            node = node[ch]
        node['#'] = val

    def keys(self):
        result = []
        def dfs(node, prefix):
            for ch, nxt in node.items():
                if ch == '#':
                    result.append(prefix)
                else:
                    dfs(nxt, prefix + ch)
        dfs(self.root, "")
        return result