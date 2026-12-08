# [A]: When pressed, appends A to the displayed value. (If the displayed value
#      was 0, it is replaced with A instead.) So, if the screen currently
#      shows 0, pushing [3] once would change the value to 3, and pushing it a
#      second time would change the value to 33.
# [*A]: When pressed, multiplies the displayed value by A. If the screen
#       currently shows 0, pushing [*11] once would leave the value as 0; if
#       the screen currently shows 123, pushing [*11] would change the value
#       to 1353.
# [/A]: When pressed, divides the displayed value by A, rounded down. If the 
#       screen currently shows 118, pushing [/7] would change the value to 16;
#       pushing [/7] again would change the value to 2.
# [A->B]: When pressed, replaces all instances of A in the displayed value with
#         B. If the screen currently shows 101, pushing [1->8] would change the
#         value to 808. If the screen currently shows 0, pushing [0->8] would
#         change the value to 8.
# [oct]: When pressed, replaces the displayed value with the digits of its
#        octal representation. If the screen currently shows 123, pushing [oct]
#        would change the value to 173; pushing [oct] a second time would
#        change the value to 255.
# [bksp]: When pressed, removes the rightmost digit of the displayed value. (If
#         the displayed value only had one digit, the value becomes 0 instead.)
#         If the screen currently shows 26, pushing [bksp] would change the
#         value to 2; pushing [bksp] a second time would change the value to 0,
#         and pushing [bksp] again would leave the value as 0.



with open("input", "r") as f:
  data = f.read().strip()


buttons = [btn[1:-1] for btn in data.split(' ')]
size = len(buttons)

def check(btns):
  v = '0'
  for btn in btns:
    if btn == 'oct':
      v = f"{int(v):o}"
    elif btn == 'bksp':
      v = v[:-1] if len(v) > 1 else '0'
    elif '->' in btn:
      old, new = btn.split('->')
      v = v.replace(old, new)
    elif btn.startswith('*'):
      mul = int(btn[1])
      v = str(int(v) * mul)
    elif btn.startswith('/'):
      div = int(btn[1])
      v = str(int(v) // div)
    else:
      v = btn if v == '0' else v + btn

  return int(v)


def dfs(btns, idx, ss):
  res = check(btns)
  ss.add(res)
  # print(f"btns: {btns}, idx: {idx}, res: {res}")
  if len(btns) == 3 or idx >= size:
    return
  for i in range(size):
    btns.append(buttons[i])
    dfs(btns, i, ss)
    btns.pop()
  return


def solve1():
  sum = 0
  ss = set()

  dfs([], 0, ss)
  for v in ss:
    sum += v
  return sum


print(f"part one: {solve1()}")


def cal(v, btn):
  vs = str(v)
  if btn == 'oct':
    vs = f"{int(vs):o}"
  elif btn == 'bksp':
    vs = vs[:-1] if len(vs) > 1 else '0'
  elif '->' in btn:
    old, new = btn.split('->')
    vs = vs.replace(old, new)
  elif btn.startswith('*'):
    mul = int(btn[1])
    vs = str(v * mul)
  elif btn.startswith('/'):
    div = int(btn[1])
    vs = str(int(v) // div)
  else:
    vs = btn if v == 0 else str(v) + btn
  if len(vs) > 4:
    return v
  else:
    return int(vs)


def bfs(debug=False):
  vset = set()

  cvs = [0]
  while len(cvs) > 0:
    cv = cvs.pop(-1)
    if debug:
      print(f"cv: {cv}")
    for btn in buttons:
      nv = cal(cv, btn)
      if debug:
        print(f"nv: {nv}, exists: {nv in vset}")
      if nv not in vset:
        vset.add(nv)
        cvs.append(nv)

  return vset


def solve2():
  sum = 0
  vs = bfs()
  for v in vs:
    sum += v
  return sum


print(f"part two: {solve2()}")

