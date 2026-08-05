import json, collections, os, sys
os.chdir(os.path.join(os.path.dirname(__file__), '..', 'runs'))
rows = []
for r in sorted(os.listdir('.')):
    if not r.startswith('int1-') or not os.path.exists(r + '/ontology.json'):
        continue
    c = collections.Counter(); hoists = []; last = None; bad = 0
    st = collections.Counter(); dev = collections.Counter()
    for line in open(r + '/events.jsonl'):
        if 'NaN' in line or 'Infinity' in line: bad += 1
        d = json.loads(line); c[d['ev']] += 1
        if d['ev'] == 'hoist': hoists.append(d['tick'])
        if d['ev'] == 'devolve': dev[(d['parent_id'], d['channel'])] += 1
        if d['ev'] == 'tick_summary': last = d
        if d['ev'] == 'prediction_resolved':
            for ch in d.get('channels', []): st[ch.get('status')] += 1
    tot = sum(st.values())
    print('%-36s ticks %4d | concepts %3d contexts %3d | hoist %3d (first %-4s) adopt %2d devolve %3d (max %d) chh %3d diss %2d evict %2d | fresh %3d nov %3d ovr %3d | nom %4d consf %3d chd %2d ctxb %2d | pred %5.1f%% of %6d | bad %d' % (
        r, last['tick'], last['n_concepts'], last['n_contexts'],
        c['hoist'], hoists[0] if hoists else '-', c['adoption'],
        c['devolve'], max(dev.values()) if dev else 0,
        c['channel_hoisted'], c['dissolution'], c['eviction'],
        c['fresh_child_born'], c['novelty_won'], c['override_born'],
        c['pair_nominated'], c['consolidation_fired'],
        c['challenge_died'], c['context_birth_by_monitor'],
        100.0 * st.get('confirmed', 0) / tot if tot else 0.0, tot, bad))
