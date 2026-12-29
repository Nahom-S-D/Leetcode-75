class Solution(object):
    def findMaxAverage(self, nums, k):
        total = sum(nums[:k])
        maximum = total
        for i in range(k, len(nums)):
            total += nums[i] - nums[i-k]
            maximum = max(maximum, total)
        return maximum / float(k)
        
