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
        multiplier = 1
        zero_count = 0
        for num in nums:
            if num == 0:
                zero_count += 1
            else: 
                multiplier *= num
        
        for num in nums:
            if num != 0 and zero_count == 0:
                result.append(multiplier // num)
            elif num == 0 and zero_count == 1:
                result.append(multiplier)
            else:
                result.append(0)
        
        return result