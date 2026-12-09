class Solution:
    def findMaxAverage(self, nums : list [nums], k : int) -> float

    curr = sum(nums[:k])
    max = curr

    for i in range (k, len(sums)):
        curr = nums[i] - nums[i - k]

        if(curr > max):
            max = curr
        
    return max / k