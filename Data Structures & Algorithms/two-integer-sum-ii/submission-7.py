class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        k = len(numbers)-1
        for i in range(len(numbers)):
            for j in range(len(numbers)):
                if (numbers[i] + numbers[k]) > target:
                    k -= 1
                elif numbers[i] + numbers[k] == target:
                    return [i+1, k+1]
                else:
                    break
            
