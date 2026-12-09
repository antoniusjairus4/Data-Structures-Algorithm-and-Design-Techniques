class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        insert_pos = 0

        for i in range (len(nums)):
            if nums[i] != 0:
                if i != insert_pos:
                    nums[i], nums[insert_pos] = nums[insert_pos], nums[i]
                insert_pos += 1