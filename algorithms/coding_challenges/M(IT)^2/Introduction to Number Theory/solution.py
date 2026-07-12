# input:
# T (number of testcases)
# n (size of nums array)
# nums (integers array)

# 3
# 36 2 12 -> 6

# 36

def findX(n, nums):
    """
    Determine if there is an X such that:
        X is either a multiple or divisor of every nums[i]
        there exists at least one i such that X is a multiple of nums[i]
        there exists at least one i such that X is a divisor of nums[i]
    otherwise:
    return -1
    """
    found_divisor = False
    found_multiple = False

    # for n in nums:

