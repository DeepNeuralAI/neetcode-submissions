class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Define the keys
        groups = defaultdict(list)

        for i in range(len(strs)):
            key = [0] * 26
            for c in strs[i]:
                index = ord(c) - ord('a')
                key[index] += 1
            
            groups[tuple(key)].append(strs[i])
        
        return list(groups.values())

        
