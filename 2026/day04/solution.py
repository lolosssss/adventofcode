with open("input", "r") as f:
  data = f.read().strip()


barcodes = [item for item in data.split('\n')]


def check(bc):
  l = len(bc)
  for i in range(1, l):
    ss = [set() for _ in range(i)]
    for idx, c in enumerate(bc):
      if c != '?':
        ss[idx%i].add(c)
    valid = True
    # print(ss)
    for s in ss:
      # print(f"s: {s}, len: {len(s)}")
      if len(s) > 1:
        valid = False
    if valid == True:
      return i
  return l


def solve1(bcs):
  sum = 0
  for bc in bcs:
    sum += check(bc)
  return sum


print(f"part one: {solve1(barcodes)}")


def solve2(bcs):
  return check(bcs)


print(f"part two: {solve2("".join(barcodes))}")
