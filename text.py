def moveZeroes(nums):
    insert_pos = 0  # position to place next non-zero

    # Move non-zero elements forward
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[insert_pos] = nums[i]
            insert_pos += 1

    # Fill remaining positions with zeros
    for i in range(insert_pos, len(nums)):
        nums[i] = 0


# Example usage
nums = list(map(int,input().split()))
moveZeroes(nums)
print(nums)
