# Stand-in for the test script

`mock-fight.mjs` plays Lantern, the players and the handler with fixed lines: an opening, three rounds, "the fight is won". No Claude calls.

Run it after any change to `v12/app/cchost.mjs`, before a job is queued (`v12/author/test-routine.md` A3b):

```
mkdir /tmp/mt && cd /tmp/mt && cp <repo>/v12/app/cchost.mjs . && rm -f /tmp/mock-count.json
LANTERN_CC_MOCK=<repo>/dev/tests/mock/mock-fight.mjs node cchost.mjs mocktest dice=handler picks=roll cuts=on fight=circus-f2 repeats=3 records=off max=40
```

Right answer: "finished: the fight ended" three times, 13 Lantern replies, and `/tmp/mock-count.json` showing 3 forks.
