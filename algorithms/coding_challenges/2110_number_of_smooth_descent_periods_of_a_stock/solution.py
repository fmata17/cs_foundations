# You are given an integer array prices representing the daily price history of a stock,
# where prices[i] is the stock price on the ith day.

# A smooth descent period of a stock consists of one or more contiguous days such that the price on each day
# is lower than the price on the preceding day by exactly 1. The first day of the period is exempted from this rule.

# Return the number of smooth descent periods.

# Input: prices = [3,2,1,4]
# Output: 7
# Explanation: There are 7 smooth descent periods:
# [3], [2], [1], [4], [3,2], [2,1], and [3,2,1]
# Note that a period with one day is a smooth descent period by the definition.

# ----------------------------------------------------------------------------------------------------------------------#

# Key intuition:
# We process the array left to right and count how many smooth descent
# subarrays END at each index i.
#
# - If prices[i] does NOT extend a smooth descent
#   (prices[i-1] - prices[i] != 1),
#   then only one valid subarray ends at i: [prices[i]].
#   So the streak resets to 1.
#
# - If prices[i] DOES extend a smooth descent,
#   then every previous smooth descent ending at i-1 can be extended by prices[i],
#   plus the single-day subarray [prices[i]].
#   This means exactly `streak` new smooth descent subarrays end at index i.
#
# Therefore, we add the current streak to the total at each step.
from typing import List


class Solution:
    def getDescentPeriods(self, prices: List[int]) -> int:
        res = 1
        curr = 1

        for i in range(1, len(prices)):
            if prices[i-1] - prices[i] == 1:
                curr += 1
            else:
                curr = 1
            res += curr

        return res
