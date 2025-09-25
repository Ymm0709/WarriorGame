import sys
from warrior import Warrior

line1 = sys.stdin.readline().split()
M, N, R, K, T = map(int, line1)
life = list(map(int, sys.stdin.readline().split()))
atk = list(map(int, sys.stdin.readline().split()))

names = ["dragon","ninja","iceman","lion","wolf"]
red_order = [2,3,4,1,0]   
blue_order = [3,0,1,2,4]  

def show_time(t):
    return f"{t//60:03d}:{t%60:02d}"

def born(side, idx, n):
    if side == "red":
        t = red_order[idx % 5]
    else:
        t = blue_order[idx % 5]
    w = Warrior(names[t], idx+1, life[t], atk[t], side)
    return w

rid, bid = 0, 0
reds, blues = [], []

time = 0
while time <= T:
    m = time % 60

    if m == 0:
        rid += 1
        r = born("red", rid-1, N)
        reds.append(r)
        print(f"{show_time(time)} red {r.kind} {r.id} born")

        bid += 1
        b = born("blue", bid-1, N)
        blues.append(b)
        print(f"{show_time(time)} blue {b.kind} {b.id} born")

    if m == 10:
        for r in reds:
            r.move(N)
            if r.city == N+1:
                print(f"{show_time(time)} red {r.kind} {r.id} reached blue headquarter with {r.life} elements and force {r.atk}")
            else:
                print(f"{show_time(time)} red {r.kind} {r.id} marched to city {r.city} with {r.life} elements and force {r.atk}")
        for b in blues:
            b.move(N)
            if b.city == 0:
                print(f"{show_time(time)} blue {b.kind} {b.id} reached red headquarter with {b.life} elements and force {b.atk}")
            else:
                print(f"{show_time(time)} blue {b.kind} {b.id} marched to city {b.city} with {b.life} elements and force {b.atk}")

    if m == 20:
        for i in range(1, N+1):
            print(f"{show_time(time)} city {i} produced 10 elements")

    if m == 30:
        for r in reds:
            if 1 <= r.city <= N:
                print(f"{show_time(time)} red {r.kind} {r.id} collected elements in city {r.city}")
        for b in blues:
            if 1 <= b.city <= N:
                print(f"{show_time(time)} blue {b.kind} {b.id} collected elements in city {b.city}")

    if m == 50:
        print(f"{show_time(time)} red headquarter has {M} elements")
        print(f"{show_time(time)} blue headquarter has {M} elements")

    time += 1
