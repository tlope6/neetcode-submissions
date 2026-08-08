class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group_hash = {}
        

        for s in strs :
            key = ''.join(sorted(s))

            if key not in group_hash:
                group_hash[key] = []

            group_hash[key].append(s)
        return list(group_hash.values())