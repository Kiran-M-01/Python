class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for s in strs:
            grp = [0] * 26

            for i in s:
                grp[ord('a')-ord(i)] += 1

            res[tuple(grp)].append(s)

        return list(res.values())
            