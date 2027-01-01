import csv, json
V = {1:'First spell',2:'First strike',3:'Foe asleep',4:'Snare laid',5:'Hide first',6:'Choose your ground',7:'Ambush by foes',8:'More than one way in',9:"Lantern's blessing",
10:'Cover',11:'Height',12:'Hiding squares',13:'Difficult ground',14:'Walls and choke points',15:'Things to push or topple',16:'Water, pits and drops',17:'Light and dark',18:'Standing hazard on a square',19:'Things to use',20:"Trap on the fight's own squares",
21:'Pack hunter',22:'Ranged followers',23:'Foe that runs, or runs for help',24:'Special moves',25:'Weakness, resistance or immunity',26:'Boss on four squares',27:'Foes that heal or come back',
28:'Timed challenge',29:'Waves',30:'Summons',31:'Someone to protect',32:'Foes spread over the area',33:'Reinforcements on an alarm',34:'The fight changes part way',35:'Wear on the way in'}
L1 = {1,2,3,4,5,6,7,8,10,11,12,13,14,16,19,20,21,22,26,28,35}
P = {}
def p(a, b, m, why, tested=''):
    a, b = sorted((a, b)); assert (a, b) not in P, (a, b); P[(a, b)] = (m, why, tested)
X, O, A, B = "Can't both be true", 'Overlap', 'Amplify', 'Bundle'
# the sleeping-foe bundle
for o, w in ((1,'a sleeping foe is what allows the free spell'),(2,'a sleeping foe is what allows the free strike'),(4,'a snare can only be laid beside a foe that has not noticed'),(5,'a sleeping foe lets anyone hide'),(6,'a sleeping foe lets the party stand where it likes')):
    p(3, o, B, w + ': one package, one figure', 'Simulator: asleep 0.9; with spell and strike 0.71 to 0.80' if o in (1, 2) else '')
# ambush against the party's own openers
for o in (2, 3, 4, 5, 6): p(7, o, X, 'Either the foes surprise the party or the party gets set first')
p(1, 7, O, 'The Dragon road gives the free spell for spotting the ambush: the spell is the ambush partly cancelled')
p(1, 2, 'Independent', 'Joe has ruled one or the other anyway', 'Simulator: multiplied in all four cases')
p(2, 5, O, 'Hiding first pays off on the first attack, which is the first strike: same opening action, same Stealth check')
p(4, 6, A, 'Choosing where to stand decides whether the foe walks over the snare')
# ways in
for o, w in ((1,'the free spell'),(2,'the free strike'),(5,'hiding'),(6,'the starting squares'),(7,'walking round the ambush'),(14,'getting round the choke point'),(20,'missing the trap, which sits on one way only'),(28,'the distance to the goal'),(35,'which traps are met')):
    p(8, o, O, 'A second way in is worth only what it unlocks (' + w + '): count that, not the way in')
