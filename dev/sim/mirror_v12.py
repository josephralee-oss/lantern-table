# run mirrortest reading the printed page from the v12 folder as it is now (the pages the campaign read)
import sys, os, oldtab
V12 = os.path.join(os.path.dirname(os.path.abspath(oldtab.__file__)), '..', '..', 'v12', 'maps')
def page(commit, slug, lv, h=4):
    p = os.path.join(V12, f'{slug}-rating-{lv}-{h}.md'); return open(p).read() if os.path.exists(p) else None
oldtab.page = page
exec(open('mirrortest.py').read())
