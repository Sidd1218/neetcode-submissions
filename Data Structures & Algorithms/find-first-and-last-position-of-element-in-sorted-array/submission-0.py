class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        first = self.findfirst(nums,target)
        last = self.findlast(nums,target)

        return [first,last]

    
    def findfirst(self ,nums: List[int], target: int):
        left = 0
        right = len(nums) - 1
        res = -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                res = mid
                right = mid - 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return res

    def findlast(self ,nums: List[int], target: int):
        left = 0
        right = len(nums) - 1
        res = -1

        while left <= right:
            mid = (left + right) // 2

            if nums[mid] == target:
                res = mid
                left = mid + 1
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return res


