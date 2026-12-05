class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        repeat = 0
        for n in nums:
            repeat = n^repeat
            # this is an XOR property 
        return repeat
     
        