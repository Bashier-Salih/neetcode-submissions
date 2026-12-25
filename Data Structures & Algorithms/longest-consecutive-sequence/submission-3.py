class Solution:
    """
    Understand:
    Input: an array of nums
    Output: an int
    Edge case: if len of nums i szero -> return 0

    Plan:
    longest = 0
    first add every element into a set
    loop through the array:
       if num - 1 is not in set:
        current_longest = 1
            for i in range in len(set):
                if num + i in set:
                    current_longest += 1   
        longest = max(longest, current_longest)  
    return longest
    """
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        num_set = set(nums)
        # for num in nums:
        #     hash_set.add(num)

        # for num in hash_set:
        #     if num - 1 not in hash_set:
        #         current_longest = 1
        #         while (num + current_longest) in hash_set:
        #             current_longest += 1   
        #         longest = max(longest, current_longest)

        for num in num_set:
            if num - 1 not in num_set:
                curr = num
                while curr + 1 in num_set:
                    curr += 1
                longest = max(longest, curr - num + 1)
        
        return longest

        
        