# choose ground with terrain and goals
for o, w in ((10,'cover'),(11,'high ground'),(14,'the choke point')): p(6, o, A, 'The party starts on ' + w + ' instead of having to reach it')
p(6, 20, O, 'The party starts past the trap'); p(6, 22, A, 'The party starts close to the shooters, or out of their sight'); p(6, 28, A, 'The party starts next to the goal'); p(6, 31, A, 'The party starts beside the one it must protect')
# hiding
p(5, 12, B, 'Hide first needs a hiding square: one thing'); p(5, 17, A, 'Dark makes hiding easier'); p(12, 17, A, 'Dark makes every hiding square better'); p(10, 12, O, 'The same boulder or hedge gives both'); p(5, 10, O, 'The thing hidden behind is usually the cover')
# ambush with foe traits and extras
p(7, 21, A, 'The pack is beside its target before the party can form up'); p(7, 22, A, 'A free volley before anyone can close'); p(7, 28, A, 'The party loses time it needs for the goal'); p(7, 31, A, 'The one to protect is hit before the party is set'); p(7, 32, X, 'Foes spread over the area are not lying in wait together'); p(7, 20, A, 'A surprised party is pushed onto the trap')
# terrain with terrain
p(10, 13, A, 'Cover that is also slow to reach (long grass) protects whoever sits in it twice over'); p(10, 14, O, 'The same wall or pillar blocks sight and gives cover'); p(10, 17, O, 'Both make ranged attacks worse: the second adds little'); p(11, 13, A, 'Slow ground under a raised square makes it harder to take'); p(11, 15, A, 'Things can be toppled from height'); p(11, 16, A, 'A shove off a height, or into a pit, does more')
p(13, 14, A, 'Slow ground in a choke point holds everyone in it longer'); p(13, 18, A, 'Slow ground on a hazard means more turns in it'); p(14, 15, A, 'Something toppled in a choke point blocks it'); p(14, 16, A, 'A pit in a choke point cannot be walked round'); p(14, 18, A, 'A hazard in a choke point cannot be walked round'); p(14, 20, A, 'A trap in a choke point cannot be walked round (the tripwire at the ladder foot)')
p(15, 16, A, 'Pushing is worth more with a pit to push into'); p(15, 18, A, 'Pushing or toppling is worth more with a hazard to push into'); p(15, 19, O, 'Both spend a hero action on the scenery instead of an attack'); p(16, 17, A, 'Pits are harder to avoid in the dark'); p(17, 20, A, 'Traps are harder to spot in the dark'); p(17, 35, A, 'Traps on the way are harder to spot in the dark')
# terrain with foe traits
p(10, 22, A, 'Cover only matters against ranged attacks, and shooters in cover keep shooting'); p(11, 22, A, 'Shooters on high ground get the bonus every round'); p(13, 22, A, 'Slow ground keeps the party from closing on the shooters'); p(14, 22, O, 'Walls cut the shooters’ lines of sight'); p(16, 22, A, 'Water or a pit between the party and the shooters (the Pirates’ pond)'); p(17, 22, O, 'Dark makes the shooters miss too')
p(13, 21, O, 'Slow ground stops the pack surrounding a hero (unless the pack ignores it, as the Pirates do: then Amplify)'); p(14, 21, O, 'A choke point stops the pack surrounding a hero'); p(14, 26, O, 'A boss on four squares cannot get through a narrow gap'); p(13, 23, A, 'A fleeing foe is harder to catch over slow ground'); p(18, 25, A, 'A fire hazard with a foe that shrugs off fire, or is hurt more by it'); p(17, 25, A, 'A foe afraid of light in a dark place (the Crowfoot swarm)'); p(19, 25, A, 'The thing to use is often the way to hit the weakness')
p(16, 24, A, 'A special move that shoves is worth more beside a pit'); p(18, 24, A, 'A special move that shoves is worth more beside a hazard')
# terrain with extras
p(13, 28, A, 'Slow ground between the party and the goal eats the timer'); p(14, 28, A, 'A choke point between the party and the goal eats the timer'); p(16, 28, A, 'A pit between the party and the goal eats the timer (the Dragon vault)'); p(18, 28, A, 'A hazard on the route to the goal')
p(13, 31, A, 'Slow to reach the one to protect'); p(18, 31, A, 'The one to protect can be caught in the hazard'); p(13, 32, A, 'More walking between groups, all of it slow')
for o, w in ((29,'waves'),(30,'summoned foes'),(33,'reinforcements')): p(14, o, O, 'A held doorway takes most of the sting out of ' + w)
p(14, 31, O, 'Holding a doorway protects whoever is behind it')
p(19, 28, O, 'The goal usually is a thing to use: both ask for an action instead of an attack'); p(19, 29, A, 'A lever or gate that stops the waves'); p(19, 33, A, 'A door to bar against reinforcements'); p(19, 34, O, 'Using the thing is often what changes the fight (the Mill’s proof)')
p(20, 28, O, 'The hero who runs for the goal is the one who meets the trap', 'Simulator, Dragon vault: 1.50 and 1.55 alone, 1.46 together'); p(20, 35, O, 'The same trap: count it once, as wear if sprung before the fight')
for o in (13, 16, 18): p(34, o, O, 'A fight that changes usually does it by adding this (flood, fire, collapse): count it as that')
# foe traits with numbers of foes
for o, w in ((29,'wave'),(30,'summons'),(33,'reinforcement')): p(21, o, A, 'Every extra body from a ' + w + ' raises the pack bonus')
p(21, 27, A, 'A pack member that gets back up restores the pack bonus'); p(21, 31, A, 'The whole pack on the one to protect'); p(21, 32, O, 'A pack spread out cannot mass'); p(21, 23, A, 'The one that runs brings the pack back bigger')
p(22, 28, A, 'They shoot the hero running for the goal'); p(22, 31, A, 'They shoot the one to protect over the heroes’ heads'); p(22, 32, A, 'Spread shooters cannot all be closed on')
p(23, 33, B, 'Running for help is how the alarm is raised: one thing'); p(23, 29, O, 'The help fetched is a wave'); p(23, 32, A, 'Nearby groups are there to fetch')
p(24, 30, O, 'Summoning is a special move: count once'); p(24, 31, A, 'An area move catches the one to protect'); p(25, 27, B, 'A foe that comes back unless hit with its weakness (a troll and fire): one thing')
p(26, 27, A, 'A big pool of hit points that also heals'); p(26, 29, A, 'The boss keeps its full attacks while the waves take the party’s'); p(26, 30, A, 'The boss keeps its full attacks while the summoned foes take the party’s')
# extras with extras
p(27, 28, A, 'A longer fight against the same timer'); p(27, 29, A, 'Foes not staying down when the next wave lands')
p(28, 29, O, 'Holding out for so many waves is a timer'); p(28, 30, A, 'Summoned foes block the way to the goal'); p(28, 31, A, 'Two jobs pulling heroes two ways'); p(28, 32, A, 'The goal is far off, past several groups'); p(28, 33, A, 'Reinforcements arrive between the party and the goal'); p(28, 34, O, 'A collapse or flood is itself a timer')
p(29, 30, O, 'Both are more foes part way through'); p(29, 33, O, 'Both are more foes part way through'); p(30, 33, O, 'Both are more foes part way through'); p(32, 33, O, 'Spread groups joining in is reinforcement'); p(29, 32, O, 'Spread groups arriving in turn are waves'); p(29, 34, O, 'A new wave is the fight changing'); p(33, 34, O, 'Reinforcements are the fight changing')
p(29, 31, A, 'Each wave lands on the one to protect (the Siege)'); p(30, 31, A, 'Summoned foes appear beside the one to protect'); p(31, 32, A, 'Foes can come at the one to protect from every side'); p(31, 33, A, 'Reinforcements arrive behind the line'); p(31, 34, A, 'The change (fire, flood) reaches the one to protect')
p(9, 35, O, 'The blessing’s spare hit points soak up the trap damage: nearly a straight swap')
# tested independent
for a, w in ((1,'first spell'),(2,'first strike'),(7,'ambush')):
    for t in (11, 13): p(a, t, 'Independent', '', 'Simulator, Mill first fight: together within 2 to 4 points of the two alone')
rows = []
for a in V:
    for b in V:
        if a < b:
            m, why, t = P.get((a, b), ('Independent', '', ''))
            rows.append(dict(a=a, A=V[a], b=b, B=V[b], mark=m, why=why, basis=('Tested: ' + t) if t else 'Judgement', l1='Yes' if a in L1 and b in L1 else 'No'))
json.dump(dict(V=V, rows=rows, L1=sorted(L1)), open('grid.json', 'w'))
from collections import Counter
print(len(rows), Counter(r['mark'] for r in rows)); print('both on hero level 1:', Counter(r['mark'] for r in rows if r['l1'] == 'Yes'))
ab = {X: 'X', O: 'O', A: 'A', B: 'B', 'Independent': '.'}
print('per variable, pairs that are not independent:')
for v in V: print(f"{v:2d} {V[v]:34s}", sum(1 for r in rows if v in (r['a'], r['b']) and r['mark'] != 'Independent'))
with open('grid.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow([''] + [f'{v}' for v in V])
    for a in V: w.writerow([f'{a} {V[a]}'] + ['-' if a == b else ab[P.get(tuple(sorted((a, b))), ('Independent',))[0]] for b in V])
