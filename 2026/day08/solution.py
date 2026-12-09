with open("input", "r") as f:
  data = f.read().strip()

lines = data.split("\n")
seed = lines[0].split(": ")[1]
start = int(lines[1].split(": ")[1])
length = int(lines[2].split(": ")[1])


def solve1():
  s = seed
  idx = 0
  while len(s) < start + length:
    ext = s[idx:2*idx+1]
    s = s + ext[::-1]
    idx += 1

  return s[start-1:start-1+length]


print(f"part one: {solve1()}")

