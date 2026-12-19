class Solution:
    """
    Understand:
    Input: an array of nums
    Output: an array of the products
    Edge Case: 

    Plan:
    create a result array
    loop through the array:
    and multiply everything together

    loop again and divide by nums[i] and store in result
    """
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        prefix = []
        postfix = [0 for _ in range(len(nums))]
        multiplier = 1
        for num in nums:
            multiplier *= num
            prefix.append(multiplier)
        
        multiplier = 1
        for i in range(len(nums) - 1, -1, -1):
            multiplier *= nums[i]
            postfix[i] = multiplier
        
        for i in range(len(nums)):
            prefixNum = 1
            postfixNum = 1

            if i != 0 :
                prefixNum = prefix[i - 1]
            if i != (len(nums) - 1):
                postfixNum = postfix[i + 1]
            
            result.append(prefixNum * postfixNum)
        return result