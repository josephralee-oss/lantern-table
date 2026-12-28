# Lantern Table: setup screens (HTML)

**When this page is used:** only in a chat where you have a tool that shows an HTML widget, and only during setup. `stage-setup.md` says when to show each.

## Setup screen

Render this with the inline widget tool during setup only (`stage-setup.md`). Use it exactly as written, except the `KITS` line, which lists the kits listed in `stage-setup.md`, and the `SC` line: fetch `campaign.md` first, then put in it every opening from the mission pool, each as ["title", "two or three words about it", "audience"], with the audience exactly as in the pool's Audience column. The screen shows three that suit the chosen group, and more on request.

```html
<link href="https://fonts.googleapis.com/css2?family=IM+Fell+English+SC&display=swap" rel="stylesheet">
<style>
.lt h3{font-family:'IM Fell English SC',serif;font-weight:400;font-size:21px;margin:1.25rem 0 .5rem}
.lt .g{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px}
.lt .c{text-align:left;padding:10px 12px;min-height:44px;border-radius:var(--radius);border:0.5px solid var(--border-strong);background:var(--surface-2);color:var(--text-primary);cursor:pointer;font-size:15px}
.lt .c small{display:block;font-size:12px;color:var(--text-secondary)}
.lt .c.on{border:2px solid var(--border-warning);background:var(--bg-warning);color:var(--text-warning)}
.lt .c.on small{color:var(--text-warning)}
.lt .p{font-size:13px;color:var(--text-secondary);margin:.75rem 0 .35rem}
.lt .e{font-size:13px;color:var(--text-danger);min-height:18px;margin-top:6px}
</style>
<div class="lt">
<h2 class="sr-only">Lantern Table setup screen: choose game, your kit, how you play, players, dice, heroes, first adventure and a name, then start.</h2>
<div style="text-align:center;padding:1rem 0 .25rem">
<div style="font-family:'IM Fell English SC',serif;font-size:36px;line-height:1.1">Lantern Table</div>
<div style="font-size:14px;color:var(--text-secondary)">Choose your tale, then light the lantern</div>
</div>
<p style="font-size:14px;line-height:1.6;color:var(--text-secondary);margin:.5rem 0 0">Lantern Table is a storytelling adventure for one to four players. You play the heroes, move tokens across printed map tiles and roll a real d20. Lantern is the voice in the middle of the table: it tells the story, plays everyone you meet and keeps track of the rules, so nobody has to be the Dungeon Master. Pick your adventure and heroes below, and Lantern will show you how to set the table.</p>
<div id="lt-app"></div>
</div>
<script>
(()=>{
const S={mode:'',kit:'Kit 10',play:'',players:0,group:'',diff:'',scen:'',dice:'Mixed (Recommended)',heroes:[],name:'',shown:3};
const H=[['Brannoc','Human Rogue'],['Hilda','Dwarf Fighter'],['Pip','Halfling Cleric'],['Sereth','Elf Wizard'],['Tamsin','Human Ranger'],['Corin','Gnome Bard']];
const KITS=[['Kit 10','Six heroes, 12 map tiles, cards with printed values']];
const PL=[['Adventure','Three ideas each turn, and anything else you can imagine. Fighting is for fun: no deaths or gore'],['Challenge (beta)','Choices by letter, Fate tokens, a clock on every adventure, and fights you can lose']];
const DI=[['The players','You roll for heroes and monsters'],['Mixed (Recommended)','You roll for your heroes, Lantern rolls for the monsters'],['Auto roll','No dice needed: Lantern rolls everything']];
const D=[['Normal',"Fighting is a reasonable challenge. You'll need to work together to win"],['Hard',"For people who don't like winning"]];
const DX={'Adventure':'Fewer monsters in every fight, and no time limit: take as long as you like. Checks are 2 easier. No Fate tokens: Lantern suggests three things each turn, and you can do anything else you can imagine. A hero at 0 hit points is just knocked down: no rolls and no injuries, and a friend can help them up.','Normal':'The standard game. Every fight is sized for the number of heroes. There is a deadline: time for most things, but not everything. Each hero starts with 3 Fate tokens. A hero at 0 hit points makes death saves, and one knocked out cold comes back with an injury.','Hard':'More monsters in every fight, and less time: you will need a plan and to skip some things. Checks are 2 harder. Each hero starts with only 2 Fate tokens. Death saves as on Normal, and a hero knocked out cold comes back with 2 injuries.'};
const PN={1:'One player runs all four heroes',2:'Two heroes each: four in the party',3:'One hero each: three in the party',4:'One hero each: four in the party'};
const G=[['Adults and older children','All ages and grown-up tales'],['Groups including younger children','All ages and gentle, silly tales']];
const SC=[["Opening 1",'A few words','All ages'],["Opening 2",'A few words','Young family'],["Opening 3",'A few words','Grown-up']];
const OK={'Adults and older children':['Grown-up','All ages'],'Groups including younger children':['Young family','All ages']};
function mix(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function opts(g){if(!S.pool)S.pool={};if(!S.pool[g]){let a=mix(SC.filter(x=>OK[g].includes(x[2])));if(a.length<3)a=a.concat(mix(SC.filter(x=>!a.includes(x))));S.pool[g]=a}return S.pool[g]}
function grp(){return S.play==='Adventure'?'Groups including younger children':S.group}
function count(){return S.players===3?3:4}
function owner(i){return S.players===1?1:S.players===2?(i%2)+1:i+1}
const root=document.getElementById('lt-app');
function q(s){return String(s).replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;')}
function chips(k,items,cur,i){return '<div class="g">'+items.map(([v,d])=>'<button class="c'+(cur===v?' on':'')+'" data-k="'+k+'" data-v="'+q(v)+'"'+(i!==undefined?' data-i="'+i+'"':'')+'>'+q(v)+(d?'<small>'+q(d)+'</small>':'')+'</button>').join('')+'</div>'}
function render(){
let h='<h3>Your tale</h3>'+chips('mode',[['New game','Start a fresh adventure'],['Existing game','Continue from a save']],S.mode);
if(S.mode==='Existing game'){h+='<div style="margin-top:1rem"><button data-k="go">Continue from a save ↗</button></div>';root.innerHTML=h;return}
if(S.mode==='New game'){
h+='<h3>Which kit do you have?</h3>'+chips('kit',KITS,S.kit);
h+='<h3>How do you want to play?</h3>'+chips('play',PL,S.play);
if(S.play==='Adventure')h+='<div class="p">'+DX.Adventure+'</div>';
if(S.play==='Challenge (beta)'){h+='<h3>Difficulty</h3>'+chips('diff',D,S.diff)+'<div class="p">'+(S.diff?DX[S.diff]:'Tap a difficulty to see what it changes.')+'</div>';h+='<h3>Who\'s playing</h3>'+chips('group',G,S.group)}
h+='<h3>Players</h3>'+chips('players',[['1'],['2'],['3'],['4']].map(x=>[x[0],PN[x[0]]]),String(S.players||''));
h+='<h3>Who rolls the dice?</h3>'+chips('dice',DI,S.dice);
if(S.players){h+='<h3>Heroes</h3>';for(let i=0;i<count();i++){h+='<div class="p">Hero '+(i+1)+', for Player '+owner(i)+'</div>'+chips('hero',H.map(([n,d])=>{const t=S.heroes.indexOf(n);return [n,(t>-1&&t!==i)?'Taken, hero '+(t+1):d]}),S.heroes[i]||'',i)}}
if(!grp())h+='<h3>Your first adventure</h3><div class="p">Choose how you play and who\'s playing to see the adventures.</div>';else{const all=opts(grp());h+='<h3>Your first adventure</h3>'+chips('scen',all.slice(0,S.shown).map(x=>[x[0],x[1]]),S.scen);if(all.length>S.shown)h+='<div style="margin-top:8px"><button data-k="more">More adventures</button></div>'}
h+='<h3>Name this game</h3><div class="p">Optional. For example, The Lee Family.</div><input id="nm" type="text" maxlength="40" value="'+q(S.name)+'" style="width:100%;box-sizing:border-box;min-height:44px;font-size:15px">';
h+='<div style="margin-top:1.5rem"><button data-k="go" style="width:100%;min-height:44px">Light the lantern ↗</button><div class="e" id="err"></div></div>'}
root.innerHTML=h}
function send(t){const fail=()=>{let f=document.getElementById('fb');if(!f){f=document.createElement('div');f.id='fb';f.style.marginTop='1rem';root.appendChild(f)}f.innerHTML='<div class="e">Couldn\'t send. Copy this into the chat instead.</div><textarea readonly rows="3" style="width:100%;box-sizing:border-box">'+q(t)+'</textarea><button data-k="copy" style="margin-top:8px;min-height:44px">Copy</button>'};try{if(typeof sendPrompt!=='function')return fail();const r=sendPrompt(t);if(r&&typeof r.then==='function')r.then(x=>{if(x===false)fail()},fail)}catch(e){fail()}}
root.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const k=b.dataset.k,v=b.dataset.v;
if(k==='copy'){const ta=b.parentNode.querySelector('textarea');ta.focus();ta.select();const ok=()=>{b.textContent='Copied'};const old=()=>{try{document.execCommand('copy')}catch(x){}ok()};try{navigator.clipboard.writeText(ta.value).then(ok,old)}catch(x){old()}return}
if(k==='mode')S.mode=v;
if(k==='kit')S.kit=v;
if(k==='play'){S.play=v;S.scen='';S.shown=3}
if(k==='players'){S.players=+v;S.heroes=S.heroes.slice(0,count())}
if(k==='group'){S.group=v;S.scen='';S.shown=3}
if(k==='diff')S.diff=v;
if(k==='dice')S.dice=v;
if(k==='scen')S.scen=v;
if(k==='more')S.shown+=3;
if(k==='hero'){const i=+b.dataset.i,t=S.heroes.indexOf(v);if(t>-1&&t!==i)S.heroes[t]=undefined;S.heroes[i]=v}
if(k==='go'){
if(S.mode==='Existing game'){send('Existing game');return}
const err=document.getElementById('err');let m='';
if(!S.play)m='Choose how you want to play';else if(S.play!=='Adventure'&&!S.diff)m='Choose a difficulty';else if(!grp())m='Choose who\'s playing';else if(!S.players)m='Choose how many players';else if(!S.scen)m='Choose an adventure';else{for(let i=0;i<count();i++)if(!S.heroes[i]){m='Choose hero '+(i+1);break}}
if(m){err.textContent=m;return}
let t='New game, '+S.kit+', '+(S.play==='Adventure'?'Adventure mode':'Challenge mode, '+S.diff+' difficulty')+', '+S.players+(S.players===1?' player, ':' players, ')+grp()+', '+S.scen;
for(let i=0;i<count();i++)t+=', Hero '+(i+1)+' '+S.heroes[i]+' (Player '+owner(i)+')';
t+=', Dice: '+S.dice+(S.name.trim()?', Game: '+S.name.trim():'')+'.';
send(t);return}
render()});
root.addEventListener('input',e=>{if(e.target&&e.target.id==='nm')S.name=e.target.value});
render();
})();
</script>
```

