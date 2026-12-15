class Solution:
  def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
    rows, cols = len(land), len(land[0])
    result = []
    for r in range(rows):
      for c in range(cols):
        if land[r][c] == 0:
          continue
        if (r > 0 and land[r - 1][c] == 1) or (c > 0 and land[r][c - 1] == 1):
          continue
        bottom_r, bottom_c = r, c
        while bottom_r + 1 < rows and land[bottom_r + 1][c] == 1:
          bottom_r += 1
        while bottom_c + 1 < cols and land[r][bottom_c + 1] == 1:
          bottom_c += 1
        result.append([r, c, bottom_r, bottom_c])
    return result
