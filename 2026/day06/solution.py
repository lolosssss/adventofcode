import math
from fractions import Fraction


with open("input", "r") as f:
  data = f.read().strip()

lines = data.split('\n')

def build_graph():
  graph = dict()
  for line in lines:
    l, rs = line.split('-')
    r_list = rs.split(',')
    if l in graph:
      graph[l].extend(r_list)
    else:
      graph[l] = r_list
    for r in r_list:
      if r in graph:
        graph[r].append(l)
      else:
        graph[r] = [l]
  return graph


def build_square():
  graph = build_graph()
  width = int(math.sqrt(len(graph)))

  mat = [['.' for _ in range(width)] for _ in range(width)]
  # find a corner
  sn, snn = '', []
  flags = set()
  for n in graph:
    if len(graph[n]) == 2:
      sn, snn = n, graph[n]
      break

  mat[0][0] = sn
  flags.add(sn)
  mat[0][1] = snn[0]
  flags.add(snn[0])
  mat[1][0] = snn[1]
  flags.add(snn[1])
  row = 2
  cur = snn[0]
  while row < width:
    nl = graph[cur]
    edge = list(filter(lambda item: len(graph[item]) <= 3 and item not in flags, nl))[0]
    mat[0][row] = edge
    flags.add(edge)
    cur = edge
    row += 1
  cur = snn[1]
  col = 2
  while col < width:
    nl = graph[cur]
    edge = list(filter(lambda item: len(graph[item]) <= 3 and item not in flags, nl))[0]
    mat[col][0] = edge
    flags.add(edge)
    cur = edge
    col += 1

  for c in range(1, width):
    for r in range(1, width):
      t = mat[c-1][r]
      l = mat[c][r-1]
      tn = graph[t]
      ln = graph[l]
      common = list(set(tn) & set(ln))
      val = list(filter(lambda item: item not in flags, common))[0]
      mat[c][r] = val
      flags.add(val)

  return mat


mat = build_square()
width = len(mat)

print(f"part one: {mat[width//2][width//2]}")


for c in range(width):
  for r in range(width):
    if mat[c][r] in ['1', '2', '3', '2026']:
      print(f"ID {mat[c][r]}: ({r}, {c})")

def solve_3x3(A, B):
    """用克莱姆法则精确求解 3x3 线性方程组 Ax = B"""
    def det3(m):
        return (
            m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
            - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
        )

    D = det3(A)
    if D == 0:
        raise ValueError("三个锚点共线，无法唯一确定仿射变换")

    res = []
    for col in range(3):
        M = [row[:] for row in A]
        for row in range(3):
            M[row][col] = B[row]
        res.append(Fraction(det3(M), D))
    return res  # 返回 [a, b, t]


def solve_part_two(local_anchors, target_anchors, query_local):
    """
    local_anchors:  [(r1, c1), (r2, c2), (r3, c3)]
    target_anchors: [(X1, Y1), (X2, Y2), (X3, Y3)]
    query_local:    (r, c) 待查询节点的本地坐标
    """
    A = [[r, c, 1] for r, c in local_anchors]
    Bx = [x for x, _ in target_anchors]
    By = [y for _, y in target_anchors]

    a, b, tx = solve_3x3(A, Bx)
    d, e, ty = solve_3x3(A, By)

    r, c = query_local
    X = a * r + b * c + tx
    Y = d * r + e * c + ty
    return (int(X), int(Y)), (a, b, tx, d, e, ty)


# --- 使用你的实际数据测试 ---
local_pos = {
    1: (36, 27),
    2: (7, 9),
    3: (31, 36),
    2026: (13, 10),
}

target_pos = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}

(x, y), coeffs = solve_part_two(
    local_anchors=[local_pos[1], local_pos[2], local_pos[3]],
    target_anchors=[target_pos[1], target_pos[2], target_pos[3]],
    query_local=local_pos[2026],
)

a, b, tx, d, e, ty = coeffs
print(f"变换公式: X = {a}*r + {b}*c + {tx},  Y = {d}*r + {e}*c + {ty}")
print(f"ID 2026 真实坐标: {x},{y}")