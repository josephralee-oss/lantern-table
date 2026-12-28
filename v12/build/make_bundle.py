# Rebuilds the test bundles from the current v12 files. Run from the repository root.
def rd(x): return open(x,encoding='utf8').read().strip()
m=rd('v12/maps/dragons-tax-bill.md'); head=m[:m.index('# PART 1')]; p2=m[m.index('# PART 2'):m.index('# PART 3')]
parts=[rd('v12/lantern.md'),rd('v12/play-challenge.md'),rd('v12/kit-10.md'),head.strip()+'\n\n'+p2.strip(),rd('v12/maps/dragons-tax-bill-rating-1-4.md')]
sep='\n\n---\n\n'
open('v12/test/bundle-dragon-4.md','w',encoding='utf8').write(sep.join(parts+[rd('v12/route.md')])+'\n')
l=parts[0]; open('v12/test/bundle-dragon-4-no-route.md','w',encoding='utf8').write(sep.join([l[:l.index('## 14. The route')].strip()]+parts[1:])+'\n')
