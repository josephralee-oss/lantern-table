"""Hero level 2: every pick flag run once against the same party without it (table habits, whole mission, paired seeds). LEVEL=2 MAP=dragon|thornwick N=.. python3 l2_flags.py"""
import os, sys, json
os.environ.setdefault('LEVEL', '2')
import best as B
N = int(os.environ.get('N', 600))
PICKS = dict(Hilda='hardy cleave shieldwall battlecry hammerblow secondbreath watchful taunt thrower'.split(), Brannoc='dirtytrick vanish ambusher knifethrower slippery lucky poisoner fleet'.split(),
             Pip='extraslot mending shieldfaith hardy blessedstrikes freebless sanctuary fleet radiant'.split(), Sereth='extraslot empowered potent recovery burn blink hardy warding'.split(),
             Tamsin='hardy steadyaim pinning ambusher fleet lucky markmaster watchful goodberry'.split(), Corin='extraslot inspiring mockingwit songofrest fleet hardy lucky'.split())
if __name__ == '__main__':
    print(B.load(step=2)); out = []
    for party in (['Hilda', 'Pip', 'Tamsin', 'Sereth'], ['Hilda', 'Pip', 'Brannoc', 'Corin']):
        base = B.run(party, {}, N, 'table'); print('+'.join(party), f"no picks: falls {base['drops']:.2f}, hit points lost {base['hp']:.1f}, lost {base['lost']:.0%}")
        for h in party:
            for f in PICKS[h]:
                r = B.run(party, {h: [f]}, N, 'table'); used = {k: round(v / N, 2) for k, v in r['log'].items() if any(w in k.lower() for w in (f[:5], 'surge', 'spark', 'faerie', 'cry', 'taunt', 'wall', 'cleave', 'berry', 'vanish', 'poison', 'steady', 'blink', 'sanct', 'faith', 'dirty'))}
                print(f"   {h:8s} {f:14s} falls {r['drops'] - base['drops']:+.2f}  hit points lost {r['hp'] - base['hp']:+5.1f}   used: {used}", flush=True)
                out.append(dict(party=party, hero=h, pick=f, falls=r['drops'], hp=r['hp'], base_falls=base['drops'], base_hp=base['hp']))
    json.dump(out, open(os.path.join('..', 'tests', 'variables', f'l2-flags-{B.MAPNAME}.json'), 'w'), indent=1)
