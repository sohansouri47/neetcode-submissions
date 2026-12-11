class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)

        while l <= r:
            test_weights = (l + r) // 2

            cur_days = 1
            cur_weight = 0

            for w in weights:
                if cur_weight + w > test_weights:
                    cur_days += 1
                    cur_weight = 0

                cur_weight += w

            if cur_days > days:
                l = test_weights + 1
            else:
                r = test_weights - 1

        return l