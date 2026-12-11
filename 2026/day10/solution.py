with open("input", "r") as f:
  data = f.read().strip()


mazes = [[list(l) for l in m.split("\n")] for m in data.split("\n\n")]


moves = [(0, +1), (+1, 0), (0, -1), (-1, 0)]


def bfs(maze, sc, sr):
  flags = [[False for r in row] for row in maze]
  flags[sc][sr] = True
  locs = [(sc, sr, 0)]
  while len(locs) > 0:
    cc, cr, step = locs.pop(-1)
    for move in moves:
      nc, nr = cc + move[0], cr + move[1]
      if maze[nc][nr] == 'S':
        return step + 1
      if flags[nc][nr] == False and maze[nc][nr] != '#':
        flags[nc][nr] = True
        locs.append((nc, nr, step + 1))
  return -1


def solve1():
  res = 1
  for maze in mazes:
    sum = 0
    for r in range(len(maze[0])):
      if maze[1][r] == '@':
        sum += bfs(maze, 1, r)

    res *= sum

  return res


print(f"part one: {solve1()}")
