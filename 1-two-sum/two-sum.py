class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashmap={}
        for i in range(len(nums)):
            hint=target-nums[i]
            if hint in hashmap:
                return [i,hashmap[hint]]
            elif nums[i] not in  hashmap:
                hashmap[nums[i]]=i
            
        