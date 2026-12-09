import math

with open("input", "r") as f:
  data = f.read().strip()

lines = data.split("\n")
seed = lines[0].split(": ")[1]
start = int(lines[1].split(": ")[1])
length = int(lines[2].split(": ")[1])
size = len(seed)


def solve1():
  s = seed
  idx = 0
  while len(s) < start + length:
    ext = s[idx:2*idx+1]
    s = s + ext[::-1]
    idx += 1

  return s[start-1:start-1+length]


print(f"part one: {solve1()}")


def get_char(p):
  while p > size:
    # 解 n(n+1)/2 >= p-size
    d = p - size
    n = (math.isqrt(1 + 8 * d) - 1) // 2
    if n * (n + 1) // 2 < d:
      n += 1
    prev_len = size + (n - 1) * n // 2
    j = p - prev_len - 1
    p = 2 * n - 1 - j
  return seed[p-1]

start += 100000000000000

print(f"part two: {"".join(get_char(start + i) for i in range(length))}")

