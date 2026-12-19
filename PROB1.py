class Solution:
    def separateDigits(self, nums: list[int]) -> list[int]:
        result=[]
        for n in nums:
            digits=[]
            while n>0:
                n==n//10 #THIS WOULD 13%10=3 IN THE LIBRARY
                print(digits)
                n=n//10  #n would be 3 so 3//10 is 0
                print(n)
                #n direcly start with 0 which is why the while loop fails


            return result
                
        
