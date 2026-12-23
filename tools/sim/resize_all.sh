#!/bin/bash
cd /home/claude/work
for m in goblin cake pirates crowfoot dragon thornwick; do
  echo "== $m resize $(date +%H:%M)"; python3 resize.py $m 2>&1 | tail -2
  echo "== $m curves $(date +%H:%M)"; python3 pages_one.py $m 2>&1 | tail -2
done
rm -rf /tmp/newpages; mkdir -p /tmp/newpages
echo "== pages $(date +%H:%M)"; python3 pages2.py pages goblin cake pirates crowfoot dragon thornwick 2>&1 | tail -40
echo DONE
