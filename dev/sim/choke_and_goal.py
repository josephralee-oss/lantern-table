import sys, json
import effects_alone as E, best as B
info = B.load()
C = [('as printed: leader and two followers', {}),
     ('goal 1 move away, clear of the foes, by round 3', dict(add=dict(goal=3, goal_turns=1))), ('goal 2 moves away, by round 3', dict(add=dict(goal=3, goal_turns=2))), ('goal 2 moves away, by round 2', dict(add=dict(goal=2, goal_turns=2))), ('goal 3 moves away, by round 3', dict(add=dict(goal=3, goal_turns=3))),
     ('six foes, all at once', dict(add=dict(more=[[1, 3]]))), ('six foes, four at a time', dict(add=dict(more=[[1, 3]], cap=4))), ('six foes, three at a time', dict(add=dict(more=[[1, 3]], cap=3))), ('six foes, two at a time', dict(add=dict(more=[[1, 3]], cap=2))),
     ('three foes, three more in round 2', dict(add=dict(more=[[2, 3]]))), ('three foes, three more in round 3', dict(add=dict(more=[[3, 3]])))]
for fi in (0, 1):
    print(B.MAPNAME, 'fight', fi + 1); base = None
    for nm, kw in C:
        r = E.run(fi, notraps=True, **kw); base = base or r
        print(f"  {nm:48s} hp lost {r['hp']:5.1f} ({r['hp'] / base['hp']:.2f})  falls {r['falls']:.2f}  rounds {r['rounds']:.1f}  lost {r['lost']:.0%}  goal missed {r['late']:.0%}  most foes on one hero {r['peak']:.1f}", flush=True)
