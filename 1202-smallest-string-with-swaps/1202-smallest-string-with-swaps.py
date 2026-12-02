from collections import defaultdict
from typing import List


class Solution:

  def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
    n = len(s)
    parent = list(range(n))

    def find(x: int) -> int:
      if parent[x] != x:
        parent[x] = find(parent[x])  # Path compression
      return parent[x]

    def union(x: int, y: int) -> None:
      rootX, rootY = find(x), find(y)
      if rootX != rootY:
        parent[rootX] = rootY

    # 1. Group connected indices
    for u, v in pairs:
      union(u, v)

    # 2. Collect indices and characters for each connected component
    comp_indices = defaultdict(list)
    comp_chars = defaultdict(list)

    for i in range(n):
      root = find(i)
      comp_indices[root].append(i)
      comp_chars[root].append(s[i])

    # 3. Sort characters in each component and place them back
    res = list(s)
    for root in comp_indices:
      indices = comp_indices[root]  # Already in ascending order
      chars = sorted(comp_chars[root])
      for idx, ch in zip(indices, chars):
        res[idx] = ch

    return "".join(res)
