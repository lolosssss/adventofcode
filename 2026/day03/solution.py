with open("input", "r") as f:
  data = f.read().strip()


mat = [list(row) for row in data.split('\n')]
col = len(mat)
row = len(mat[0])


def has_square(c, r, l):
  return mat[c][r] == '#' and mat[c][r+l] == '#' and mat[c+l][r] == '#' and mat[c+l][r+l] == '#'


def solve1():
  sum = 0
  for c in range(col):
    for r in range(row):
      if mat[c][r] == '.':
        continue
      for l in range(1, col - c):
        if l >= row - r:
          continue
        if has_square(c, r, l):
          sum += 1
  return sum


print(f"part one: {solve1()}")


def check_vector(c1, r1, c2, r2):
  dc, dr = c2 - c1, r2 - r1
  c3, r3 = c1 + dr, r1 - dc
  c4, r4 = c2 + dr, r2 - dc
  if c3 not in range(col) or r3 not in range(row) or c4 not in range(col) or r4 not in range(row):
    return False
  if mat[c1][r1] == '#' and mat[c2][r2] == '#' and mat[c3][r3] == '#' and mat[c4][r4] == '#':
    # print(f"p1({c1}, {r1}), p2({c2}, {r2}), p3({c3}, {r3}), p4({c4}, {r4})")
    return True
  return False


def solve2():
  sum = 0
  for c in range(col):
    for r in range(row):
      if mat[c][r] == '.':
        continue
      # bottom-left, includes bottom, excludes left
      for cc in range(c + 1, col):
        for rr in range(r + 1):
          if mat[cc][rr] == '.':
            continue
          if check_vector(c, r, cc, rr):
            sum += 1
  return sum


print(f"part two: {solve2()}")
