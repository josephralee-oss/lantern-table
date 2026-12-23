#!/bin/bash
cd /home/claude/work
for ml in "goblin 1" "cake 1" "pirates 1" "crowfoot 1" "dragon 1" "thornwick 1" "valley 2" "mine 2" "pantrymap 2" "pantrymap 3"; do
  set -- $ml
  if [ "$2" != 3 ]; then echo "== $1 resize $(date +%H:%M)"; python3 resize.py $1 2>&1 | tail -3; fi
  echo "== $1 $2 curves $(date +%H:%M)"; python3 pages_one.py $1 $2 2>&1 | tail -2
done
rm -rf /tmp/newpages; mkdir -p /tmp/newpages
echo "== pages $(date +%H:%M)"; python3 pages2.py pages goblin cake pirates crowfoot dragon thornwick valley mine pantrymap 2>&1 | tail -60
echo DONE $(date +%H:%M)
