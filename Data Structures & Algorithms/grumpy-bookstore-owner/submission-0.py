class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        customers_sat = 0
        l = 0
        max_window = 0
        curr_window = 0
        for r in range(len(grumpy)):
            if grumpy[r] == 1:
                curr_window += customers[r]
            else:
                customers_sat += customers[r]
            while r - l + 1 > minutes:
                if grumpy[l] == 1:
                    curr_window -= customers[l]
                l += 1
            max_window = max(max_window, curr_window)
        return customers_sat + max_window
            
            