---

## Table setup sheet

Render this with the inline widget tool after the read-back (`stage-setup.md`, Table setup sheet). Use it exactly as written, changing only the `DATA` block at the top of the script. Everything else (face grids, edges, hero starting cards, colours) is built in.

**Filling in DATA:**
- `scenario`, `difficulty`, `fate` (Fate coins per hero: 0 in Adventure mode, 3 Normal, 2 Hard, or the saved number), `existing` (true for an existing game).
- `faces`: each starting face with `x` and `y`, its top-left corner in squares. The first face is usually at 0, 0. A face to the right of one at x 0 has x 5; a face below one at y 0 has y 5. Faces must not overlap.
- `furnish`: each furnishing or visible story token, with `t` (the token name from 6e or 6f, for example "Table", "Door", "Ladder 1") and `at` (a printed square such as "Raven C2").
- `people`: each visible person or monster, with `id` (M1 to M14, B1 or B2), `name` (who they are, as the heroes would know them) and `at`. A boss token (`lantern.md`, Rolls, B2) covers 2 by 2 squares: give its top-left square as `at`.
- `heroes`: in player order, with `name` and `at` (their start square). For an existing game, add `cards`: every card the hero holds, as `[number, name, where]`, where is "equipped", "carried" or "spell"; `gold` (their saved gold); and `injuries` (each lasting injury or curse from the save, as a short phrase, or leave it out). Without `cards`, the hero's starting cards from `stage-heroes.md` are used (which go in the hands is chosen at the loadout step, so the sheet doesn't say).
- The sheet warns in red if a token sits on a wall or other Blocked printed square. Fix the DATA if it does.

