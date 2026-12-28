# Compares an old and a new version of a map (or any text): numbers, squares, cards, tokens, dice and quoted lines must survive a rewording.
import re,sys,collections
def facts(t):
    t=t.replace('\u2019',"'")
    c=collections.Counter()
    for m in re.findall(r'\b[A-Z][a-z]+ [A-E][1-5]\b',t): c['square '+m]+=1
    for m in re.findall(r'\b(?:card|Card) \d+\b',t): c[m.lower()]+=1
    for m in re.findall(r'\bS\d{1,2}\b|\b[MB]\d{1,2}\b|\b[AF]\d\b',t): c['id '+m]+=1
    for m in re.findall(r'\b\d+d\d+(?:\s*[+-]\s*\d+)?',t): c['dice '+m.replace(' ','')]+=1
    for m in re.findall(r'(?<![\w.])[+-]?\d+(?:\.\d+)?(?![\w])',t): c['num '+m]+=1
    for m in re.findall(r'"([^"\n]{12,})"',t): c['say '+m.strip()]+=1
    return c
def compare(old,new,label=''):
    a,b=facts(old),facts(new); lost=a-b; added=b-a
    kinds=collections.Counter(k.split(' ')[0] for k in lost.elements())
    print(label,'lost',dict(kinds),'| added',dict(collections.Counter(k.split(' ')[0] for k in added.elements())))
    return lost,added
if __name__=='__main__':
    o=open(sys.argv[1],encoding='utf8').read(); n=open(sys.argv[2],encoding='utf8').read()
    lost,added=compare(o,n,sys.argv[2])
    for k,v in sorted(lost.items())[:60]: print('  LOST',v,k[:110])
    for k,v in sorted(added.items())[:30]: print('  ADDED',v,k[:110])
