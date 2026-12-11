class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        if not strs:
            return [[]]

        res = defaultdict(list)

        for s in strs:
            # res["".join(sorted(s))].append(s)
            res[tuple(sorted(s))].append(s)
            # sorted(s) returns list which is mutable, not hashable so cant use as dict key.
            # so we make it tuple which is hashable.
        
        return list(res.values())