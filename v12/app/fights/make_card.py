# Builds a fight card from a played campaign run, for the test script's fight mode (cchost.mjs fight=<name>).
# A card puts a fresh Lantern at the very moment before one fight: its own latest handover note (from the start of play, or from the end of the fight before),
# everything said between that note and the fight, word for word, and the players' message that began the fight.
# Usage: python3 make_card.py <transcript.md> <pasted save file> <first Lantern reply of the fight> <card name> <map page> <rating page> [more pages...]
import sys, re, json
tp, sp, n, name, mapf, ratf = sys.argv[1:7]; pages = ['play-challenge.md', 'kit-10.md'] + sys.argv[7:]; n = int(n)
t = open(tp, encoding='utf8').read()
i = t.index(f'**Lantern {n}:**'); p = t.rfind('**Players:**', 0, i)
say = t[p + len('**Players:**'):i]; say = re.split(r'\n\[(?:handler|app)\]|\n\*\*Table hears', say)[0].strip()
cut = max(m.start() for m in re.finditer(r'\n\[app\] (?:play has started|a fight has ended)[^\n]*handover note \(\d+ characters\):\n\n', t[:p]))
head = re.search(r'\n\[app\] (?:play has started|a fight has ended)[^\n]*handover note \(\d+ characters\):\n\n', t[cut:]); a = cut + head.end()
b = t.index('\n**Lantern ', a); note = t[a:b].strip()
since = t[b:p]
since = re.sub(r'\*\*Table hears(?: at once)?:\*\*\n[\s\S]*?(?=\n\*\*(?:Players|Lantern \d+):\*\*|\n\[handler\]|\n\[app\]|\Z)', '', since)   # what the table heard is Lantern's own reply again
since = re.sub(r'\n{3,}', '\n\n', since).strip()
step = (re.search(r'^STEP:\s*\**\s*([\d.]+b?)', note, re.M) or [None, '?'])[1]; rating = (re.search(r'^RATING PLAYED:\s*\**\s*(\d+)', note, re.M) or [None, '?'])[1]
card = dict(name=name, made_from=tp.replace('\\', '/').split('/')[-2], fight_reply=n, step=step, rating=rating, map=mapf, rating_page=ratf, pages=pages,
            save=open(sp, encoding='utf8').read().strip(), note=note, since=since, say=say)
json.dump(card, open(name + '.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
print(name, '| step', step, 'rating', rating, '| note', len(note), 'since', len(since), 'say', repr(say[:80]))
