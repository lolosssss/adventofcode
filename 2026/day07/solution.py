import re

with open("input", "r") as f:
  data = f.read().strip()


instructions = data.split("\n")
instructions_dict = dict()
coords_dict = dict()
for ins in instructions:
  a, b = re.split(r"\s+(?=is\b)", ins, maxsplit=1)
  instructions_dict[a] = b



def is_at(n, ins):
  match = re.search(r"\bis\s+at\s+([+-]?\d+)\s*,\s*([+-]?\d+)", ins)
  if match:
    x, y = map(int, match.groups())
    coords_dict[n] = (x, y)
    return (x, y)
  return (-1, -1)


def is_from(n, ins):
  match = re.match(r"^is\s+([+-]?\d+)\s*,\s*([+-]?\d+)\s+from\s+(\w+)$", ins)
  if match:
    dx, dy, ref = int(match.group(1)), int(match.group(2)), match.group(3)
    if ref in coords_dict:
      x, y = coords_dict[ref]
      cx, cy = x + dx, y + dy
      coords_dict[n] = (cx, cy)
      return (cx, cy)
    else:
      x, y = parse(ref, instructions_dict[ref])
      cx, cy = x + dx, y + dy
      coords_dict[n] = (cx, cy)
      return (cx, cy)
  return (-1, -1)


def is_between(n, ins):
  match = re.match(r"^is\s+between\s+(\w+)\s+and\s+(\w+)$", ins)
  if match:
    n1, n2 = match.groups()
    x1, y1 = -1, -1
    x2, y2 = -1, -1
    if n1 in coords_dict:
      x1, y1 = coords_dict[n1]
    else:
      x1, y1 = parse(n1, instructions_dict[n1])
    if n2 in coords_dict:
      x2, y2 = coords_dict[n2]
    else:
      x2, y2 = parse(n2, instructions_dict[n2])
    cx, cy = int((x1 + x2) / 2), int((y1 + y2) / 2)
    coords_dict[n] = (cx, cy)
    return (cx, cy)

  return (-1, -1)


def parse(n, ins):
  if n in coords_dict:
    return coords_dict[n]

  if 'at' in ins:
    return is_at(n, ins)
  elif 'from' in ins:
    return is_from(n, ins)
  else:
    return is_between(n, ins)


print(f"part one: {parse("SHOVEL", instructions_dict["SHOVEL"])}")


# HFMTW is between X and CM
# cx, cy = parse("HFMTW", instructions_dict["HFMTW"])
# x1, y1 = parse("CM", instructions_dict("CM"))
# tx, ty = cx * 2 - x1, cy * 2 - y1
# print(f"part two: {tx},{ty}")

