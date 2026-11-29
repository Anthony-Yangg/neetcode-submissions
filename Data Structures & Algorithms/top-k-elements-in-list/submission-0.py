class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        sorted_d = []
        for num in nums:
            if num not in d:
                d[num] = 0
            d[num] += 1
        sorted_d = sorted(d.items(), key=lambda x: x[1], reverse=True)
        output = []
        for i in range(k):
            output.append(sorted_d[i][0])
        return output
