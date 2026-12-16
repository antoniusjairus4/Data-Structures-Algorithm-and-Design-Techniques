class solution:
    def SearchElement (self, nums : list[int], target : int) -> int:
        left = 0
        right = len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] == target:
                return mid
            
            elif nums[mid] > target:
                mid = right - 1

            else:
                mid = left + 1
        
        return left