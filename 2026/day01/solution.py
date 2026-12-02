with open("input", "r") as f:
  data = f.read().strip()

nums = list(map(lambda v: int(v), data.split("\n")))

def solve1(reverse=True):
  d = dict()
  for num in nums:
    if num in d:
      d[num] += 1
    else:
      d[num] = 1
  top_3 = [x for x, _ in sorted(d.items(), key=lambda i: i[1], reverse=reverse)[:3]]
  return top_3[0] * top_3[1] * top_3[2]

print(f"part one: {solve1(True)}")
print(f"part two: {solve1(False)}")

