class Solution:
    def fib(self, n: int) -> int:
        if n <= 1:
            return n 
        first , second = 0,1
        for i in range(2, n+1):
            sum = first + second 
            first = second  
            second = sum 
        return second  

        
            
