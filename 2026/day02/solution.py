with open("input", "r") as f:
  data = f.read().strip()


pattern = 'roygbv'
instructions = [x for x in data]


def solve1(instructions):
  res = 0
  pos = 0
  for ins in instructions:
    idx = pattern.index(ins)
    step = 0
    if idx <= pos:
      step = idx + 6 - pos
    else:
      step = idx - pos
    pos = idx
    res += step
  return res


print(f"part one: {solve1(instructions)}")


def solve2():
  order = 'rvbgyo'
  order_instructions = sorted(instructions, key=lambda i: order.index(i))
  return solve1(order_instructions)


print(f"part two: {solve2()}")