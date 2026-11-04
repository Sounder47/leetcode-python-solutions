class Solution:
    def minOperations(self, nums, x, k):
        n = len(nums)
        INF = float('inf')

        values = sorted(set(nums))
        m = len(values)

        rank = {v: i + 1 for i, v in enumerate(values)}

        count_tree = [0] * (m + 1)
        sum_tree = [0] * (m + 1)

        def update(tree, i, val):
            while i <= m:
                tree[i] += val
                i += i & -i

        def query(tree, i):
            result = 0
            while i > 0:
                result += tree[i]
                i -= i & -i
            return result

        def find_kth(kth):
            idx = 0
            bit = 1 << (m.bit_length() - 1)

            while bit:
                nxt = idx + bit

                if nxt <= m and count_tree[nxt] < kth:
                    idx = nxt
                    kth -= count_tree[nxt]

                bit >>= 1

            return idx + 1

        total_sum = 0

        for i in range(x):
            v = nums[i]
            r = rank[v]

            update(count_tree, r, 1)
            update(sum_tree, r, v)
            total_sum += v

        costs = []

        for start in range(n - x + 1):

            if start > 0:
                old = nums[start - 1]
                new = nums[start + x - 1]

                update(count_tree, rank[old], -1)
                update(sum_tree, rank[old], -old)

                update(count_tree, rank[new], 1)
                update(sum_tree, rank[new], new)

                total_sum += new - old

            mid = find_kth((x + 1) // 2)
            median = values[mid - 1]

            left_count = query(count_tree, mid)
            left_sum = query(sum_tree, mid)

            cost = (
                median * left_count - left_sum
                + total_sum - left_sum
                - median * (x - left_count)
            )

            costs.append(cost)

        prev = [0] * (n + 1)

        for _ in range(k):
            curr = [INF] * (n + 1)

            for i in range(1, n + 1):
                curr[i] = curr[i - 1]

                if i >= x:
                    pick = prev[i - x] + costs[i - x]
                    curr[i] = min(curr[i], pick)

            prev = curr

        return prev[n]
