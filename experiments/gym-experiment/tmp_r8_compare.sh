#!/bin/bash
# Round 8 switch validation comparisons:
#   (1) default-arm inertness: r8-pb-* vs the round-7-build smokes
#       (r7-*-800-s1) and the r8-base-* reruns, byte compare on
#       events.jsonl / ontology.json / truth.jsonl;
#   (2) strict determinism twins: r8-strict-* vs -det, same files;
#   (3) strict monitor counts from events.jsonl.
cd "$(dirname "$0")/runs"
cmp_files() {  # cmp_files A B label
  ok=1
  for f in events.jsonl ontology.json truth.jsonl; do
    if cmp -s "$1/$f" "$2/$f"; then :; else ok=0; echo "  DIFF $f"; fi
  done
  [ $ok = 1 ] && echo "  IDENTICAL (events/ontology/truth): $3"
}
for short in mule mi gc; do
  echo "== $short: default arm vs round-7 build =="
  cmp_files "r7-${short}-800-s1" "r8-pb-${short}-800-s1" "r7 vs r8-pb"
  cmp_files "r8-base-${short}-800-s1" "r8-pb-${short}-800-s1" "r8-base vs r8-pb"
  echo "== $short: strict determinism twin =="
  cmp_files "r8-strict-${short}-800-s1" "r8-strict-${short}-800-s1-det" "twin"
done
echo "== monitor event counts (events.jsonl) =="
for short in mule mi gc; do
  for arm in pb strict; do
    d="r8-${arm}-${short}-800-s1"
    mf=$(grep -c '"ev": "monitor_fired"' "$d/events.jsonl")
    ra=$(grep -c '"ev": "rearbitration"' "$d/events.jsonl")
    bi=$(grep -c '"ev": "bifurcation"' "$d/events.jsonl")
    mg=$(grep -c '"ev": "merge"' "$d/events.jsonl")
    nv=$(grep -c '"ev": "novelty_won"' "$d/events.jsonl")
    echo "$d: monitor_fired=$mf rearbitration=$ra bifurcation=$bi merge=$mg novelty_won=$nv"
  done
done
echo "== dedup_mode recorded in config.json =="
for d in r8-pb-mule-800-s1 r8-strict-mule-800-s1; do
  python3 -c "import json;c=json.load(open('$d/config.json'));print('$d', c.get('dedup_mode'), c['learner'].get('dedup'))"
done