```html
<link href="https://fonts.googleapis.com/css2?family=IM+Fell+English+SC&display=swap" rel="stylesheet">
<style>
.ls h3{font-size:16px;font-weight:500;margin:1.25rem 0 .5rem}
.ls p{font-size:14px;line-height:1.6;margin:0 0 .6rem;color:var(--text-secondary)}
.ls .row{display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:0.5px solid var(--border);font-size:14px;cursor:pointer}
.ls .row input{width:18px;height:18px;margin:0;flex:none}
.ls .row.done span{color:var(--text-muted);text-decoration:line-through}
.ls .num{font-family:var(--font-mono);font-size:13px;color:var(--text-secondary);min-width:40px;flex:none}
.ls .cell{position:relative;aspect-ratio:1;display:flex;align-items:center;justify-content:center;font-size:11px}
.ls .tok{position:absolute;inset:3px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:500}
.ls .fur{position:absolute;inset:4px;border-radius:4px;display:flex;align-items:center;justify-content:center;font-size:11px;background:var(--bg-tint-yellow);color:var(--text-tint-yellow);border:0.5px solid var(--border-warning)}
</style>
<div class="ls">
<h2 class="sr-only">Lantern Table setup sheet: a map of the first scene and a checklist of tiles, tokens and cards to find before play.</h2>
<div style="text-align:center;padding:1rem 0 .75rem"><div style="font-family:'IM Fell English SC',serif;font-size:32px;line-height:1.1">Set the table</div></div>
<p id="intro2">One person can set the table now, before everyone sits down. Find each item below, tick it off, and lay out the first scene as shown. Each hero's starting picks are made once play begins.</p>
<div style="display:flex;justify-content:space-between;align-items:baseline;gap:12px;margin-top:1rem"><div style="font-size:18px;font-weight:500" id="ttl"></div><div style="font-size:13px;color:var(--text-secondary);flex:none" id="cnt"></div></div>
<div style="font-size:13px;color:var(--text-secondary)" id="meta"></div>
<h3>First scene</h3>
<div id="map"></div>
<div id="leg" style="display:flex;flex-wrap:wrap;gap:6px 14px;font-size:12px;color:var(--text-secondary);margin-top:8px"></div>
<div id="warn" style="font-size:13px;color:var(--text-danger);margin-top:6px"></div>
<div id="list"></div>
<div style="margin-top:1.5rem;padding:12px 14px;border-radius:var(--radius);background:var(--surface-1);font-size:14px;line-height:1.6">Everyone here? Switch to auto listening, put this phone where everyone can hear it, and say <b style="font-weight:500">Lantern Ready</b>.</div>
<button id="go" style="width:100%;min-height:44px;margin-top:10px">Lantern Ready ↗</button>
<div id="gofail" style="font-size:13px;color:var(--text-danger);min-height:18px;margin-top:6px"></div>
</div>
<script>
(()=>{
const DATA={
 scenario:"The Smuggler's Key",difficulty:"Normal",fate:3,existing:false,
 faces:[{name:"Raven",x:0,y:0},{name:"Heron",x:5,y:0}],
 furnish:[{t:"Table",at:"Raven C2"},{t:"Barrel",at:"Raven A5"},{t:"Cauldron",at:"Heron B2"},{t:"Crate",at:"Heron D4"}],
 people:[{id:"M1",name:"Hooded stranger",at:"Raven D2"},{id:"M2",name:"Barkeep",at:"Raven B5"}],
 heroes:[{name:"Hilda",at:"Raven B3"},{name:"Brannoc",at:"Raven C3"}]
};
const F={
Raven:[1,'wood',['....F','.c.c.','.....','===..','.....']],Fox:[1,'oooo',['..\"T.','.....','~~_~~','.....','T\"..O']],
Owl:[2,'wdwo',['BB.BB','.....','.r.=.','.....','B...B']],Hare:[2,'oooo',['T..\"T','.T...','...\"T','T....','..\"T.']],
Wren:[3,'dwww',['.....','b...b','.....','b.r.b','B...F']],Stag:[3,'oooo',['ff.ff','.....','.o...','...\"\"','T....']],
Swan:[4,'woow',['.^a^.','.....','.P.P.','.....','cc.cc']],Badger:[4,'oooo',['O..^^','...^^','.O...','....O','\"\"...']],
Heron:[5,'wodo',['F==..','.....','.=...','.....','BB.^^']],Boar:[5,'oooo',['%%.,~','%..,~','..%%,',',....','~,.%%']],
Hawk:[6,'dddd',['.....','.....','..r..','.....','.....']],Lynx:[6,'oooo',['H...H','H...H','....H','H...H','H...H']],
Mole:[7,'doww',['B...B','B....','.....','B....','BB...']],Bear:[7,'owdw',['\"\"..T','.O...','#...#','##.##','##.##']],
Bat:[8,'wdod',['###.#','#....','..x..','#..O#','#...#']],Seal:[8,'wdwd',['f^^^f','f...f','..P..','f...f','f...f']],
Toad:[9,'dodo',['#...#','.....','~~_~~','.....','#...#']],Goat:[9,'oooo',['.....','vv_vv','vv_vv','vv_vv','.....']],
Adder:[10,'wdwd',['s.a.s','.....','.a.a.','.....','s.a.s']],Wolf:[10,'dooo',['##.##','.....','.o...','...T.','f...f']],
Newt:[11,'owow',['.x..#','..vv.','..vv.','x....','#..x.']],Otter:[11,'oooo',['..\"\"T','.....',',,_,,','~~_~~','~~_~~']],
Eel:[12,'dddd',['#...#','.....','.....','.....','#...#']],Ram:[12,'dodo',['##.##','.....','.....','.....','##.##']]};
const GEAR={
Brannoc:['B',[[1,'Shortsword','start'],[2,'Dagger','start'],[3,'Leather armour','start'],[4,'Shortbow','start'],[5,"Thieves' tools",'start']]],
Hilda:['H',[[6,'Warhammer','start'],[7,'Shield','start'],[8,'Chain mail','start'],[9,'Handaxe','start',2]]],
Pip:['P',[[10,'Mace','start'],[7,'Shield','start'],[11,'Scale mail','start'],[12,'Holy symbol','start'],[13,"Healer's kit",'start'],[14,'Healing potion','start'],['S5','Sacred Flame','spell'],['S6','Bless','spell'],['S8','Cure Wounds','spell'],['S9','Healing Word','spell']]],
Sereth:['S',[[15,'Wand','start'],[2,'Dagger','start'],[16,'Robes','start'],['S1','Fire Bolt','spell'],['S10','Mage Armor','spell'],['S11','Magic Missile','spell'],['S12','Shield','spell'],['S13','Sleep','spell']]],
Tamsin:['T',[[32,'Longbow','start'],[1,'Shortsword','start',2],[3,'Leather armour','start'],['S18',"Hunter's Mark",'spell'],['S46','Ensnaring Strike','spell']]],
Corin:['C',[[34,'Rapier','start'],[2,'Dagger','start'],[3,'Leather armour','start'],[33,'Lute','start'],['S19','Vicious Mockery','spell'],['S4','Minor Illusion','spell'],['S9','Healing Word','spell'],['S48','Dissonant Whispers','spell'],['S49','Charm Person','spell']]]};
const FEAT={'#':['Wall','var(--text-muted)'],P:['Pillar','var(--fill-control-hover)'],'=':['Counter','var(--bg-tint-orange)'],B:['Shelves','var(--bg-tint-violet)'],b:['Bed','var(--bg-tint-magenta)'],c:['Seats','var(--bg-tint-yellow)'],r:['Rug','var(--bg-tint-red)'],F:['Hearth','var(--bg-danger)'],s:['Statue','var(--fill-control-hover)'],a:['Altar','var(--bg-pro)'],'^':['Raised','var(--bg-tint-aqua)'],v:['Pit','var(--text-secondary)'],x:['Rubble','var(--fill-control)'],'~':['Deep water','var(--bg-tint-blue)'],',':['Shallow water','var(--bg-accent-muted)'],'%':['Mud','var(--bg-warning)'],'"':['Long grass','var(--bg-tint-green)'],T:['Tree','var(--bg-success)'],O:['Boulder','var(--fill-control-hover)'],H:['Hedge','var(--bg-success)'],f:['Fence','var(--bg-tint-orange)'],o:['Well or hatch','var(--bg-tint-blue)'],_:['Bridge','var(--bg-tint-orange)'],'*':['Fire','var(--bg-danger)']};
const SH={Table:'Tbl','Tipped table':'Tip',Crate:'Crt',Barrel:'Brl',Chest:'Cht',Sofa:'Sofa',Wardrobe:'Wrd',Rug:'Rug',Cauldron:'Cld',Brazier:'Brz',Door:'Door',Bush:'Bsh',Log:'Log',Rock:'Rck',Haystack:'Hay',Cart:'Cart',Tent:'Tent',Rubble:'Rbl',Bones:'Bns',Web:'Web',Mushrooms:'Msh',Water:'Wtr','Secret door':'Sec',Special:'!'};
const $=i=>document.getElementById(i),warn=[];
const sq=s=>{const m=/^(\w+) ([A-E])([1-5])$/.exec(s||'');const fc=m&&DATA.faces.find(x=>x.name===m[1]);if(!fc){warn.push('Unknown square: '+s);return{x:-1,y:-1}}return{x:fc.x+'ABCDE'.indexOf(m[2]),y:fc.y+(+m[3])-1}};
const short=t=>SH[t]||(/^(Stairs|Ladder|Trapdoor|Shaft) (\d)/.test(t)?t[0]+t.match(/\d/)[0]:t.slice(0,4));
$('ttl').textContent=DATA.scenario;
$('meta').textContent=(DATA.existing?'Existing game, ':'')+DATA.difficulty+' difficulty, '+DATA.heroes.length+(DATA.heroes.length===1?' hero':' heroes');
if(DATA.existing)$('intro2').textContent='One person can set the table now, before everyone sits down. Find each item below, tick it off, and lay out the first scene as shown. The heroes keep the cards from their last adventure.';
const faces=DATA.faces.filter(f=>F[f.name]||warn.push('Unknown face: '+f.name)&&0);
const W=Math.max(5,...faces.map(f=>f.x+5)),Hh=Math.max(5,...faces.map(f=>f.y+5)),cells={},used=new Set();
faces.forEach(f=>F[f.name][2].forEach((r,y)=>[...r].forEach((ch,x)=>{const k=(f.x+x)+','+(f.y+y);if(cells[k])warn.push('Faces overlap: '+cells[k].face+' and '+f.name);cells[k]={ch,face:f.name,lx:x,ly:y,e:F[f.name][1]}})));
const big=o=>/^B[12]$/.test(o.id||'');
const at=(arr,x,y)=>arr.find(o=>{const p=sq(o.at);return big(o)?(x>=p.x&&x<=p.x+1&&y>=p.y&&y<=p.y+1):(p.x===x&&p.y===y)});
const BLK='#PBsFHo';[...DATA.furnish,...DATA.people,...DATA.heroes].forEach(o=>{const p=sq(o.at);const pts=big(o)?[[0,0],[1,0],[0,1],[1,1]]:[[0,0]];pts.forEach(([dx,dy])=>{const c=cells[(p.x+dx)+','+(p.y+dy)];if(p.x>=0&&!c)warn.push('Off the map: '+(o.t||o.name||o.id)+' at '+o.at);else if(c&&BLK.includes(c.ch))warn.push('Blocked square: '+(o.t||o.name||o.id)+' at '+o.at)})});
const wall=(c,side,nx,ny)=>{const n=cells[nx+','+ny];const t=c.e['nesw'.indexOf(side)];const mid=(side==='n'||side==='s')?c.lx===2:c.ly===2;if(n&&n.face===c.face)return false;if(t==='w')return true;if(t==='d')return !mid;if(n&&n.face!==c.face){const ot=n.e['nesw'.indexOf({n:'s',s:'n',e:'w',w:'e'}[side])];if(ot==='w')return true;if(ot==='d'){const om=(side==='n'||side==='s')?n.lx===2:n.ly===2;return !om}}return false};
let m='<div style="display:grid;grid-template-columns:repeat('+W+',minmax(0,1fr));gap:1px;background:var(--border);border-radius:4px;overflow:hidden">';
for(let y=0;y<Hh;y++)for(let x=0;x<W;x++){const c=cells[x+','+y];if(!c){m+='<div class="cell" style="background:var(--surface-0)"></div>';continue}
const ft=FEAT[c.ch];if(ft)used.add(c.ch);const L='var(--text-primary)',sh=[];
if(wall(c,'n',x,y-1))sh.push('inset 0 3px 0 0 '+L);if(wall(c,'s',x,y+1))sh.push('inset 0 -3px 0 0 '+L);if(wall(c,'e',x+1,y))sh.push('inset -3px 0 0 0 '+L);if(wall(c,'w',x-1,y))sh.push('inset 3px 0 0 0 '+L);
let inner=(c.lx===0&&c.ly===0)?'<span style="position:absolute;top:2px;left:4px;font-size:11px;color:var(--text-secondary);white-space:nowrap;z-index:1">'+c.face+'</span>':'';
const fu=at(DATA.furnish,x,y);if(fu)inner+='<div class="fur">'+short(fu.t)+'</div>';
const pe=at(DATA.people,x,y);if(pe)inner+='<div class="tok" style="background:var(--bg-danger);color:var(--text-danger);border:1px solid var(--border-danger)">'+pe.id+'</div>';
const he=at(DATA.heroes,x,y);if(he)inner+='<div class="tok" style="background:var(--bg-accent);color:var(--text-accent);border:1px solid var(--border-accent)">'+(GEAR[he.name]?GEAR[he.name][0]:he.name[0])+'</div>';
m+='<div class="cell" style="background:'+(ft?ft[1]:'var(--surface-1)')+';box-shadow:'+(sh.join(',')||'none')+'" title="'+c.face+' '+'ABCDE'[c.lx]+(c.ly+1)+'">'+inner+'</div>'}
$('map').innerHTML=m+'</div>';
$('leg').innerHTML=[...used].map(k=>'<span><i style="display:inline-block;width:10px;height:10px;border-radius:2px;background:'+FEAT[k][1]+';border:0.5px solid var(--border-strong);vertical-align:-1px;margin-right:4px"></i>'+FEAT[k][0]+'</span>').join('')+'<span>Thick line: wall</span><span>Blue: heroes</span><span>Red: people</span><span>Yellow tile: furnishing</span>';
const items=[],sec=(h,rows)=>{if(rows.length)items.push({h,rows})};
sec('Map tiles',faces.map(f=>['Tile '+F[f.name][0],f.name+' side up']));
sec('Trader cards',[[DATA.heroes.length+'x','Trader card, one for each player']]);
const fc={};DATA.furnish.forEach(f=>{(fc[f.t]=fc[f.t]||[]).push(f.at)});
sec('Furnishings',Object.entries(fc).map(([t,a])=>[a.length+'x',t+', '+a.join(', ')]));
sec('People and monsters',DATA.people.map(p=>[p.id,p.name+', '+p.at]));
DATA.heroes.forEach(h=>{const g=GEAR[h.name]||['?',[]];const r=[['Card','Character card'],[g[0],'Hero token, '+h.at],...(DATA.fate?[[DATA.fate+'x','Fate coins']]:[])];if(h.gold!==undefined)r.push(['Gold','Check the card says '+h.gold+' gold']);(h.injuries||[]).forEach(x=>r.push(['Check','Conditions: '+x]));(h.cards||g[1]).forEach(c=>r.push([c[0],c[1]+(c[3]>1?', '+c[3]+' copies':'')+(c[2]==='spell'?' (spell card)':c[2]==='start'?'':' ('+c[2]+')')]));sec(h.name,r)});
let Ls='',n=0;items.forEach(s=>{Ls+='<h3>'+s.h+'</h3>';s.rows.forEach(r=>{Ls+='<label class="row"><input type="checkbox" data-i="'+(n++)+'"><span class="num">'+r[0]+'</span><span>'+r[1]+'</span></label>'})});
const list=$('list');list.innerHTML=Ls;
const cnt=()=>{const a=list.querySelectorAll('input'),d=[...a].filter(x=>x.checked).length;$('cnt').textContent=d+' of '+a.length+' found';a.forEach(x=>x.closest('.row').classList.toggle('done',x.checked))};
list.addEventListener('change',cnt);cnt();
$('warn').textContent=[...new Set(warn)].join('. ');
$('go').addEventListener('click',()=>{const fail=()=>{$('gofail').textContent='Couldn\'t send. Type Lantern Ready into the chat instead.'};try{if(typeof sendPrompt!=='function')return fail();const r=sendPrompt('Lantern Ready');if(r&&typeof r.then==='function')r.then(x=>{if(x===false)fail()},fail)}catch(e){fail()}});
})();
</script>
```

---
