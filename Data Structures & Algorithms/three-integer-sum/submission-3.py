class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        triplets = []
        nums.sort()
        for i in range(len(nums)):
            if i > 0:
                if nums[i] == nums[i - 1]:
                    continue
            fix = nums[i]
            j = i + 1
            k = len(nums) - 1
            while j < k:
                left = nums[j]
                right = nums[k]
                if left + right == -fix:
                    triplets.append([fix, left, right])
                    j += 1
                    k -= 1
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                elif left < -fix - right:
                    j += 1
                else:
                    k -= 1
        return triplets
                        

