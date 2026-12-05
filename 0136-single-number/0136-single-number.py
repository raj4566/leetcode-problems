class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        repeat = 0
        for n in nums:
            repeat = n^repeat
        return repeat
     
        