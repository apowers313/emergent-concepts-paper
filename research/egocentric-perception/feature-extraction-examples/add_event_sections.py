"""Build the hearing part of the feature page (index.html): each Feature of a sound emits its own events.  It
reads event-examples.json (made by make_event_examples.py), words-heard.json (check_words_heard.py), audio-examples.json (pictures and numbers of single measurements, made by
make_audio_examples.py), audio-tests.json (earlier readings kept for comparison) and audio-evidence.json (what
this project's reviews of hearing found).  Run:  python3 add_event_sections.py     Idempotent."""
import html
import json
import os
import re

D = os.path.dirname(os.path.abspath(__file__))
P = D + '/index.html'
s = open(P).read()
ALLX = json.load(open(D + '/event-examples.json'))
EX = ALLX['examples']
OLD = json.load(open(D + '/audio-examples.json'))
OLDT = json.load(open(D + '/audio-tests.json'))
WH = json.load(open(D + '/words-heard.json'))      # what a speech recognizer wrote down for each clip (check_words_heard.py)
EV = json.load(open(D + '/audio-evidence.json'))
PLACE = ("direction", "time_difference", "level_difference", "agreement")


# ---------- JSON rendering (same forms as the visual part) ----------
def compact(obj):
    t = json.dumps(obj, indent=2)
    pat = re.compile(r'([\[{])\n\s+([^\[\]{}]*?)\n\s*([\]}])', re.S)
    while True:
        def join(m):
            inner = re.sub(r'\n\s+', ' ', m.group(2))
            one = m.group(1) + inner + m.group(3)
            return one if len(one) < 150 else m.group(0).replace('\n', '\x00')
        t2 = pat.sub(join, t)
        if t2 == t:
            break
        t = t2
    return t.replace('\x00', '\n')


def pre_text(text):
    return '<pre class="json">%s</pre>' % html.escape(text, quote=False)


def commented(pairs):
    """pairs: (comment, object or list of objects).  One // comment line above each; a list is printed one
    object to a line."""
    def show(o):
        if isinstance(o, list):
            return '\n'.join(json.dumps(x) for x in o)
        return compact(o) if len(json.dumps(o)) > 140 else json.dumps(o)
    return '\n\n'.join('// %s\n%s' % (c, show(o)) for c, o in pairs)


EDGE_NOTE = {"Detail": "this group has this feature value", "TransformDetail": "one feature that changed"}


def camel(k):
    return ''.join(w.capitalize() for w in k.split('_')) + 'Node'


def flat(c):
    """Every Feature's value at one moment, by name, the way Deltas compare them."""
    v = {k: x for k, x in c["channels"].items() if not isinstance(x, list)}
    v.update({k: x for k, x in c["locus"].items() if not isinstance(x, list)})
    v.update({"band_%d" % (i + 1): x for i, x in enumerate(c["channels"].get("bands", [])) if x is not None})
    return v


def graph(things):
    """things: (what, values before, values after, Deltas, names of the Features to show[, notes for the two
    groups]).  The stored graph in ROC's form.  Nodes get plain integer ids; what each one stands for is a
    comment.  A Feature that held is one node that both groups point at."""
    nodes, edges, ids = [], [], {}

    def add(key, node, note=None):
        if key not in ids:
            ids[key] = len(ids) + 1
            nodes.append([dict(id=ids[key], **node), note])
        return ids[key]

    for thing in things:
        what, a, b, ds, keys = thing[:5]
        when = thing[5] if len(thing) > 5 else ["before the change", "after the change"]
        va, vb = flat(a), flat(b)
        changed = {d["type"].lower(): d for d in ds}
        for kind, label, word in (("f", "FeatureGroup", "features"), ("r", "RelationshipGroup", "relational features")):
            names = [k for k in keys if (k in PLACE) == (kind == "r")]
            if not names:
                continue
            for i, (vals, note) in enumerate(((va, when[0]), (vb, when[1]))):
                g = (what, kind, i)
                add(g, {"label": label}, "%s of %s %s" % (word, what, note))
                for k in names:
                    if k not in vals:
                        continue
                    v = vals[k] if (i == 0 or k in changed or k not in va) else va[k]
                    add((what, k, v), {"label": camel(k), "value": v}, None if k in changed else "held: both groups point here")
                    edges.append([ids[g], "Detail", ids[(what, k, v)]])
        shown = [changed[k] for k in keys if k in changed]
        ot = (what, "change")
        add(ot, {"label": "ObjectTransform"}, ("what changed for %s" % what) if shown else ("empty Transform: nothing changed for %s" % what))
        for d in shown:
            k = d["type"].lower()
            add((what, "change", k), {"label": "PropertyTransformNode", "property_name": k, "change_type": "continuous",
                                      "delta": d["value"], "duration": d["duration"]})
            edges.append([ids[ot], "TransformDetail", ids[(what, "change", k)]])
    return render(nodes, edges)


def render(nodes, edges):
    def block(rows):
        texts = [json.dumps(r) + ("," if i < len(rows) - 1 else "") for i, (r, _) in enumerate(rows)]
        width = min(max([len(t) for t, (_, c) in zip(texts, rows) if c] or [0]), 64)
        return "\n".join("    " + (t.ljust(width) + "  // " + c if c else t) for t, (_, c) in zip(texts, rows))
    seen, erows = set(), []
    for e in edges:
        erows.append((e, None if e[1] in seen else EDGE_NOTE[e[1]]))
        seen.add(e[1])
    return '{\n  "nodes": [\n%s\n  ],\n  "edges": [\n%s\n  ]\n}' % (block(nodes), block(erows))


def rel(channel, value, track):
    return {"channel": channel, "first_track": 0, "second_track": track, "first_concept": "C0", "second_concept": "C%d" % track, "value": value}


def val(it):
    """What a record says of its Feature: one value where it held, from and to where it moved."""
    return it["from"] if it["from"] == it["to"] else {"from": it["from"], "to": it["to"]}


def where_at(story, t):
    """The Direction a source's own records give at one moment."""
    its = story["features"].get("direction", [])
    for it in its:
        if it["time"] - 1e-9 <= t < it["time"] + it["duration"] + 1e-9:
            return it["from"]
    return its[0]["from"] if its else None


def recs(story, name, n=1, first=0):
    """Records of one Feature of one source, as the extractor emits them: when the hold or move began, how long
    it lasted, where the source was, and the value.  A Feature of place is its own locus entry."""
    out = []
    for it in story["features"].get(name, [])[first:first + n]:
        r = {"time": it["time"], "duration": it["duration"]}
        if name in PLACE or name.startswith("direction_band_"):
            r["locus"] = {name: val(it)}
        else:
            r["locus"] = {"direction": where_at(story, it["time"])}
            r["channels"] = {name: val(it)}
        out.append(r)
    return out[0] if n == 1 and out else out


def moved_recs(story, name, around=1.0):
    """The records of one Feature on both sides of a moment: what it held, how it moved, what it holds now."""
    its = story["features"].get(name, [])
    k = [i for i, it in enumerate(its) if it["time"] + it["duration"] > around - 0.06 and it["time"] < around + 0.1]
    return recs(story, name, n=len(k), first=k[0]) if k else []


def fmt(v):
    return ("%+.2f" % v).rstrip('0').rstrip('.') if isinstance(v, float) and v != int(v) else "%+d" % v


def pct(v):
    return "%d%%" % round(100 * v)


def ms(v):
    return "%d ms" % round(1000 * v)


def ev(key, field):
    t = EV.get(key, {}).get(field)
    return html.escape(t, quote=False) if t else '<span class="later">To be filled in from the survey.</span>'


def delta(key, name):
    """One Delta of one of the worked changes."""
    return next(d for d in CH[key]["moves"] if d["type"] == name.upper())


# ---------- numbers used in the text ----------
SET = EX["settings"]
S_HUM, S_KNOCK, S_WHISTLE, S_HISS = EX["hum"], EX["knock 1"], EX["whistle"], EX["hiss"]
S_RING = EX["ring"]
NOW = SET["current"]                       # the settings of current_audio_extractors.py
PERIODS = {2: "two", 3: "three", 4: "four", 6: "six"}.get(NOW["periods"], "%g" % NOW["periods"])
ring_all = sorted((k for k in S_RING["features"] if k.startswith("tone_") and not k.startswith("tone_share_")), key=lambda k: int(k[5:]))
ring_tones = [k for k in ring_all if sum(it["duration"] for it in S_RING["features"][k]) >= 0.5]      # the Tones that last
hum, knock = S_HUM["first"], S_KNOCK["first"]
CH = EX["changes"]


def value_in(group, name):
    """A Feature's value in one of the two FeatureGroups a graph draws, or None."""
    ch, lo = group["channels"], group["locus"]
    for stem, row in (("band_", ch.get("bands")), ("follows_", ch.get("follows")), ("tone_share_", ch.get("tone_shares")), ("tone_", ch.get("tones")),
                      ("direction_band_", lo.get("direction_by_band"))):
        if name.startswith(stem) and name[len(stem):].isdigit():
            return row[int(name[len(stem):]) - 1] if row else None
    return ch.get(name, lo.get(name))


for c in CH.values():           # several moves of a Feature in a row around a change are drawn as one Delta: after minus before
    for m in c["moves"]:
        a, b = value_in(c["before"], m["type"].lower()), value_in(c["after"], m["type"].lower())
        if a is not None and b is not None:
            m["value"] = round(b - a, 2)
T = OLD["scene"]["true"]
ech, own, agr = OLD["echo"], OLD["own"], OLD["agreement"]
own_units = [u for u in own["units"] if u["own"]]
resp = OLD["rarity"]["response"]
V60 = EX["voicing"]["60"][0]
V10 = EX["voicing"]["10"][0]
S_TWO = EX["two_hums"]
two = S_TWO["first"]
walk = EX["walker"]
SRC = {x["name"]: x for x in EX["scene"]["sources"]}
ORDER = ["unit", "startstop", "ev_voicing", "ev_change", "bands", "level", "frequency", "shape", "harmonicity", "pitch", "follows", "tone", "peaks",
         "glide", "flutter", "timediff", "leveldiff", "agreement", "direction", "durations", "approach", "echo"]
N = {k: 20 + i for i, k in enumerate(ORDER)}
GRID = int(SET["grid_ms"])
BE = SET["band_edges_hz"]


def band_hz(b):
    return "%s to %s Hz" % ("{:,}".format(BE[b - 1]), "{:,}".format(BE[b]))


def sec(k):
    return "section %d" % N[k]


def chg(key, keys, what="the hum"):
    """The graph of one of the worked changes, showing the named Features."""
    c = CH[key]
    return [(what, c["before"], c["after"], c["moves"], keys)]


def n_events(story):
    return sum(story["events"].values())


v60_pitch, v10_pitch = V60["features"]["pitch"][0], V10["features"]["pitch"][0]
v60_rise = [it for it in V60["features"]["harmonicity"] if it["to"] > it["from"] and it["time"] < v60_pitch["time"] + 0.005]
v60_delta = {"type": "HARMONICITY", "value": round(v60_rise[-1]["to"] - v60_rise[0]["from"], 2),
             "duration": round(v60_rise[-1]["time"] + v60_rise[-1]["duration"] - v60_rise[0]["time"], 3)}
dull_bands = [d for d in CH["dull"]["moves"] if d["type"].startswith("BAND_")]
knock_gaps = [round(b - a, 3) for a, b in zip(walk["starts"], walk["starts"][1:])]
PK = json.load(open(D + '/resonance-peaks-trial.json'))
wc = S_WHISTLE["features"]["center"][0]                       # the whistle's Center: one long move
wc_delta = {"type": "CENTER", "value": round(wc["to"] - wc["from"]), "duration": wc["duration"]}
hiss_level_moves = [it for it in S_HISS["features"]["level"] if it["from"] != it["to"]]
knock_level = S_KNOCK["features"]["level"]


def at(v, **more):
    """Values at one moment in the shape graph() reads: channels and locus."""
    return {"channels": dict(v), "locus": dict(more)}


WS_ = WH["steps"]["single"]
OWN = "each Feature's own events"


def wsay(step):
    """The share of the words a speech recognizer got at one step, for the woman's voice and the man's."""
    return " and ".join(pct(WS_[step][v]["words"]) for v in ("slt", "bdl"))


def place_events(story):
    return sum(story["events"].get(k, 0) for k in PLACE)


HARDWARE = '''<h3>Where a direction could come from on each robot</h3>
<table>
<tr><th>Robot and microphones</th><th>What it hands over</th><th>Does the hardware give a direction?</th></tr>
<tr><td>MangDang Mini Pupper 2 and 2 Pro, built-in microphones</td><td>Two channels of sound at 48,000 samples a second, straight from the microphones, with no processing found. The vendor does not state how many microphones there are, of what kind, or how far apart; two channels suggest two.</td><td class="no">No. It has to be computed.</td></tr>
<tr><td>Hiwonder ROSpider, Ultimate kit: a ring of six microphones with an iFLYTEK processing board</td><td>The angle of a voice, 0 to 360 degrees, at the moment the board hears its wake word. Sound after the board's own noise removal, echo canceling and beam forming. Whether the six separate channels can be read is not documented.</td><td class="later">Only for its wake word, not for other sounds.</td></tr>
<tr><td>Hiwonder ROSpider, Advanced kit: WonderEcho Pro voice box</td><td>One noise-reduced microphone.</td><td class="no">No, and with one microphone it cannot be computed either.</td></tr>
<tr><td>For comparison, not on either robot: Seeed ReSpeaker Mic Array v2.0, four microphones 64 mm across</td><td>An angle, 0 to 359 degrees, whenever it is asked, and the four separate channels at 16,000 samples a second.</td><td class="yes">Yes, at any time.</td></tr>
</table>
<p class="note">Read on 2026-12-20 from the vendors' documentation and software: the ROSpider user manual and voice
control course (wiki.hiwonder.com/projects/ROSpider), the Mini Pupper 2 board support software
(github.com/mangdangroboticsclub/mini_pupper_2_bsp) and the ReSpeaker page
(wiki.seeedstudio.com/ReSpeaker_Mic_Array_v2.0). The vendors' shop pages refused automated reading and were not used,
and nothing was checked on a robot. One thing to settle: the ROSpider's ring is described as picking up from all sides
and the Mini Pupper's microphones are not described at all, while this page simulates two directional microphones
aimed apart. With microphones that pick up equally from all sides the level difference of %s is close to nothing and
the time difference carries direction alone.</p>''' % ("section %d" % N["leveldiff"])



REAL_SCENES = {   # heading, short title for the credit, and what the person who recorded it says is in it
    "street": ("A city street at night", "8th Avenue / 42nd Street, Manhattan - Saturday night rush hour",
               """New York, a Saturday night. The recordist describes a traffic jam in front of the bus terminal, music from
standing cars, and the siren of an ambulance that could hardly move. Recorded with microphones worn in the ears."""),
    "kitchen": ("A kitchen: dishes", "Potsdam - Dishes in Kitchen",
                """Dishes being sorted and washed in the kitchen of a church in Potsdam after a service. Recorded in stereo on a hand-held recorder."""),
    "livingroom": ("A living room on a quiet morning", "Berlin - 3rd Floor Living Room",
                   """A third-floor living room in Berlin on a sunny morning. The recordist does not say what can be heard. The
recorder's two microphones sit at one point and are angled apart, so they differ in level but not in arrival time, and
the time differences read here mean little."""),
    "office": ("An office", "Algemene sfeer van een kantoor",
               """A quiet office recorded in 1981 for the Dutch sound archive: electric typewriters, a telephone now and then, a
murmur of voices. The microphones are not stated."""),
    "cafe": ("A cafe full of talk", "Rome, Viale di Trastevere 22 - 'Caffe' Arabo' bar",
             """A small cafe in Rome: customers and staff talking, coffee being made, dishes washed, a television running.
Recorded with microphones worn in the ears. The only published copy is a compressed one."""),
    "birds": ("A forest with birds", "Mythology park, Zator, Poland - Vivid forest",
              """A forest in Poland: distant dogs and various birds. Recorded with microphones worn in the ears."""),
    "rain": ("Steady rain", "Prascorsano - Rain under the roof",
             """Rain heard from under the roof of a house in the woods in Italy. Recorded with microphones worn in the ears."""),
    "station": ("A railway platform", "S-Bahn station Landsberger Allee, Berlin - Trains and announcements",
                """The platform of a city railway station in Berlin: trains, announcements and door signals. Recorded with
microphones worn in the ears."""),
    "workshop": ("A workshop", "Werkplaatsgeluiden",
                 """A workshop recorded in 1979 for the Dutch sound archive: electric planing, sawing, drilling, sanding and
hammering. It may be several takes joined. The microphones are not stated."""),
    "hallway": ("A stairwell", "MNAC museum, Bucharest - 996 staircase",
                """Walking into a staircase in a museum in Bucharest, with doors. Recorded with microphones worn in the ears, which
move with the walker."""),
}

SECTIONS = [
 dict(key="unit", title="Source (which sound a Feature belongs to)", needs="The ear's picture, two microphones",
      rec=("yes", "Build; the core of hearing"),
      what="""The part of the ear's picture that a sound's Features are read from. It is found in two steps, and the
paper has no term for either; the two names are this page's. A <b>unit</b> is the set of frequency channels whose level
rose together. A <b>source</b> is everything sounding at one place: the units that start there while it is still
sounding, and the audible cells at that place that no start claimed, for as long as sound goes on there. Every Feature in the sections below is a Feature
of one source, and each has its own events (%s). <b>What a FeatureGroup is here is open.</b> In the first build of this
page one event cut every Feature of a source at the same moment, and the span between two such events was one
FeatureGroup. With each Feature starting, moving and stopping on its own there is no such span, and the author has
said the definition of a FeatureGroup will have to change. Until it does, this page emits Features, each with the time
and the place it was found at, and binds nothing.""" % sec("startstop"),
      how="""<b>Units, by start.</b> A leading edge is a place where a channel's level rises by at least 6 dB within 40
ms, and by clearly more than that channel has been rising and falling over the last second. Leading edges that touch
in the ear's picture are one edge, and edges that begin within 30 ms of each other are one unit. In each channel the
unit lasts until the level is back to what the channel carried before. <b>Sources, by place.</b> A unit whose time
difference between the microphones is within %d microseconds of a source still sounding joins that source; otherwise
it begins a new one. The audible cells that no unit claimed are read 40 ms at a time, channel by channel, and given to
the source sounding at their place, if there is one. A source goes on for as long as such cells keep coming at its
place; in the first form of this rule it ended with the last of its own starts, and a soft sound trailing a loud one,
such as the "th" after a vowel, was held by nothing. <b>Switch-on.</b> Sound that is already there when the ear is
switched on starts at that moment, like any other sound. <b>Overlap.</b> Sounds add up and do not hide each other. Where a
later sound from another place rises over a source, the cells are the later one's and the older source is taken to
continue underneath: its Features keep the values they had and emit nothing there, nor for 30 ms after the later sound
has left.""" % SET["same_place_us"],
      generic="""Yes, for any agent with two microphones. With one microphone only the start rule is left. The size of
the rise, the time windows and the width of "one place" are innate settings.""",
      plan="""Build. A joining rule is this page's name for a rule that decides which cells of the ear's picture are put
together; the paper has no term for it. There are two: what starts together, and what lies at one place. The second
was added because the start rule alone claimed too little and mixed sources: on one talker's speech the units held %s
of the audible cells and the sources hold %s (<a href="#speech">speech check</a>). Three weak points remain. Sound
whose place cannot be read, because the two microphones do not agree on it, is given to no source and is lost: in the
recording of a street this chops the highest band into pieces (<a href="#real">real recordings</a>). A source ends at
every silence, so linking a voice across its pauses is left to tracking and matching. And walls and other sound blur
the place (the Agreement of %s).""" % (
          pct(ALLX["speech"]["slt"]["share_of_audible_cells_in_units"]), pct(ALLX["speech"]["slt"]["share_of_audible_cells_owned"]), sec("agreement")),
      emit_head="""Each Feature of a source is emitted on its own. A record says when a hold or a move of that Feature
began, how long it lasted, where the source was, and the value. These are four Features of the hum. Its Level
rises for 20 ms and then holds. The level of one of its bands steps up within those 20 ms and then holds. Its
Direction holds from the hum's start to the end of the recording. Its Pitch holds until 20 ms before the recording
ends; there, where the hum is cut off, it is read an octave low.""",
      emit=[("the hum's Level: it rises, then it holds", recs(S_HUM, "level", 2)), ("its Pitch", recs(S_HUM, "pitch")),
            ("the level of its band from %s" % band_hz(7), recs(S_HUM, "band_7", 3)),
            ("its Direction: a Feature of place, so the record is a locus entry", recs(S_HUM, "direction"))],
      change_head="""The hum rises from 200 to 225 Hz 0.9 s after it began. Pitch and Center each emit a move. Level and
Spread go on holding and emit nothing, so both FeatureGroups point at the same nodes for them. Each Delta says how long
the change took: %s for the Pitch.""" % ms(delta("higher", "pitch")["duration"]),
      change=chg("higher", ["level", "spread", "center", "pitch"]),
      pics=[("audio-edges.png", """Leading edges in the example sound: where a channel's level rose quickly. The tall bar
at 0.1 s is the hum starting in all its channels at once. Each knock is a thin bar. The whistle's edge is tilted
because it enters one channel after another."""),
            ("ev-sources.png", """The %d sources found, each in its own color: the hum, four knocks, the whistle and the
hiss. Together they hold %s of the recording's power. Where a knock or the whistle rises over the hum the cells are
theirs.""" % (len(EX["scene"]["sources"]), "nearly all" if EX["scene"]["share_of_power_owned"] >= 0.995 else pct(EX["scene"]["share_of_power_owned"])))],
      hear=("""The first clip is the recording. The next four are the parts of it that the extractor counts as one
source's own. The last is the whole recording generated from the Features' own events of all seven sources.""",
            [("scene.wav", "the recording"), ("ev-cut-hum.wav", "the hum"), ("ev-cut-knock1.wav", "the first knock"),
             ("ev-cut-whistle.wav", "the whistle"), ("ev-cut-hiss.wav", "the hiss"),
             ("ev-gen-all.wav", "the whole recording, generated")]),
      audio=[("ev-change-higher.wav", "a hum alone that rises from 200 to 225 Hz at 1.0 s"),
             ("ev-change-higher-gen.wav", "that hum, generated from its Features' own events")]),
 dict(key="startstop", title="Events: each Feature starts, holds, moves and stops on its own", needs="Readings of a Feature, 5 to %d ms at a time" % GRID,
      rec=("yes", "Build"),
      what="""When a Feature emits. Each Feature of a source has its own events, and they need not fall where another
Feature's do. It <b>starts</b> when it appears: the sound begins, a band becomes audible, a Pitch is found. It
<b>holds</b> while its value stays within its tolerance. It <b>moves</b> when its value goes from one value to another,
and a move has a beginning and an end. It <b>stops</b> when it goes away. Hold and move are this page's words; the
paper has no term for them. With the start of a sound comes one more value, Rise time: how many milliseconds the sound
took to rise (sound engineers call it the attack time).""",
      how="""Most Features of a source are read %d ms at a time. A Feature's readings are cut into straight pieces: a piece ends at
the last reading up to which a straight line from the piece's start passed within a little under half of the Feature's
tolerance of every reading on the way. A piece whose end lies at least one tolerance from its start, or from the value
being held, is a move. Any other piece is the Feature holding, and several in a row are one hold. A Feature that is
absent from a reading has stopped. A reading taken while a later sound from elsewhere lies over the source is skipped,
and the Feature keeps what it had. In the recordings of real places a band, and what is read from that band alone,
is skipped only where the later sound lies over that band; the made-up sounds and the speech still use the rule for
the whole reading, and which of the two it should be everywhere is not settled. The Pitch and, where the source has no Pitch, the level of each band are read at every
5 ms step of the ear and not once a reading (%s and %s). The start of a sound is the first 5 ms step of its unit's leading edge, and Rise
time is the time from there until the unit's power is within 3 dB of the first peak of its rise. All times are on the
sensor's own clock.""" % (GRID, sec("pitch"), sec("bands")),
      matches=ev("startstop", "matches") + """ That each Feature emits on its own fits what the reviews found for change:
the change signals recorded work channel by channel (%s). A straight move as the thing emitted is this page's device
and was not looked for in the reviews.""" % sec("ev_change"),
      generic="""Yes. The tolerances, the %d ms and the closeness of the straight line are innate settings.""" % GRID,
      plan="""Build. It replaces the first build of this page, in which one event of a source cut every one of its
Features at the same moment and each Feature got one value for the span in between. Speech generated from that kept
%s of the words for a speech recognizer; generated from each Feature's own events it keeps %s
(<a href="#generate-words">the generators</a>). Three things are open. A record is complete only when its hold or move
ends, because only then is its duration known; a running extractor would have to emit at the beginning and close the
record later. The %d ms is the grain of most Features here; the Pitch and the band levels have their own, and the
others could. And what a FeatureGroup
is now has to be settled (%s).""" % (wsay("events"), wsay(OWN), GRID, sec("unit")),
      emit_head="""The first knock. Its Level starts at its loudest and falls in two moves, and the knock is over %s
after it began. Rise time is emitted once, with the start.""" % ms(S_KNOCK["stop"] - S_KNOCK["start"]),
      emit=[("the first knock: its Level", recs(S_KNOCK, "level", 3)),
            ("its Rise time, in ms", {"time": S_KNOCK["start"], "locus": {"direction": where_at(S_KNOCK, S_KNOCK["start"])}, "channels": {"rise_time": S_KNOCK["rise_time"]}}),
            ("its stop: every Feature of the knock stops here", {"time": S_KNOCK["stop"], "event": "stop", "locus": {"direction": where_at(S_KNOCK, S_KNOCK["start"])}})],
      change_head="""A step in one Feature. The hum's source comes closer, from 2.0 m to 1.0 m, 0.9 s after it began.
Level emits one move, %s dB in %s, and so does each sounding band. Center and Pitch hold.""" % (
          fmt(delta("closer", "level")["value"]), ms(delta("closer", "level")["duration"])),
      change=chg("closer", ["level", "center", "pitch"]),
      wide=[("ev-own-events.png", """Eight Features of the example sound, each with its own events. The hum's Level rises
and holds; its Pitch only holds. The first knock's Level falls. The whistle's Center is one long move, while two of its
bands rise and fall as it passes through them. The hiss's Level moves up and down with its swelling.""")],
      pics=[("audio-edges.png", "Leading edges: where sounds start."), ("audio-trailing.png", """Trailing edges: where a channel's level
fell quickly. The hum and the hiss have none because they are still sounding when the two seconds end.""")],
      hear=("Every source is the same band of noise; only its start, its stop and its Rise time are taken from what was emitted.",
            [("ev-gen-rise.wav", "generated from starts, stops and Rise time")])),
 dict(key="ev_voicing", title="Voicing begins or ends: the Pitch starts or stops", needs="One microphone",
      rec=("yes", "Build; no event of its own"),
      what="""The moment a sound that is going on switches between repeating, as a vowel or a hum does, and noisy, as an
"s" or a burst does. In speech the delay between a consonant's burst and the start of voicing separates "pa" from
"ba". It needs no event of its own. Harmonicity (%s) moves, and Pitch (%s), which is only there while at least half of
the sound repeats, starts or stops. The delay is the time from the start of the noise to the start of the Pitch.""" % (sec("harmonicity"), sec("pitch")),
      how="""Harmonicity and Pitch are read at every 5 ms step, over four periods of the Pitch (%s). A step has a Pitch
when Harmonicity there is 0.5 or more, and a %d ms reading has one when at least half of its steps do.""" % (sec("pitch"), GRID),
      matches="""Partly. Hearing marks the start of voicing as an event, and listeners keep the graded delay, not only a
category, ESTABLISHED. But the nerve signals it by a rise of firing in fibers tuned near the lowest resonance peak. A
switch set by how much of the sound repeats, at a threshold such as 0.5, was not tested in the studies reviewed.
Listeners detect a change of 8 to 11 ms in the delay (one study); a %d ms reading cannot place it that finely.""" % GRID,
      generic="""Yes. The 0.5 and the %d ms are innate settings.""" % GRID,
      plan="""Build. The %d ms reading limits how finely the delay is placed: a true delay of 60 ms comes out as %s
here and a true delay of 10 ms as %s. The Pitch itself is now read at every 5 ms step; what places its start no
finer than %d ms is the rule that a reading has a Pitch when half of its steps do.""" % (
          GRID, ms(v60_pitch["time"] - V60["start"]), ms(v10_pitch["time"] - V10["start"]), GRID),
      emit_head="""A short noise, a weaker noise for 60 ms, then a voiced sound at 150 Hz. Harmonicity falls to near 0 in
the noise and holds there, then rises in two moves as the voice begins. The Pitch starts %s after the noise did.""" % ms(v60_pitch["time"] - V60["start"]),
      emit=[("Harmonicity", recs(V60, "harmonicity", 4)), ("Pitch: it starts when the voice does", recs(V60, "pitch"))],
      change_head="""From the noise to the voiced sound. Harmonicity rises by %s, and the Delta says the rise took %s.""" % (
          fmt(v60_delta["value"]), ms(v60_delta["duration"])),
      change=[("the sound", at({"harmonicity": v60_rise[0]["from"]}), at({"harmonicity": v60_rise[-1]["to"]}), [v60_delta], ["harmonicity"],
               ["while it is noise", "once it is voiced"])],
      pics=[("ev-voicing.png", """How much of the sound repeats in the 40 ms around each moment, for two sounds: a noise followed
by a voiced sound 10 ms later, and 60 ms later. The curve is drawn with the earlier reading of a fixed length; a Pitch is
reported about where it passes 0.5."""),
            ("ev-voicing-own.png", "The 60 ms case as three of its Features emit it."),
            ("ev-voicing-picture.png", "The 60 ms case in the ear's picture: the burst, the weaker noise, and the voiced sound.")],
      audio=[("ev-voicing-10.wav", "voiced 10 ms after the noise"), ("ev-voicing-60.wav", "60 ms after")]),
 dict(key="ev_change", title="The band pattern changes (no event of its own)", needs="The ear's picture",
      rec=("later", "Dropped as an event: each band emits its own moves"),
      what="""A source's pattern across frequency becoming a different pattern while the source goes on sounding: one
speech sound giving way to the next, a hum turning dull, a tone sliding to another place. In the first build of this
page this was an event, and it cut every Feature of the source at that moment. Now it is not an event at all. Each
band is a Feature (%s), and a change of pattern is the bands that changed, each emitting a move.""" % sec("bands"),
      how="""Nothing is computed for it. For the record, the first build watched the level in the %d bands together. An
event was marked when the pattern had moved by %g dB or more, taken as the root mean square over the sounding bands,
and by at least %g times the source's own quiet movement over the last second. Events closer than %d ms were one
event, and for 30 ms after an event no change was looked for.""" % (SET["bands"], SET["change_db"], SET["change_k"], SET["merge_ms"]),
      matches="""Closer than the first build was. The change signals the reviews found work channel by channel, and a
response to change of the whole pattern as one event is not among their findings; here each band emits on its own. The
%d ms readings are safe: band levels averaged in 20 or 40 ms blocks leave speech near perfect, SUPPORTED. Where a
source has no Pitch the band levels are now read finer than that.""" % GRID,
      generic="""Yes.""",
      plan="""Dropped as an event, because it passed on too little of speech. Generated from Features cut that way, a
speech recognizer got %s of one talker's words; from each Feature's own events it gets %s
(<a href="#generate-words">the generators</a>). Three things in the rule held it back. A change in a few bands is
averaged away by the bands that hold still: 10 dB in 2 of 15 sounding bands comes to 3.7 dB. Speech never holds still,
so the second condition kept the bar above %g dB most of the time; with that condition taken out the recognizer got
%s. And the 30 ms wait capped it near 28 events a second. One thing the rule did that single Features do not: it left
steady noise nearly whole (<a href="#real">real recordings</a>).""" % (wsay("events"), wsay(OWN), SET["change_db"], wsay("events, 4 dB only")),
      emit_head="""The hum turns dull 0.9 s after it began: its overtones weaken at the same loudness and pitch. Three of
its bands. The lowest holds through the change and emits nothing new. The two upper ones fall, in one move or two, and
then hold again.""",
      emit=[("band %s: it holds" % band_hz(3), moved_recs(CH["dull"], "band_3")), ("band %s" % band_hz(10), moved_recs(CH["dull"], "band_10")),
            ("band %s" % band_hz(12), moved_recs(CH["dull"], "band_12"))],
      change_head="""The same change as a graph, for three other bands. %d of the hum's bands moved by 3 dB or more. Each
Delta carries the time its own band took to change.""" % len(dull_bands),
      change=chg("dull", [d["type"].lower() for d in dull_bands[:1]] + [d["type"].lower() for d in dull_bands[-2:]]),
      wide=[("ev-change.png", """A hum that rises from 200 to 225 Hz at 1.0 s, as six of its Features emit it. Pitch and
Center each move once. Level holds throughout. The two bands move because an overtone crosses from one into the
next.""")],
      pics=[],
      audio=[("ev-change-dull.wav", "a hum alone that turns dull at 1.0 s"), ("ev-change-dull-gen.wav", "that hum, generated from its Features' own events")]),
 dict(key="bands", title="Level in each band", needs="One microphone",
      rec=("yes", "Build"),
      what="""How strong the source is in each part of the frequency range: %d numbers in decibels, one for each band a
third of an octave wide from 100 to 6,400 Hz. A band the source does not sound in has no number. Each band is a
Feature of its own. Together they are the pattern that tells one vowel, one hiss or one knock from another.""" % SET["bands"],
      how="""The ear splits each microphone's signal into 40 overlapping channels from 100 to 6,500 Hz, narrow at the
low end and wide at the high end as in the inner ear, and takes the level of each in 5 ms steps: the ear's picture, on
which everything on this page is computed. The channels are pooled into the %d bands. Where the source has a Pitch each band's
level is read %d ms at a time: read faster than the voice's own period, a level follows the pulses of the voice and
not the voice. Where the source has no Pitch each band's level is read at every 5 ms step, over a stretch that fits
the band: one divided by the band's width in Hz, in seconds, which is %d ms for the lowest bands and 5 ms from 800 Hz
up. A band cannot change faster than that, and noise read over less wanders by itself.""" % (SET["bands"], GRID, max(NOW["band_stretch_ms"])),
      generic="""Yes, for any agent with a microphone. The number and width of the bands are innate.""",
      plan="""Build. Three numbers for the whole pattern (Center, Spread and Peak, %s and %s) do not carry it. In the
first build, speech generated without the band levels kept %s of the words for a speech recognizer, against %s with
them (<a href="#generate-words">the generators</a>). The robot should go higher than this page does: "s" from women
and children needs energy up to 9,000 Hz, which needs microphones read faster than the 16,000 samples a second used
here. The reading at every 5 ms step was added because one level every %d ms lost everything faster: the pulses
of a creaky voice 7 to 16 ms apart came out as steady noise, the start of a vowel began early, and a siren that swings
between two bands every 30 ms had one reading for each swing.""" % (sec("frequency"), sec("shape"), wsay("events, no band levels"), wsay("events"), GRID),
      emit_head="""Each band is a Feature of its own, with its own records. Three bands from three sources: a band of the
hum, which steps up as the hum starts and then holds; a band the whistle passes through on its way up; and a band of
the hiss.""",
      emit=[("the hum, band %s" % band_hz(3), recs(S_HUM, "band_3", 3)), ("the whistle, band %s" % band_hz(14), recs(S_WHISTLE, "band_14", 4)),
            ("the hiss, band %s" % band_hz(17), recs(S_HISS, "band_17", 3))],
      change_head="""The hum turns dull: the bands that hold its upper overtones fall. Two of the %d bands that moved are
shown, with one that held.""" % len(dull_bands),
      change=chg("dull", ["band_3"] + [d["type"].lower() for d in dull_bands[-2:]]),
      pics=[("audio-scene.png", """The ear's picture of the example sound: 40 channels, bright is loud. The hum is the
stack of horizontal bands, the knocks are the thin vertical streaks, the whistle is the tilted line and the hiss is the
block at the top right."""),
            ("ev-bands.png", "The level in each of the 18 bands for three of the sources, at one moment. Where a curve sits at the bottom the source does not sound.")],
      hear=("Every source is noise shaped by its band levels alone, each band following its own records.", [("ev-gen-bands.wav", "generated from the band levels alone")])),
 dict(key="level", title="Level", needs="One microphone",
      rec=("yes", "Build"),
      what="""How strong the source is at the microphones, all bands together. One number in decibels, so that equal
ratios of sound pressure are equal steps: Level %s.""" % hum["channels"]["level"],
      how="""The power in the source's own cells, added over all channels in each %d ms reading, on a log scale. Where
the source sits on top of an older sound, the older sound's power is subtracted first.""" % GRID,
      generic="""Yes. But it is the level at the robot, not at the source. It rises 6 dB for each halving of distance,
and with directional microphones it also moves when the head turns.""",
      plan="""Build. It is read from the sound's own cells. Over a fixed 0.1 s slice the first knock read %s dB; its
own first %d ms read %s.""" % (OLD["level"]["knock"], GRID, knock_level[0]["from"]),
      emit_head="""The hum's Level rises and holds. The first knock's falls away in two moves.""",
      emit=[("the hum", recs(S_HUM, "level", 2)), ("the first knock", recs(S_KNOCK, "level", 3))],
      change_head="""The hum's source comes closer in one step, from 2.0 m to 1.0 m. The Delta says the Level took %s to
change.""" % ms(delta("closer", "level")["duration"]),
      change=chg("closer", ["level"]),
      pics=[("audio-level.png", """Level of each sound over the two seconds, read in 5 ms steps. The hum and the whistle
hold steady. The hiss wavers because it is noise and because it swells four times a second.""")],
      hear=("Every source is the same band of noise; only its loudness follows the emitted Level.", [("ev-gen-level.wav", "generated from Level alone")]),
      audio=[("ev-change-closer.wav", "a hum alone that comes closer at 1.0 s")]),
 dict(key="frequency", title="Center (place along the ear)", needs="One microphone",
      rec=("later", "Keep; a summary of the bands"),
      what="""Where along the ear's frequency range the middle of the source's power lies. One number in Hz: Center %d.
The paper names frequency. It is a one-number summary of the band levels of %s.""" % (hum["channels"]["center"], sec("bands")),
      how="""The mean of the source's channel frequencies in each %d ms reading, taken on a log scale and weighted by
power. It is compared by ratio: a change of %d percent counts, whatever the frequency.""" % (GRID, round(100 * SET["tolerances"]["center"])),
      generic="""Yes.""",
      plan="""Keep. Adult listeners rely mainly on where the energy sits, so it is a useful single value, and by the
paper's rule more extractors are better. But it cannot stand in for the bands: two different vowels can share a
Center.""",
      emit_head="""The hum's Center settles in its first 20 ms and holds. The whistle's is one move a quarter of a second
long.""",
      emit=[("the hum", recs(S_HUM, "center", 2)), ("the whistle: one move", recs(S_WHISTLE, "center")), ("the hiss", recs(S_HISS, "center"))],
      change_head="""The whistle slides upward for a quarter of a second. Its Center emits one move, and the Delta gives
the size of the change and the %s s it took.""" % wc["duration"],
      change=[("the whistle", at({"center": int(wc["from"])}), at({"center": int(wc["to"])}), [wc_delta], ["center"], ["as it starts", "as it ends"])],
      pics=[("audio-profile.png", """Level in each of the ear's 40 channels for three of the sounds. Center is the middle
of each curve.""")],
      hear=("Every source is a band of noise at its emitted Center. Everything else is set the same for all.", [("ev-gen-center.wav", "generated from Center alone")])),
 dict(key="shape", title="Spread and Peak", needs="One microphone",
      rec=("later", "Keep; summaries of the bands"),
      what="""Two more one-number summaries of the band pattern. Spread: how many octaves wide the source's power is
laid out. Peak: the frequency that stands out most from its neighbors.""",
      how="""Spread is the power-weighted standard deviation of the source's channel frequencies on a log scale. For
Peak, each channel's level has the average of its neighbors up to three channels away subtracted, which leaves what
stands out along the frequency axis; Peak is the channel that stands out most. A flat band of noise has no Peak.""",
      generic="""Yes.""",
      plan="""Keep, as summaries. Peak finds whatever stands out, and in a voice that is an overtone of the voice and not
a resonance of the mouth; %s is about the resonances.""" % sec("peaks"),
      emit_head="""Two Features. The hum's strongest component is at 200 Hz; Peak reads it to the nearest channel.""",
      emit=[("the hum's Spread", recs(S_HUM, "spread", 2)), ("the hum's Peak", recs(S_HUM, "peak"))],
      change_head="""The hum turns dull. Spread falls by %g in %s. Peak holds, so both FeatureGroups point at one Peak
node.""" % (abs(delta("dull", "spread")["value"]), ms(delta("dull", "spread")["duration"])),
      change=chg("dull", ["spread", "peak"]),
      pics=[("audio-peaks.png", """The hum, channel by channel. Blue: level. Red: the same after each channel has had its
neighbors subtracted. The humps are the hum's overtones at 200, 400, 600, 800 and 1,000 Hz."""),
            ("audio-profile-dull.png", "Level in each channel for the hum before and after it turns dull. The low channels are unchanged; the high ones fall away.")],
      hear=("Every source is noise with its emitted Center, Spread and Peak.", [("ev-gen-shape.wav", "generated from Center, Spread and Peak")])),
 dict(key="harmonicity", title="Harmonicity", needs="One microphone",
      rec=("yes", "Build (paper: harmonicity)"),
      what="""How much of the sound repeats: near 1 for a sound whose channels all repeat at one period, near 0 for
noise. The paper names harmonicity. It separates voiced sound from noisy sound, and its passing 0.5 is where a Pitch
starts or stops (%s).""" % sec("ev_voicing"),
      how="""Each channel is first reduced to what a nerve fiber's firing can follow: the positive half of the wave,
with detail faster than about 1,200 Hz smoothed away. Each channel is then compared with a copy of itself delayed by
0.8 to 16.7 ms, and the comparisons are added up over the source's channels. Harmonicity is the height of the best
agreement, between 0 and 1. Each delay is compared over %s of itself, centered on the moment being read, at every 5 ms
step, and is tried only once the source has sounded for that long (%s).""" % (PERIODS, sec("pitch")),
      generic="""Yes.""",
      plan="""Build. The same measurement gives Pitch (%s) and, band by band, which bands follow it (%s).""" % (sec("pitch"), sec("follows")),
      emit_head="""Three sources for comparison. The hum's holds at %s from its start until the recording's last
moments.""" % S_HUM["features"]["harmonicity"][0]["from"],
      emit=[("the hum", recs(S_HUM, "harmonicity", 2)), ("the first knock", recs(S_KNOCK, "harmonicity")), ("the hiss", recs(S_HISS, "harmonicity"))],
      change_head="""The hum goes out of tune 0.9 s after it began: each overtone is moved off its place by up to a quarter
of the spacing between overtones. Harmonicity moves by %s in %s without passing 0.5, so the Pitch goes on.""" % (
          fmt(delta("out_of_tune", "harmonicity")["value"]), ms(delta("out_of_tune", "harmonicity")["duration"])),
      change=chg("out_of_tune", ["harmonicity", "level"]),
      pics=[("audio-inharmonic-sum.png", """The comparison added up over channels, for the hum in tune and out of tune. The
height of the first peak is Harmonicity.""")],
      hear=("A source with a Pitch is a stack of overtones mixed with noise according to its Harmonicity; the others are noise.",
            [("ev-gen-harmonicity.wav", "generated from Pitch and Harmonicity")]),
      audio=[("ev-change-out_of_tune.wav", "a hum alone that goes out of tune at 1.0 s")]),
 dict(key="pitch", title="Pitch (repetition rate)", needs="One microphone",
      rec=("yes", "Build"),
      what="""How many times a second the sound's wave pattern repeats: Pitch %s. A sound whose overtones are whole
multiples of 200 Hz repeats every 5 ms, and so does every channel it drives. It is a different thing from Center: the
hum's Center is %d Hz. Speech does not need it for the words of one talker in quiet; it carries melody, tone and
stress, and helps tell talkers apart.""" % (hum["channels"]["pitch"], hum["channels"]["center"]),
      how="""The shortest delay at which the channels agree in the comparison of %s is the repetition period, and
Pitch is one divided by it. No Pitch is reported when Harmonicity is under 0.5. It is compared by ratio: a move of
%d percent counts as changed. <b>Read over its own periods.</b> The Pitch is read at every 5 ms step, and every delay
is compared over %s of itself: a 100 Hz voice is read over 40 ms and a 1,000 Hz tone over 4 ms. <b>Back in step.</b>
The ear holds each channel back by its own time, 15 ms at 100 Hz and 2 ms at 2,000 Hz, so each channel is first moved
earlier by that time; otherwise the Pitch is the pitch of some 10 ms earlier than the levels beside it. A Pitch that
stands more than 20 percent from both its neighbors for a single step, while they agree with each other, is given
their value.""" % (sec("harmonicity"), round(100 * SET["tolerances"]["pitch"]), PERIODS),
      generic="""Yes. The range of delays is an innate setting. It covers 60 to 1,300 Hz, the range over which the
survey found that timing in the hearing nerve gives a pitch.""",
      plan="""Build. In the first form of this extractor the Pitch was read once every %d ms from those %d ms alone,
whatever its period. Such a reading holds barely two periods of a man's voice and less than two of a note under
%d Hz, so a low note was read an octave high, and it holds twenty periods of a 1,000 Hz tone, which may have moved a
third of an octave in that time. Read over its own periods, made-up notes at 62, 72 and 85 Hz are read right at every
step (before: at none), and a low voice sliding fast in 98 percent of steps (before: 43). Two things are not solved.
A source has one Pitch, so two notes sounding at once at one place, as in a two-tone horn, get none. And a tone above
about 1,000 Hz seldom gets one, because the nerve's firing follows less than half of it; such a tone is told by the
Tone of its band (%s).""" % (GRID, GRID, 2000 // GRID, sec("tone")),
      emit_head="""The hum's Pitch is one hold. The hiss and the knocks have no Pitch because they do not repeat. The
whistle has none because it is too high for timing; where it stays in one band for long enough it has a Tone
(%s).""" % sec("tone"),
      emit=[("the hum", recs(S_HUM, "pitch")), ("the whistle: no Pitch record; its Center says where it is", recs(S_WHISTLE, "center"))],
      change_head="""The hum rises from 200 to 225 Hz 0.9 s after it began: one move of the Pitch.""",
      change=chg("higher", ["pitch"]),
      pics=[("audio-repeat-hum.png", """The hum over 0.1 s. Each row is one channel compared with a delayed copy of itself;
red is agreement. The rows differ everywhere except at 5, 10 and 15 ms, where all of them agree. The rows fade above
about 1,200 Hz, where the nerve no longer follows the wave."""),
            ("audio-repeat-sum.png", """The rows added up. The hum peaks at 5 ms, which is 200 Hz. The hiss has no peak.""")],
      hear=("A source with a Pitch is a stack of overtones at that pitch; the others stay noise.", [("ev-gen-pitch.wav", "generated from Pitch alone")]),
      audio=[("ev-change-higher.wav", "a hum alone that rises at 1.0 s")]),
 dict(key="follows", title="Which bands follow the Pitch", needs="One microphone",
      rec=("later", "Add; for noise and for more than one voice"),
      what="""For each band, how much of what the nerve can follow of it repeats at the source's Pitch: near 1 for a band
that belongs to the voiced sound, near 0 for a band that holds noise or something else. It is only emitted where
there is a Pitch.""",
      how="""It is the comparison of %s read band by band: each channel against a copy of itself delayed by the
pitch period, taken against that channel's own part that the nerve can follow, and pooled over the band. It is
followed to a tenth: a move of %s is an event. In the first form the tolerance was 0.3, and since an event holds the
first value read, a voice's low first reading at its onset stayed for the whole vowel.""" % (sec("harmonicity"), SET["tolerances"]["follows"]),
      generic="""Yes.""",
      plan="""Add. Two uses. In a voice it says which bands are voiced and which are breath or hiss, which the generators
of <a href="#generate">the last section</a> use. And when two sounds have started together it marks the bands that
belong to the other one: in the example below most of the bands that follow the Pitch least are ones whose direction
points away from the rest (%s). It has not been tested as a joining rule. It is also costly: in speech it gives %s
of all the events the Features emit.""" % (sec("direction"), " and ".join(
          pct(WS_[OWN][v]["by_kind"].get("follows", 0) / WS_[OWN][v]["by_kind"]["total"]) for v in ("slt", "bdl"))),
      emit_head="""Each band's value is a Feature of its own. To show the pattern across bands, the first two examples
give the values all the bands hold at one moment, lowest band first: the hum alone, and two hums that start together,
one at 200 Hz from 40 degrees left and a weaker one at 245 Hz from 30 degrees right. The start rule makes those two one
unit, the Pitch found is %s, and the bands differ in how far they follow it. The third is one band as it is emitted.""" % two["channels"]["pitch"],
      emit=[("the hum alone, at one moment", {"channels": {"follows": hum["channels"]["follows"]}}),
            ("two hums that start together, at one moment", {"channels": {k: two["channels"][k] for k in ("pitch", "harmonicity", "follows")}}),
            ("the two hums, one band's own records", recs(S_TWO, sorted(k for k in S_TWO["features"] if k.startswith("follows_"))[0], 2))],
      change_none="""None shown. Each band's value has a Delta when it moves by %s or more.""" % SET["tolerances"]["follows"],
      pics=[("ev-two-hums.png", """Two hums that start together: the direction each sounding band gives when read alone. The bands
near -40 belong to the stronger hum, on the left; the bands pulled toward zero and beyond hold the other hum as
well.""")],
      audio=[("ev-two-hums.wav", "two hums that start together"), ("ev-two-hums-gen.wav", "the two hums, generated from their Features' own events")]),
 dict(key="tone", title="Tone of each band, and its share", needs="One microphone",
      rec=("yes", "Build"),
      what="""For each band of a source, the frequency of the strongest steady tone in the band, and with it the share
of the band's power that the tone holds. Tone is this page's word; the paper has no term for it. It is emitted only
where one tone holds at least half of its band, so a band of noise has none. It tells a dish that rings, a bird's
whistle or a horn from a hiss at the same place along the ear. A source has one Pitch, and a tone that is not an
overtone of that Pitch is told by nothing else.""",
      how="""The band's sound is taken over a stretch that fits the band: %g divided by the band's width in Hz, in
seconds, never under one reading of %d ms and never over %g s. That is 20 ms at 5,000 Hz, 60 ms at 1,800 Hz and half a
second at 220 Hz. Heard for a shorter time, noise in a narrow band passes for a tone. The strongest line of the band's
spectrum over that stretch is the Tone, and its share is that line's part of the band's power. Under a share of %g
nothing is emitted. A band the source has not held for the whole stretch has no Tone, so a knock is over before its
low bands could have one. Where the source has a Pitch a Tone is emitted all the same; it is then one of the Pitch's
overtones standing alone in its band, and the generators do not use it.""" % (
          NOW["tone_k"], GRID, NOW["tone_t_max"], NOW["tone_share"]),
      matches="""Not looked for in the survey as a Feature of its own; this section has not been checked against the
survey.""",
      generic="""Yes. The half share, the length of the stretch and the widths of the bands are innate settings.""",
      plan="""Build. It was added after the recordings of real places. Generated from the Features without it, a ringing
dish, a bird's whistle and a horn came out as noise at the right level, because none of them is an overtone of a Pitch.
Three weak points. There is one Tone for a band, so a band that holds several tones at once, as the bands of a
two-tone horn do, has no line with half its power and gets none. A tone that slides faster than its band's stretch is
read only in part. And about half of all Tones last a single reading, because their share sits near one half: in the
ring below, %d other bands report a Tone for a reading or two at a time.""" % (len(ring_all) - len(ring_tones)),
      emit_head="""A ring made for this section: two steady tones at 2,250 and 4,750 Hz that die away together, as a
struck dish gives. Neither is an overtone of the other, and the source has no Pitch. Each of the two bands has a
Tone, and with it the share of the band that the tone holds.""",
      emit=[(("the ring, band %s: its Tone, in Hz" % band_hz(int(k[5:]))), recs(S_RING, k)) for k in ring_tones]
           + [("the share of the power of band %s that its Tone holds" % band_hz(int(ring_tones[0][5:])), recs(S_RING, "tone_share_%s" % ring_tones[0][5:])),
              ("the level of the same band: it rises, then falls as the ring dies away", recs(S_RING, "band_%s" % ring_tones[0][5:], 2))],
      change_none="""None shown. A Tone has a Delta when it moves by %d percent or more, and its share when it moves
by %s or more.""" % (round(100 * SET["tolerances"]["tone"]), SET["tolerances"]["tone_share"]),
      wide=[("ev-tone.png", """The ring: its Level, and for each of the two bands that hold a tone the band's level, its
Tone and the Tone's share. The levels fall as the ring dies away; the Tones hold.""")],
      pics=[],
      hear=("""The first clip is the ring as made. The second is generated from the band levels alone: the right level
in the right bands, and a hiss. The third is generated from all the Features, the Tones among them.""",
            [("ev-ring.wav", "the ring"), ("ev-ring-bands.wav", "generated from the band levels alone"),
             ("ev-ring-gen.wav", "generated from all its Features")])),
 dict(key="peaks", title="Resonance peaks of the mouth (not built)", needs="One microphone, and a method this page lacks",
      rec=("later", "Wanted; no working method yet"),
      what="""The two or three lowest resonance peaks of a talker's mouth and throat, which speech science calls
formants, and how they move. They are what listeners follow in vowels and in the glide from a consonant into a vowel.
They are not the same as the Peak of %s: in a voice the channel that stands out most is an overtone of the voice.""" % sec("shape"),
      how="""Not computed. Two methods were tried on recorded vowels. Smoothing the spectrum over a little more than the
spacing of the voice's overtones and picking the lowest peaks named the vowel correctly %s of the time, no better than
the reading that finds overtones. A standard engineering fit (an all-pole fit to the wave) gave %s for a man's voice
and %s for a woman's; picking blindly gives 8 to 9 percent.""" % ("%d to %d percent" % tuple(sorted(round(100 * PK[v]["smooth2"]) for v in ("slt", "bdl"))), pct(PK["bdl"]["fit2"]).replace("%", " percent"), pct(PK["slt"]["fit2"]).replace("%", " percent")),
      generic="""It would be, for any voice.""",
      plan="""Wanted, but not at the price of a method that works only for low voices. Until there is one, the band
levels of %s carry most of what the peaks carry: on the same vowels 8 bands gave %s for the two voices.""" % (sec("bands"), " and ".join(pct(OLDT["speech"][v]["vowels_from_8_band_levels"]["right"]) for v in ("slt", "bdl"))),
      emit_head="""Nothing is emitted. If it were, it would be two or three more Features, each with its own moves.""",
      emit=[],
      change_none="""None.""",
      pics=[]),
 dict(key="glide", title="Glide (rising or falling frequency)", needs="50 ms of the ear's picture",
      rec=("later", "Keep"),
      what="""Frequency moving up or down over time, and how fast: Glide %s, in octaves per second. It is the tilt of a
line in the ear's picture, as Tilt is the tilt of an edge in the camera's picture.""" % fmt(S_WHISTLE["features"]["glide"][0]["from"]),
      how="""A straight line fitted to the source's Center across the 5 ms steps of the last 50 ms. Nothing is reported
before 50 ms of the source have passed, because in the first moments of any broad sound the high channels simply
answer first.""",
      generic="""Yes.""",
      plan="""Keep. With each Feature emitting its own moves a glide is already there: it is one move of Center, and its
Delta gives the size of the change and the time it took. Glide says the rate in one value, and by the paper's rule
more extractors are better. The survey found that components gliding together are not heard as one sound on that
account, so Glide should not become a joining rule.""",
      emit_head="""The whistle slides up one octave in a quarter of a second, which is 4 octaves a second. Its Center is
one move. Its Glide appears in the reading that begins %s in, and holds.""" % ms(S_WHISTLE["features"]["glide"][0]["time"] - S_WHISTLE["start"]),
      emit=[("the whistle's Center", recs(S_WHISTLE, "center")), ("the whistle's Glide", recs(S_WHISTLE, "glide")),
            ("the hum's Glide: it settles at zero", recs(S_HUM, "glide", 2))],
      change_none="""None for Glide: it holds for as long as the whistle slides. What changes is Center (%s).""" % sec("frequency"),
      pics=[("audio-glide.png", "A whistle gliding up, then one gliding down."),
            ("audio-glide-map.png", """Each cell marked by where its sound came from 35 ms earlier: red from the channel
below, blue from the channel above.""")],
      hear=("Every source is a band of noise at its Center. The whistle slides because its Center moves.", [("ev-gen-glide.wav", "generated from Center alone")])),
 dict(key="flutter", title="Flutter (slow rise and fall of loudness)", needs="Half a second of a source",
      rec=("later", "Keep"),
      what="""A regular swelling and fading of a sound's loudness, a few to a few tens of times a second. Two numbers:
Flutter rate %s, in swells per second, and Flutter depth %s, the size of the swing relative to the average.""" % (
          EX["flutter"]["first"]["channels"]["flutter_rate"], EX["flutter"]["first"]["channels"]["flutter_depth"]),
      how="""The source's loudness in 5 ms steps over its last half second is split into its rates of rise and fall. The
rate with the largest swing gives Flutter rate, and the size of that swing gives Flutter depth. Nothing is reported
for a source younger than half a second or with a depth under 0.1.""",
      generic="""Yes.""",
      plan="""Keep. With each Feature emitting its own moves, a swelling sound also shows in its Level: the hiss of the
example sound swells by 4.4 dB four times a second, and its Level emits %d moves in %s s. Flutter says in two values
what such a run is doing. The hiss below swells by only 2.6 dB.""" % (len(hiss_level_moves), round(S_HISS["stop"] - S_HISS["start"], 1)),
      emit_head="""Two Features, which start once the source is half a second old. The true values are 4 and 0.13.""",
      emit=[("a hiss that swells gently: its Flutter rate", recs(EX["flutter"], "flutter_rate", 2)),
            ("its Flutter depth", recs(EX["flutter"], "flutter_depth", 2))],
      change_none="""None shown.""",
      pics=[("audio-flutter-track.png", "Loudness of a hiss over half a second, at four and at six swells a second."),
            ("audio-flutter-spectrum.png", "The same two tracks split into rates. Each peaks at its own rate.")],
      hear=("The gently swelling hiss, and the same generated from its Features' own events.", [("ev-flutter.wav", "the hiss"), ("ev-flutter-gen.wav", "generated")])),
 dict(key="timediff", title="Time difference between the two microphones", needs="Two microphones",
      rec=("yes", "Build; kept in the locus"),
      what="""How much earlier a sound reaches one microphone than the other, in microseconds. With the microphones
12 cm apart it runs from -350, hard left, to +350, hard right. It says where the sound is from the robot, not what the
sound is, so it goes in the locus and not among the sound's features.""",
      how="""Each channel of each microphone is first reduced to what the nerve can follow (%s): the wave itself in
low channels, only the rise and fall of loudness above about 1,200 Hz. In each of the source's channels the right side
is then slid against the left in steps of 2 microseconds. The agreements are added over the channels, weighted by
power, and the shift where they agree best is taken. It is read in each %d ms reading.""" % (sec("harmonicity"), GRID),
      generic="""Yes, for any agent with two microphones. Their spacing sets the range.""",
      plan="""Build. It is the first value to settle, 5 to 15 ms after a sound starts, and it does two jobs: it is the
reading Direction is worked out from, and it is how units are joined into sources (%s). Read %d ms at a time it is
unsteady for noisy sound: the hiss of the example does not move, and its Features of place emit %d events in %s s.
Place should be read over a longer span than the other Features. That is not built.""" % (
          sec("unit"), GRID, S_HISS["events"].get("direction", 0) + S_HISS["events"].get("time_difference", 0), round(S_HISS["stop"] - S_HISS["start"], 1)),
      emit_head="""A Feature of place: its records are locus entries. The true value for the hum is %s. The knock starts
at %d against a true %s because the hum is sounding in the same channels.""" % (
          T["hum"]["time_difference_us"], S_KNOCK["features"]["time_difference"][0]["from"], T["knocks"]["time_difference_us"]),
      emit=[("the hum", recs(S_HUM, "time_difference")), ("the first knock", recs(S_KNOCK, "time_difference", 2))],
      change_head="""The hum's source moves from 40 degrees left to 20 degrees left 0.9 s after it began. Its band pattern
does not change; only its Features of place move. The graph is what is stored after the source has been matched to a
Concept instance: by then its locus has become relational features of that instance.""",
      change=chg("moved", ["time_difference"]),
      pics=[("audio-ears-hum.png", """The hum. Each row is one channel, left against right, at each shift; red is
agreement. Together the rows agree best at about -225: the left microphone hears it first."""),
            ("audio-ears-knock1.png", "The first knock, which sounds on top of the hum. Its rows are paler and agree best to the right of zero.")],
      audio=[("ev-change-moved.wav", "a hum alone that moves at 1.0 s (use headphones)")]),
 dict(key="leveldiff", title="Level difference between the two microphones", needs="Two microphones that differ",
      rec=("yes", "Build; kept in the locus"),
      what="""How much louder a sound is at one microphone than at the other, in decibels. Like the time difference it
says where the sound is from the robot and goes in the locus.""",
      how="""The power of the source's cells at the right microphone over the same at the left, in decibels, in each
%d ms reading.""" % GRID,
      generic="""It needs two microphones that pick up different amounts of the same sound: directional microphones
aimed apart, or a head between them. Here they are directional and aimed 45 degrees to each side.""",
      plan="""Build, and keep it in the locus. It is the cue that works for a steady high tone, and with directional
microphones aimed apart it also tells front from back (%s).""" % sec("direction"),
      emit_head="""A Feature of place. The true value for the hum is %s.""" % T["hum"]["level_difference_db"],
      emit=[("the hum", recs(S_HUM, "level_difference")), ("the hiss", recs(S_HISS, "level_difference"))],
      change_head="""The hum's source moves from 40 degrees left to 20 degrees left.""",
      change=chg("moved", ["level_difference"]),
      pics=[("audio-level-difference.png", "Right minus left level in each channel for the hum on the left, and a knock and the hiss on the right.")],
      hear=("Every source is the same band of noise, louder on one side by its emitted level difference. Use headphones.",
            [("ev-gen-leveldiff.wav", "generated from the level difference alone")])),
 dict(key="agreement", title="Agreement between the two microphones", needs="Two microphones",
      rec=("yes", "Build; already computed"),
      what="""How alike the two microphones' signals are once they are lined up at the best shift, from 0 to 1. It is
near 1 for one clean source and lower when wind, reflections or several sources are mixed in, so it says how far the
time difference can be trusted. It goes in the locus.""",
      how="""It is the height of the peak that gives the time difference (%s), divided by what two identical signals
would give.""" % sec("timediff"),
      generic="""Yes, for any agent with two microphones.""",
      plan="""Build. It is already computed on the way to the time difference, and the page uses it itself: a unit is
only joined to a source by place when its Agreement is at least 0.3. In the ten recordings of real places its middle
value runs from %s to %s, against nearly 1 in the example sound.""" % (
          min(r["stats"]["median_agreement"] for r in ALLX["real"] if r["stats"]["median_agreement"] is not None),
          max(r["stats"]["median_agreement"] for r in ALLX["real"] if r["stats"]["median_agreement"] is not None)),
      emit_head="""A Feature of place. The knock sounds on top of the hum, so its two sides are less alike.""",
      emit=[("the hum", recs(S_HUM, "agreement")), ("the first knock", recs(S_KNOCK, "agreement", 2))],
      change_none="""None shown. The picture shows a rushing sound 30 degrees to the right, in calm air and then in wind
that differs at the two microphones and is as loud as the sound itself. Read over the whole sound, the time difference
is the same (%d) and Agreement falls from %s to %s. The wind is already blowing when this example begins. It was
made with the earliest version of this page, in which such sound had no start and no source followed it.""" % (agr["calm"]["time_difference"], agr["calm"]["agreement"], agr["wind"]["agreement"]),
      pics=[("audio-agreement.png", "Left against right at each shift, added over channels, in calm air and in wind.")],
      audio=[("rush-calm.wav", "in calm air"), ("rush-in-wind.wav", "in wind")]),
 dict(key="direction", title="Direction, and the direction each band gives", needs="Two microphones and their spacing",
      rec=("yes", "Build; a fixed rule from the microphone spacing"),
      what="""The direction of a sound from the robot's head, in degrees: 0 is straight ahead, positive is to the
right. It is the main entry of the locus. The paper says each feature "is mapped to a specific location in space,
relative to the agent" so that features at one place can be bound together; for a sound that location is its
direction. By the author's ruling on the visual side, direction is not a feature: once the source is matched to a
Concept instance it is a relationship to self. The locus also carries the direction each band gives when read
alone.""",
      how="""From the time difference, by a fixed rule: the angle whose sine is the time difference times the speed
of sound, divided by the spacing of the microphones. It is the same kind of step as the stereo camera's, which turns
the shift between its two pictures into Range by a rule fixed by the spacing of its two imagers. For the bands, the
same comparison is read in each band's channels alone. Two microphones on a line cannot tell front from back or up
from down by time: 40 degrees and 140 degrees to the right give the same time difference. With directional
microphones aimed apart, as here, the level difference tells them apart. Turning the head does too.""",
      generic="""The rule has the spacing of the microphones in it, which is a fact about one body, as the camera's
rule has the spacing of its imagers. Any agent with two microphones can use the same rule with its own spacing.""",
      plan="""Build. The survey found that animals learn and re-learn the pairing of the two differences with places,
which would argue for leaving the angle to be learned. But that is a finding about heads that grow, and the robot's
spacing does not change. The paper asks for a location relative to the agent so that features can be bound together,
depth is already taken from the stereo camera by the same kind of rule, and neither robot's microphone hardware
supplies a usable direction (table below). The direction of each band is what keeps one voice apart from another:
in the first build, with two talkers standing apart, sorting by it left one talker %s stronger than the other
(<a href="#talkers">several talkers</a>).""" % ("%+.1f dB" % ALLX["talkers"]["cases"][0]["by_direction_in_each_band"]["after_db"]),
      emit_head="""Features of place. First the hum alone, which is truly at -40: its Direction, and the direction one of
its bands gives. Then the two hums that start together (%s), one at -40 and a weaker one at +30: one unit, one Direction
in between, and bands that point two ways. For those, the values all the bands hold at one moment are shown.""" % sec("follows"),
      emit=[("the hum's Direction", recs(S_HUM, "direction")), ("the direction its band from %s gives" % band_hz(7), recs(S_HUM, "direction_band_7", 2)),
            ("two hums that start together, at one moment", {"locus": {k: two["locus"][k] for k in ("direction", "agreement", "direction_by_band")}})],
      change_head="""The hum's source moves from 40 degrees left to 20 degrees left 0.9 s after it began.""",
      change=chg("moved", ["direction"]),
      pics=[("audio-direction-map.png", "Seen from above. Gray lines: where each source is. Dots: the angle worked out from the time difference."),
            ("audio-turn-map.png", """After the head has turned 20 degrees to the right, every sound is 20 degrees further
left. That shared shift is own movement, as whole-view flow is for sight (section 13).""")],
      hear=("Every source is the same band of noise, placed between left and right by its emitted Direction. Use headphones.",
            [("ev-gen-direction.wav", "generated from Direction alone"), ("ev-gen-by_band.wav", "bands and Pitch, each band at its own direction")]),
      after=HARDWARE),
 dict(key="durations", title="Durations (no extractor)", needs="The times of events",
      rec=("yes", "No extractor; every record carries one"),
      what="""How long a sound lasted, how long a value held, how long a change took, how long a silence was. With fixed
slices these need extractors of their own. Here none does. Every record says how long its hold or its move lasted. By
the author's ruling the duration on a Delta is the time the change took: a Delta is made from a move and carries the
move's duration.""",
      how="""Nothing is measured. A hold's duration is how long the value held; a move's is how long the change took.
Each Feature keeps its own times: over the same half second Level may hold while one band moves three times. The times
of holds and moves are placed to the %d ms of a reading, or to 5 ms for the Pitch and for the band levels of a source
without a Pitch; the start and the stop of a sound are placed to 5 ms.""" % GRID,
      generic="""Yes.""",
      plan="""No extractor. Two things follow. First, the durations are only as good as the times, which is 5 to %d ms here.
Second, a time between two different Features, or between two sources, is on no record: the delay from a burst to the
start of voicing (%s), or the time from one knock to the next. It is the difference between the times of two records.
Between two sources it is the time between two Contexts on the Episodic Timeline, and the paper says those
relationships "are merely before / after, not a specific amount of time". Whether the timeline should carry the time
is a question for the paper, not for an extractor.""" % (GRID, sec("ev_voicing")),
      emit_head="""The four footfalls of a walker, 0.4 s apart. The gaps between their starts are %s s, and each footfall
lasts about %s s. The Level of the first two: every record carries its own time and duration.""" % (
          ", ".join(str(g) for g in knock_gaps), round(walk["stops"][0] - walk["starts"][0], 3)),
      emit=[("first footfall: its Level", recs(walk["footfalls"][0], "level", 3)), ("second footfall: its Level", recs(walk["footfalls"][1], "level", 3))],
      change_none="""Every graph on this page shows one: the <code>duration</code> on each <code>PropertyTransformNode</code> is the time that change took.""",
      pics=[("audio-duration.png", "How long each sound of the example lasted, for the five that ended inside the two seconds."),
            ("audio-interval.png", "The time since the previous footfall, for an even walk and for one whose third step comes late.")],
      audio=[("walker.wav", "even walk"), ("walker-uneven.wav", "third step late")]),
 dict(key="approach", title="Approach and distance", needs="Level over several sounds",
      rec=("later", "No distance extractor; approach from Level"),
      what="""Whether a source is coming closer, and how far away it is.""",
      how="""Two microphones give no direct reading of distance. What they give is Level, which rises 6 dB for each
halving of distance. A Level that is higher at each new start with nothing else changing is what an approaching source
looks like. It can raise saliency in the way visual looming does. Distance itself would need the source's own strength,
or a room: the further the source, the larger the share of its sound that arrives by reflection.""",
      generic="""The approach signal, yes. Distance from reflections depends on the room.""",
      plan="""No distance extractor to begin with. Approach is carried by Level and by Direction. Each footfall below is a
source of its own; whether two footfalls are instances of one Concept is for matching to decide.""",
      emit_head="""Something walks toward the robot: four footfalls, each nearer and further round to the front (%s). The
Level each one starts at is %s: higher at every step. In the first build Level was one average over a footfall's whole
length, and it did not rise at every step.""" % (
          ", ".join("%s m" % t["distance"] for t in walk["true"]), ", ".join(str(f["features"]["level"][0]["from"]) for f in walk["footfalls"])),
      emit=[("the second footfall: its Level", recs(walk["footfalls"][1], "level", 2)), ("the fourth footfall: its Level", recs(walk["footfalls"][3], "level", 2))],
      change_none="""None shown: the footfalls are separate sources, so there is no Transform between them until matching
has made them instances of one Concept.""",
      pics=[("audio-approach-map.png", "The angle of each footfall, true (gray) and worked out from the time difference (dots).")],
      audio=[("walker.wav", "four footfalls coming closer")]),
 dict(key="echo", title="Echoes: the first arrival decides", needs="Two microphones, a room",
      rec=("later", "Add when the simulation has a room"),
      what="""In a room every sound arrives again from the walls a few milliseconds later, from other directions. Only
the first arrival comes straight from the source.""",
      how="""The time difference is read in the first few milliseconds after a start, before the reflections arrive,
and what arrives just after counts for less.""",
      generic="""Yes. The length of the window is an innate setting.""",
      plan="""Add once the simulation has room acoustics. It fits well: the reading is anchored to the start of the
sound.""",
      emit_head="""A knock whose true time difference is %s, with one reflection %d ms later whose own is %s. The same
locus read two ways.""" % (T["knocks"]["time_difference_us"], ech["echo_delay_ms"], ech["echo_true"]["time_difference_us"]),
      emit=[("the knock, read from its first 6 ms", {"locus": ech["first_6_ms"]}),
            ("the same knock, read from 14 ms after it began", {"locus": ech["from_14_ms_on"]})],
      change_none="""None. This is about when the time difference is read, not about a value that changes.""",
      pics=[("audio-echo.png", """The best shift between the microphones in successive 6 ms windows. For the knock alone it
stays near its true value. With the reflection it swings to the reflection's side once the reflection outweighs the
dying knock.""")],
      audio=[("knock-with-echo.wav", "a knock and its reflection")]),
]

assert [x["key"] for x in SECTIONS] == ORDER
for x in SECTIONS:
    x["n"] = N[x["key"]]

SALIENCE = [
 dict(key="rarity", title="Rarity and change", needs="A few seconds of the ear's picture",
      what="""A sound that differs from what has been heard in the last few seconds. Like visual change and onset it is
not a feature of the sound. It is a signal that raises saliency.""",
      how="""Each channel's response shrinks with use and recovers over about 1.5 s of elapsed time. A repeated sound
drives channels that are already tired; a different sound drives rested ones. The share of its full response that a
source still gets is its saliency.""",
      generic="""Yes. The recovery time is an innate setting.""",
      plan="""Build into saliency, with its weight as a setting. No Feature is added.""",
      emit_head="""A salience value for each sound. The same knock five times, then a higher one, then the first kind again.""",
      emit=[("the fifth knock of the same kind", {"salience": resp[4]}), ("the sixth, a different knock", {"salience": resp[5]}), ("the seventh, the first kind again", {"salience": resp[6]})],
      change_none="""None. Saliency says where to look; it is not a value that is matched or predicted.""",
      pics=[("audio-rarity.png", "The share of its full response that each knock gets. It falls with repetition and jumps back for the knock that is different.")],
      audio=[("knocks-with-odd-one.wav", "eight knocks, the sixth different")]),
 dict(key="own", title="Own sounds", needs="The robot's own Actions",
      what="""Sounds the robot makes itself: footfalls, motors, its body brushing things. They reach its own
microphones with every step, louder than most of what comes from the world.""",
      how="""No extractor of its own. Own sounds become sources like any others. What sets them apart is that they
start at a fixed delay after the robot's own Action. In the example each of the robot's %d footfalls starts %d ms
after a step command.""" % (own["own_count"], own_units[0]["after_step_command_ms"]),
      generic="""Yes, where the Actions are known.""",
      plan="""Two things, following the survey. First, lower the saliency of all sound while the robot is moving, which
is what animals do with no training. Second, leave the particular sound of each Action to prediction: a start at a
fixed delay after an Action is something prediction from Action should come to expect.""",
      emit_head="""Nothing that is emitted says whose sound it is. The robot's first own footfall starts %d ms after the
step command; the time of its start is all that ties it to the Action.""" % own_units[0]["after_step_command_ms"],
      emit=[("the start of the robot's first own footfall", {"time": own_units[0]["start_s"], "event": "start"})],
      change_none="""None.""",
      pics=[("audio-own.png", """A hum, another walker's knocks, and the robot's own footfalls. The white lines are its step
commands; each is followed by a low thud."""),
            ("audio-own-left.png", "What is left when the sounds that begin within 60 ms after a step command are set aside.")],
      audio=[("own-footfalls.wav", "hum, a walker, and the robot's own steps")]),
]


def players(items):
    return ' '.join('<span>%s <audio controls preload="none" src="snd/%s"></audio></span>' % (label, f) for f, label in items)


def listen(items, lead="Listen:"):
    return '<p class="listen">%s %s</p>' % (lead, players(items))


def figures(pics, wide=False):
    if not pics:
        return ''
    cls = "pics three" if len(pics) == 3 else "pics"
    style = ' style="grid-template-columns:1fr"' if wide else ''
    return '<div class="%s"%s>' % ("pics" if wide else cls, style) + '\n'.join('<figure><img src="img/%s" alt=""><figcaption>%s</figcaption></figure>' % (f, c) for f, c in pics) + '</div>'


def section(sec, numbered=True):
    head = ('<h2 id="f%d">%d. %s</h2>' % (sec["n"], sec["n"], sec["title"])) if numbered else ('<h3 id="s-%s">%s</h3>' % (sec["key"], sec["title"]))
    out = ['<!-- ================================================================ -->', head, '<dl>']
    for dt, dd in (("What it is", sec["what"]), ("In humans and animals", ev(sec["key"], "animals")), ("How it is extracted here", sec["how"]),
                   ("Same as in animals?", sec.get("matches") or ev(sec["key"], "matches")), ("Generic?", sec["generic"]),
                   ("Innate or learned", ev(sec["key"], "innate")), ("In our plan", sec["plan"])):
        out.append('<dt>%s</dt><dd>%s</dd>' % (dt, dd))
    out.append('</dl>')
    out.append('<!--json-start--><p class="jsonhead"><b>What the extractor emits.</b> %s</p>\n%s<!--json-end-->' % (
        sec["emit_head"], pre_text(commented(sec["emit"])) if sec["emit"] else ''))
    if "change" in sec:
        out.append('<!--delta-start--><p><b>What a change looks like.</b> %s</p>\n%s<!--delta-end-->' % (sec["change_head"], pre_text(graph(sec["change"]))))
    else:
        out.append('<!--delta-start--><p><b>What a change looks like.</b> %s</p><!--delta-end-->' % sec["change_none"])
    if sec.get("hear"):
        out.append(listen(sec["hear"][1], '<b>Hear what was extracted.</b> %s<br>' % sec["hear"][0]))
    if sec.get("audio"):
        out.append(listen(sec["audio"], "A different sound from the one above, made for this section's example of a change:" if sec.get("hear") else "Listen:"))
    if sec.get("wide"):
        out.append(figures(sec["wide"], wide=True))
    out.append(figures(sec["pics"]))
    if sec.get("after"):
        out.append(sec["after"])
    return '\n'.join(out)


def table(head, rows, cls=None):
    """rows: lists of cells; cls: optional css class for the last cell of each row."""
    body = []
    for k, r in enumerate(rows):
        cells = ['<td>%s</td>' % c for c in r[:-1]] + ['<td%s>%s</td>' % (' class="%s"' % cls[k] if cls else '', r[-1])]
        body.append('<tr>%s</tr>' % ''.join(cells))
    return '<table>\n<tr>%s</tr>\n%s\n</table>' % (''.join('<th>%s</th>' % h for h in head), '\n'.join(body))


H2 = '<h2 style="border:0;margin-top:1.5rem">%s</h2>'
SP, TK, GN, RL, NZ = ALLX["speech"], ALLX["talkers"], ALLX["generate"], ALLX["real"], ALLX["noise"]
WS, WT = WH["steps"]["single"], WH["steps"]["two"]


def words(cell, order, sep=", "):
    """The share of the spoken words the recognizer got, for each voice in turn."""
    return sep.join(pct(cell[g]["words"]) for g in order)


def got(who, step):
    h = WH["examples"][who]["heard"][step]
    return "%d of %d" % (h["right"], h["words"])
w_, m_ = SP["slt"], SP["bdl"]
rt = EX["round_trip"]
missing = {m["feature"]: m for m in EV.get("_missing", [])}
TOL = SET["tolerances"]
rumble = NZ["a low rumble, 100 to 400 Hz"]
first_knock_start = SRC["knock 1"]["start"]


def two_of(key, f=str):
    return "%s and %s" % (f(w_[key]), f(m_[key]))


def rng(key, f=str):
    a, b = sorted((w_[key], m_[key]))
    return f(a) if a == b else "%s to %s" % (f(a), f(b))


# ---------- the opening of Part 2 ----------
GO = {v: ALLX["generate"][v]["own events"] for v in ("slt", "bdl")}       # speech, each Feature emitting its own events
NZ = ALLX["noise"]
event_rows = [
    ["Start", "The Feature appears: its sound begins, a band becomes audible, a Pitch is found", "A record: a hold or a move"],
    ["A move begins", "A reading lies outside the tolerance of the value held, or off the straight line of the move before", "A move. The hold or move before it ends"],
    ["A move ends", "The straight line no longer fits, and the value stays within its tolerance", "A hold"],
    ["Stop", "The Feature is absent from a reading: its sound has ended, the band has fallen silent, the Pitch is gone", "Nothing. The last record ends"],
]
settle_rows = [
    ["Time difference and Direction", "5 to 15 ms; 40 ms for high-pitched noise"], ["Level difference, Agreement", "10 ms"],
    ["Rise time", "As long as the rise: 10 to 20 ms here"], ["Spread and Peak", "15 to 30 ms"], ["Pitch", "Four of its periods, by its rule: 20 ms at 200 Hz, 40 ms at 100 Hz"],
    ["Harmonicity", "15 to 75 ms"], ["Center", "40 to 50 ms"], ["Level", "50 to 100 ms"], ["Glide", "50 ms"], ["Flutter", "Half a second"],
]
tol_rows = [
    ["Level", "%g dB" % TOL["level"]], ["Level of one band", "%g dB" % TOL["band"]], ["Center, Peak", "%d percent" % round(100 * TOL["center"])],
    ["Pitch", "%d percent" % round(100 * TOL["pitch"])], ["Spread", "%g octave" % TOL["spread"]], ["Harmonicity", "%g" % TOL["harmonicity"]],
    ["How far a band follows the Pitch", "%g" % TOL["follows"]],
    ["Glide", "%g octave a second" % TOL["glide"]], ["Direction", "%g degrees" % TOL["direction"]], ["Time difference", "%g microseconds" % TOL["time_difference"]],
    ["Level difference", "%g dB" % TOL["level_difference"]], ["Agreement", "%g" % TOL["agreement"]],
]
change_rows = [
    ["When a Feature emits (%s)" % sec("startstop"),
     "Once every tick of 0.1 s, every Feature of a sound together. Then, in the first build, at the sound's own events, still together",
     "Each Feature on its own: when it starts, when it has moved by its tolerance, when it stops. A move says how long it took",
     "A fixed slice dilutes a short sound and cuts at arbitrary moments. Shared cuts lost words: a speech recognizer got %s of the words, against %s now" % (wsay("events"), wsay(OWN))],
    ["Source (%s)" % sec("unit"),
     "The channels whose level rose together (a unit)",
     "Everything sounding at one place: the units that start there, and the sound no start claimed for as long as it goes on there. Sound that is there when the ear is switched on starts then",
     "Units mixed talkers and held too little. Steady sound such as rain had no start and was held by nothing. A soft sound trailing a loud one was dropped"],
    ["Level in each band (%s)" % sec("bands"),
     "Not there. Three numbers stood for the whole pattern: Center, Spread and Peak",
     "The level in each of %d bands, each a Feature of its own, read at every 5 ms step where the source has no Pitch" % SET["bands"],
     "Three numbers cannot tell one vowel from another. One level every %d ms lost the pulses of a creaky voice and the swing of a siren" % GRID],
    ["Pitch (%s)" % sec("pitch"),
     "Read once in each slice of time, from that slice alone: 0.1 s, later %d ms" % GRID,
     "Read at every 5 ms step over four of its own periods, each channel first moved earlier by the time the ear holds it back",
     "A low note was read an octave high, a sliding voice was read late, and the Pitch ran about 10 ms behind the levels"],
    ["Harmonicity (%s)" % sec("harmonicity"), "Read from the same slice as the Pitch", "Read from the same four periods as the Pitch", "It is the same measurement"],
    ["Which bands follow the Pitch (%s)" % sec("follows"),
     "Not there",
     "For each band, how much of it repeats at the Pitch, followed to a tenth",
     "It says which bands of a voice are voiced and which are breath or hiss. Followed to three tenths at first, it kept the low first reading at a voice's onset, and noise was made where the voice has none"],
    ["Tone of each band, and its share (%s)" % sec("tone"),
     "Not there",
     "The strongest steady tone of a band, where it holds at least half the band's power",
     "A ringing dish, a bird's whistle and a horn are not overtones of a Pitch, and came out as noise"],
    ["Direction, and the direction each band gives (%s)" % sec("direction"),
     "Not there. Only the time difference and the level difference between the microphones",
     "A direction in degrees, worked out from the time difference and the spacing of the microphones, for the source and for each band",
     "The direction each band gives sorts two talkers better than one direction for the whole sound (<a href=\"#talkers\">check 3</a>)"],
    ["A later sound lying over a source (%s)" % sec("startstop"),
     "Every Feature skipped the reading if the later sound lay over any part of the source",
     "In the recordings of real places a band is skipped only where the later sound lies over that band. The made-up sounds and the speech still use the earlier rule",
     "In real places sounds overlap most of the time: one source of a stairwell was read in 77 of its 492 readings"],
    ["Voicing begins or ends; the band pattern changes (%s, %s)" % (sec("ev_voicing"), sec("ev_change")),
     "Each was an event of its own when one event cut every Feature",
     "No event of their own: the Pitch starts or stops, and each band moves",
     "With each Feature emitting on its own they are already told"],
    ["Rise time (%s)" % sec("startstop"),
     "Emitted with a sound's start, and used when sound is generated",
     "Still emitted; no longer used when sound is generated",
     "The band levels read at every 5 ms step already carry the rise"],
]
changed = H2 % 'What has changed since the earliest version' + '''
<p>This part has been built three times, and then changed by ear. The earliest version (20 December) cut sound into
ticks of 0.1 s and read every Feature of a sound once a tick. The next (21 December), which the rest of this page
calls the first build, dropped the tick: a sound was cut at its own events, and every Feature was read once for each
span between two of them. The third (21 December) is the author's design: each Feature starts, holds, moves and stops
on its own. Since then (22 to 24 December) sound was
generated from what the extractors emit and held against the recording, by ear and by measurement, on twelve sounds:
four made-up sounds, six recordings of real places and two voices. Each loss was traced to the extractors, to the
simulated ear or to the generators before anything was changed. This page shows the extractors as they stand after
that. The table lists every change to an extractor since the earliest version.</p>
''' + table(["What", "Before", "Now", "Why it was changed"], change_rows) + '''
<p><b>Unchanged since the earliest version:</b> Level, Center, Spread and Peak, Glide, Flutter, the time difference and the
level difference between the microphones, Agreement, Durations, Approach, Echoes, and saliency. <b>Still not
built:</b> the resonance peaks of the mouth (%(sec_peaks)s).</p>
<p><b>Tried and taken out.</b> A tone played at the Peak, which the Tone replaced. The Pitch read over 60 ms
throughout, which lost the Pitch where a voice moves fast. And three single rules from the last rounds, none of which
gave a gain beyond the sound it was found in: a Pitch told while a later sound lies over the source, a held value told
at the middle of its hold, and, in the generators, the noise made for a band kept out of the other bands.</p>
<p><b>The generators changed too.</b> They are a test of the extractors and not part of them
(<a href="#generate">the other way round</a>). A move of the Pitch is now played as a slide and not as steps. The mix
of tone and noise in each band is checked by listening to the result, as the levels already were. A source's tone is
kept running for 30 ms on either side of a stretch with a Pitch, so that the sound does not dip where the tone takes
over from noise. And a source off to one side is no longer made up to 3 dB too loud.</p>
<p><b>What it came to.</b> Counted as differences a listener could hear between a recording and the sound generated
from its Features, the twelve sounds together stood at 154 when each Feature first had its own events and stand at 61 now.
Eight further sounds were kept aside and never studied, so that no change could be fitted to them: four recordings of
real places and four sentences from two other voices. They went from 305 to 97. The clips of each step for the twelve sounds are on a page of their own,
<a href="sound-step-comparisons.html">sound step comparisons</a>. What is still lost is listed at the end of
<a href="#generate">the other way round</a>.</p>
''' % dict(sec_peaks=sec("peaks"))
intro = '''<h1 id="hearing">Part 2. Candidate auditory features</h1>

<p>This part does for the robot's two microphones what the first part does for its camera. It has no ticks: each
Feature of a sound emits on its own, when it starts, when it moves and when it stops. It walks through %(count)d
things, most of them taken from what the hearing system of humans and animals extracts from sound: which sound a
Feature belongs to, when a Feature emits, and the Features themselves. For each it says what it is, where and how
humans and animals extract it, how it is computed here, what the result looks and sounds like on an example, and what
the studies say about whether it is present before any experience of sound. After that come
<a href="#saliency">saliency for hearing</a>, three checks on real sound (<a href="#real">recordings of real
places</a>, <a href="#speech">speech</a>, <a href="#talkers">several talkers at once</a>), and
<a href="#generate">the other way round</a>: generators that turn what was emitted back into sound, speech
included.</p>

<p class="note"><b>How to read the evidence.</b> %(evidence_note)s Entries on speech come from a second, smaller review
of what a listener must take from sound for speech to be understood, in
<code>research/egocentric-perception/speech-survey/</code>, and entries on time from a third, in
<code>research/egocentric-perception/time-survey/</code>.</p>

<p class="note"><b>What the paper says about auditory extractors.</b> It names two auditory types: "frequency,
harmonicity". Everything else it says about extractors applies here as it does to sight: they may be compounded, and
"the more that are available, the better". Nothing below is left out for being redundant.</p>

<p class="note"><b>Words that are this page's and not the paper's.</b> Unit and source (which cells of the ear's
picture belong to one sound), joining rule, event (a moment at which a Feature emits), hold and move (what a Feature
does between two of its events), reading (one measurement of a Feature, %(grid)d ms long), step (one 5 ms step of
the ear's picture), tolerance, Tone, and every feature name except frequency and harmonicity. "First build" means the
earlier form of this part, in which one event cut every Feature of a sound at the same moment; where a measurement was
made with it and has not been repeated, the text says so.</p>

%(changed)s

''' + H2 % 'The example sound' + '''
<div class="pics">
<figure><img src="img/audio-scene-wave.png" alt=""><figcaption><b>What the two microphones record.</b> Two seconds of
sound made by the script beside this page, so every pitch, time and direction is known exactly.</figcaption></figure>
<figure><img src="img/audio-scene.png" alt=""><figcaption><b>The ear's picture of it.</b> The same two seconds split
into 40 frequency channels (%(sec_bands)s). Time runs left to right, frequency bottom to top, bright is loud.</figcaption></figure>
</div>
<p>The example holds four sounds: a <b>hum</b> at 200 Hz with ten overtones, 40 degrees to the left and 2 m away; four
<b>knocks</b>, 30 degrees to the right and 3 m away; a <b>whistle</b> gliding from 1,500 to 3,000 Hz, straight ahead at
2.5 m; and a <b>hiss</b> between 3,000 and 6,000 Hz that swells four times a second, 70 degrees to the right at 2 m.</p>
%(listen)s
<p>The robot is given two directional microphones 12 cm apart, each aimed 45 degrees to its own side. There is no
room: each sound reaches each microphone once, delayed by the length of its path and weakened by distance and by how
far off the microphone's axis it lies. These settings are made up for the examples. The extractors and generators are
in <code>audio_events.py</code> and <code>current_audio_extractors.py</code> in the same folder, written by the simplest
method that shows the idea, and every
record, number and sound in the sections below was computed with them by <code>make_event_examples.py</code>. The
example is made up so that the right answer is known; what the same extractors do with sound that was not made for
them is in the checks after the sections.</p>

''' + H2 % 'Four ways hearing differs from sight here' + '''
<ul>
<li><b>The ear's surface is laid out by frequency, not by direction.</b> In the camera, where a point falls on the
sensor is its direction. In the ear, where a sound falls on the sensor is its frequency, which is a feature of the
sound. Direction has to be worked out by comparing the two microphones.</li>
<li><b>Sound has no frames.</b> A camera delivers pictures. A microphone delivers a pressure 16,000 times a second,
and nothing in it marks where one moment's sound ends and the next begins. The extractors have to find those places
themselves, which is what the events below are.</li>
<li><b>Sounds add up; they do not hide each other.</b> A near surface hides a far one. A new sound is laid on top of
the ones already there, and both go on.</li>
<li><b>The robot makes sound itself.</b> Its own footfalls and motors reach its microphones with every Action
(<a href="#s-own">own sounds</a>, under saliency).</li>
</ul>

''' + H2 % 'Events in place of ticks' + '''
<p>On the grid a tick was one turn of the game, and every extractor emitted once a tick. A robot's world has no
turns. Cutting sound into fixed slices, of 0.1 s for instance, dilutes short sounds (read over such a slice the first
knock is %(knock_tick)s dB; its own first %(grid)d ms read %(knock_own)s), cuts sounds at arbitrary moments, and can
say of a start only that it lay somewhere in a slice. Here an extractor emits when something happens, and says when.
The author has agreed that ticks are event driven, has ruled that a Delta carries a duration and that the duration is
the time the change took, and has described the form used below: each feature has its own start and stop events, and
they overlap. How the extractors do it is this page's proposal.</p>
<p><b>Each Feature has its own events.</b> A Feature of a sound starts, holds, moves and stops on its own
(%(sec_events)s). Between two of its events it either holds one value or moves in a straight line from one value to
another. What it emits is a record of that hold or move: when it began, how long it lasted, where the sound was, and
the value.</p>
%(events)s
<p><b>Why not one event for the whole sound.</b> The first build of this page did that: one event of a source cut
every one of its Features at the same moment, and each Feature got one value for the span up to the next event. Speech
showed what that loses. A speech recognizer used as a stand-in listener got %(w_first)s of the words of speech
generated from Features cut that way. It gets %(w_own)s when each Feature emits its own events, and %(w_rec)s from the
recorded sentences (<a href="#generate-words">the generators</a>). The Features of a sound do not change together.
Across the "r" and "ai" of the word "trail", Level and Pitch hold for about a fifth of a second while one band rises
by 10 dB. A shared cut either misses the band or emits everything again.</p>
%(speech_pic)s
<p><b>The tolerance takes the place of the tick length.</b> A Feature emits a move only when its value has gone at
least its tolerance from where it was. Frequencies are compared by ratio, so the same tolerance serves a low hum and a
high hiss.</p>
%(tol)s
<p><b>Readings.</b> In this simulation most Features are read %(grid)d ms at a time, and their events fall on those
readings. Listeners hear two sounds closer than that as one pattern and not as an order, and soon after a sound begins
the hearing cortex merges two starts closer than 20 to 40 ms. The %(grid)d ms is a setting, and one grain for every
Feature was this page's shortcut. Two Features no longer use it: the Pitch is read at every 5 ms step over four of its
own periods (%(sec_pitch)s), and where a source has no Pitch the level of each band is read at every 5 ms step over a
stretch that fits the band (%(sec_bands)s). Place still needs a longer reading for noisy sound (%(sec_timediff)s). How
much sound each value needs before it settles, measured on the example sounds with the %(grid)d ms readings, counting
from the start of a sound:</p>
%(settle)s
<p><b>How often that is.</b> The steady hum of the example emits %(hum_n)d events in its 1.9 s: a start and a stop
for each of its %(hum_feats)d Features, and the moves between. Most of the moves come from the share of each band that
follows the Pitch, which is followed to a tenth (%(hum_follows)d events), and from the band levels (%(hum_band)d). One talker emits
about %(sp_own)s events a second over all Features, %(sp_band)s of them from the band levels
(<a href="#generate-count">the generators</a>). Steady noise is not quiet: a steady hiss emits %(nz_hiss)s events a
second and a low rumble %(nz_rumble)s, where the first build's rule gave them %(nz_old)s events in ten seconds
(<a href="#real">real recordings</a>).</p>
<p><b>What a tick is now, and what a FeatureGroup is.</b> Both are open. In the first build a tick was the step from
one event to the next, and the Features of a source between two of its events were one FeatureGroup. With each Feature
emitting on its own there are many more events and they are not shared. The paper says every change in the Concepts
present or the relationships between them creates a new Context, and that Features are bound into a FeatureGroup
"based on their spatiotemporal locus". Every record here carries a time, a duration and a place, which is what such
binding needs. How it is done is for the author to settle; this page does not do it. The graphs in the sections below
still draw one FeatureGroup before a change and one after it, holding the Features shown, so that each Delta has its
two ends.</p>

''' + H2 % 'The shape of what is emitted' + '''
<p>What an extractor emits is a <b>record of one Feature</b>: one hold or one move. <code>time</code> stands where
<code>tick</code> stood: the moment the hold or move began, in seconds on the sensor's clock. <code>duration</code> is
how long it lasted. <code>channels</code> holds the Feature and its value: one number where it held, <code>from</code>
and <code>to</code> where it moved. <code>locus</code> holds where the sound was at that moment. Nothing in a record
names a Concept: extractors run before matching and know nothing of Concepts. The field names <code>channels</code> and
<code>locus</code> are the experiment platform's; its record held every Feature of one FeatureGroup, and this one holds
one Feature. The feature names (level, band_7, center and so on) are this page's own; the paper names only frequency
and harmonicity.</p>
<p><b>The locus.</b> The paper says each feature "is mapped to a specific location in space, relative to the agent",
and that features are bound into a FeatureGroup "based on their spatiotemporal locus". For a sound that location is
its direction, and the time is the time of the record. The locus is not a feature of the sound: it is not matched on.
Its entries are Direction, the two readings Direction is made from (the time difference and the level difference
between the microphones), Agreement, which says how far those readings can be trusted, and the direction each band
gives when read alone. Each of them starts, holds, moves and stops like any Feature, and its record has the value in
the locus itself.</p>
<p><b>Relationships come later, and no extractor emits them.</b> By the author's ruling, where a thing is from the
robot is a relationship to self. A relationship joins two Concept instances, so it can only be made after the sound
has been matched to one: the Context step makes it from the loci of the two instances, here the sound and the robot's
own body. One is shown below the records so that the path is clear.</p>
%(shape_json)s
<p><b>A Delta carries a duration, and it is the time the change took.</b> "What a change looks like" in each section
is the stored graph in ROC's form, as explained in the box on Transforms and Deltas above, with one addition. By the
author's ruling a Delta holds three things: the type of the Feature, the change in its value, and how long the change
took. A Delta is made from a move: the move's <code>to</code> minus its <code>from</code>, and the move's duration. A
Feature that held has no Delta. Where a Feature makes several moves in a row around a change, the graphs below draw
them as one Delta: the change from the FeatureGroup before to the one after, and the time from the beginning of the
first move to the end of the last. In ROC's form the duration is one more field on the
<code>PropertyTransformNode</code>; ROC itself has no such field. The duration names no tick, no Concept and no
instance, so a Transform can still be used anywhere. How long a value held before it changed is not on the Delta: it is
the duration of the hold's own record. In the example below the Pitch took %(dur_pitch)s to rise.</p>
%(delta_json)s
<p><b>The empty Transform.</b> A source in which nothing changed from one Context to the next still gets a Transform,
with no Deltas in it. The first knock starts at %(knock_start)s s. The hum's Features all hold across that moment.</p>
%(empty_json)s

''' + H2 % 'Hearing what an extractor extracted' + '''
<p>A picture of a wave does not show what an extractor did with it. So the sections below also turn the extractors'
output back into sound, in two ways.</p>
<ul>
<li><b>Cut out.</b> The part of the recording that lies in one source's own cells of the ear's picture: each channel is
switched on only where the source has cells, and the channels are added up again. This is what the extractor counts
as that source.</li>
<li><b>Generated.</b> Sound made from nothing but the records, by generators that are the extractors run backward: one
for each Feature. A noise, a stack of overtones at the Pitch and, where the source has no Pitch, a tone for each band
that has a Tone are passed through the ear's own filters, and each band is turned up or down until it has the level its records call for at each
moment, through every hold and every move. In a feature's own section only that feature's generator is used and
everything else is set the same for all sources, so what is heard is what that one feature carries. <a href="#generate">The last section</a> does this for
speech.</li>
</ul>
%(hear)s
<p>As a check, the generated sound was put through the extractors again. The generated hum measures Level %(rt_level)s
(emitted %(em_level)s), Center %(rt_center)d (%(em_center)d), Pitch %(rt_pitch)s (%(em_pitch)s) and time difference
%(rt_td)d (%(em_td)d). Left and right in every clip are the two microphones, so direction is only audible on
headphones. In the PDF each player is a box that holds its clip.</p>

''' + H2 % 'Summary of the auditory features' + '''
<table>
<tr><th>#</th><th>Feature</th><th>Needs</th><th>Present before experience of sound?</th><th>Recommendation</th></tr>
%(rows)s
</table>
'''
intro = intro % dict(
    changed=changed, count=len(SECTIONS), sec_bands=sec("bands"), sec_events=sec("startstop"), sec_timediff=sec("timediff"), sec_pitch=sec("pitch"), grid=GRID,
    evidence_note=EV.get("_note") or '',
    knock_tick=OLD["level"]["knock"], knock_own=knock_level[0]["from"],
    events=table(["Event of one Feature", "What sets it off", "What it begins"], event_rows),
    settle=table(["Value", "Sound needed before it settles"], settle_rows), tol=table(["Feature", "Counts as changed when it moves by"], tol_rows),
    w_first=wsay("events"), w_own=wsay(OWN), w_rec=wsay("recorded"),
    speech_pic=figures([("ev-own-speech.png", """The word "trail" from one of the woman's sentences, as eight Features of her voice emit it. The
letters at the top mark where each speech sound begins. Level and Pitch mostly hold; the bands move on their own, at different
moments.""")], wide=True),
    hum_n=n_events(S_HUM), hum_feats=len(S_HUM["features"]), hum_follows=S_HUM["events"].get("follows", 0), hum_band=S_HUM["events"].get("band", 0),
    sp_own="%s to %s" % tuple("{:,}".format(x) for x in sorted(GO[v]["values_per_second"] for v in ("slt", "bdl"))),
    sp_band=" and ".join(pct(GO[v]["by_kind"]["band"] / GO[v]["by_kind"]["total"]) for v in ("slt", "bdl")),
    nz_hiss=round(NZ["a hiss, 3,000 to 6,000 Hz"]["own_events_a_second"]["total"]), nz_rumble="{:,}".format(round(NZ["a low rumble, 100 to 400 Hz"]["own_events_a_second"]["total"])),
    nz_old="%d and %d" % (NZ["a hiss, 3,000 to 6,000 Hz"]["events_after_the_start"], NZ["a low rumble, 100 to 400 Hz"]["events_after_the_start"]),
    listen=listen([("scene.wav", "all four together"), ("scene-hum.wav", "the hum"), ("scene-knocks.wav", "the knocks"), ("scene-whistle.wav", "the whistle"), ("scene-hiss.wav", "the hiss")]),
    hear=listen([("scene.wav", "the recording"), ("ev-gen-all.wav", "generated from everything the extractors emit")], "<b>The example sound, and the same two seconds generated.</b><br>"),
    rt_level=rt["heard_again"]["level"], em_level=rt["emitted"]["level"], rt_center=rt["heard_again"]["center"], em_center=rt["emitted"]["center"],
    rt_pitch=rt["heard_again"]["pitch"], em_pitch=rt["emitted"]["pitch"], rt_td=rt["heard_again"]["time_difference"], em_td=rt["emitted"]["time_difference"],
    shape_json=pre_text(commented([
        ("what the extractors emit for the hum's Level: a move as the hum rises, then a hold to the end of the recording", recs(S_HUM, "level", 2)),
        ("for its Pitch: one hold", recs(S_HUM, "pitch")),
        ("for its Direction, a Feature of place: one hold", recs(S_HUM, "direction")),
        ("NOT emitted by an extractor. Made later, in the Context step, after the source has been matched to a\n"
         "// Concept instance: the relationship between that instance and the robot's own body", rel("direction", hum["locus"]["direction"], 21))])),
    dur_pitch=ms(delta("higher", "pitch")["duration"]),
    delta_json=pre_text(graph(chg("higher", ["level", "pitch", "direction"]))),
    knock_start=first_knock_start,
    empty_json=pre_text(graph([("the hum", hum, hum, [], ["level", "pitch", "direction"],
                                ["before the first knock starts", "after the first knock has started"])])),
    rows='\n'.join('<tr><td>%d</td><td><a href="#f%d">%s</a></td><td>%s</td><td>%s</td><td class="%s">%s</td></tr>' % (
        x["n"], x["n"], x["title"], x["needs"], ev(x["key"], "summary"), x["rec"][0], x["rec"][1]) for x in SECTIONS))

# ---------- saliency ----------
sal_rows = [
    ["A start", "The start of a sound (%s): something new has begun." % sec("startstop"), "Before experience of sound: " + ev("startstop", "summary"), "Build"],
    ["Loudness", "Level (%s). The paper gives loudness as its example for hearing." % sec("level"), "Before experience of sound: " + ev("level", "summary"), "Build"],
    ["Rarity and change", "A sound unlike what was heard in the last few seconds. Worked through below.", "Before experience of sound: " + ev("rarity", "summary"), "Build"],
    ["A loud abrupt start", "A gate on Level and Rise time (%s, %s): the alarm that makes an animal startle." % (sec("level"), sec("startstop")),
     html.escape(missing.get("Loud abrupt start as an alarm", {}).get("evidence", ""), quote=False), "Add"],
    ["Approach", "A Level that is higher at each new start (%s), as visual looming does." % sec("approach"), "Before experience of sound: " + ev("approach", "summary"), "Add"],
    ["Roughness", "Loudness fluttering 30 to 150 times a second. It needs channel levels in steps of 1 to 2 ms; the 5 ms steps used here stop at 100 a second.",
     html.escape(missing.get("Roughness", {}).get("evidence", ""), quote=False), "Add"],
    ["Own movement", "Lowers the saliency of all sound while the robot moves. Worked through below.", "Before experience of sound: " + ev("own", "summary"), "Build"],
]
saliency = '''
<h2 id="saliency">Saliency for hearing</h2>
<p>Saliency is not a feature. The paper gives each sense its own saliency mechanism, "such as brightness, loudness,
or motion", which is used to "select candidate feature groups", with inhibition of return so that the agent does not
lock on to one point. A saliency value is not matched on and not predicted. The records in the sections above carry
none. This section collects everything on this page that would set one. None of these adds a Feature.</p>
%s
<p>Inhibition of return for hearing is not worked out on this page. The shrinking response to a repeated sound, below,
does part of the same job: a sound that goes on repeating stops winning.</p>
%s
''' % (table(["Signal", "What it is here", "In humans and animals", "Recommendation"], sal_rows, ["yes", "yes", "yes", "later", "later", "later", "yes"]),
       '\n\n'.join(section(x, numbered=False) for x in SALIENCE))

# ---------- check 1: recordings of real places ----------
RLs = {r["name"]: r["stats"] for r in RL}
PLAIN = {"street": "street", "kitchen": "kitchen", "livingroom": "living room", "office": "office", "cafe": "cafe", "birds": "forest",
         "rain": "rain", "station": "railway platform", "workshop": "workshop", "hallway": "stairwell"}
OF_PLACE = ("direction", "time_difference", "level_difference", "agreement")


def listed(names):
    names = [PLAIN[n] for n in names]
    return names[0] if len(names) == 1 else ", the ".join(names[:-1]) + " and the " + names[-1]


def own_ev(st, *kinds):
    """Events a second in one recording: all Features, or the named kinds of Feature."""
    e = st["own_events_a_second"]
    return round(sum(e.get(k, 0) for k in kinds) if kinds else e["total"])


def level_recs(rec):
    return [{"time": it["time"], "duration": it["duration"], "channels": {"level": val(it)}} for it in rec["level"]]


lively = [n for n, st in RLs.items() if st["share_of_power_owned"] >= 0.8]
quiet = [n for n, st in RLs.items() if st["share_of_power_owned"] <= 0.2]
parts = []
for r in RL:
    st = r["stats"]
    head, title, says = REAL_SCENES[r["name"]]
    parts.append('''<h3 id="real-%(name)s">%(head)s</h3>
<p>%(says)s <span style="color:#555">"%(title)s" by %(author)s, %(license)s (<a href="%(page_url)s">source</a>).</span></p>
%(listen)s
%(pics)s
<p>%(sources)d sources in ten seconds. Their Features emit %(ev)s events a second: %(bands)s from the band levels, %(place)s
from the Features of place, %(rest)s from the rest. The sources own %(pow)s of the recording's power and %(cells)s of its
audible cells (the units alone held %(ucells)s). A Pitch is present in %(pitch)s of the readings. The middle Agreement
is %(agr)s.</p>
%(json)s''' % dict(
        name=r["name"], head=head, says=says, title=html.escape(title, quote=False),
        author=html.escape(r["author"].split(" (")[0], quote=False), license=html.escape(r["license"], quote=False), page_url=html.escape(r["page_url"]),
        listen=listen([("ev-real-%s.wav" % r["name"], "the recording"), ("ev-real-%s-owned.wav" % r["name"], "cut out: everything the sources own"),
                       ("ev-real-%s-left-over.wav" % r["name"], "what no source owns"), ("ev-real-%s-gen.wav" % r["name"], "generated from the Features' own events")]),
        pics=figures([("ev-real-%s-ear.png" % r["name"], "The ear's picture of the ten seconds."),
                      ("ev-real-%s-events.png" % r["name"], "The sources found, each in its color. Gray cells belong to none.")], wide=True),
        sources=st["sources"], ev="{:,}".format(own_ev(st)), bands="{:,}".format(own_ev(st, "band")), place="{:,}".format(own_ev(st, *OF_PLACE)),
        rest="{:,}".format(own_ev(st) - own_ev(st, "band") - own_ev(st, *OF_PLACE)),
        pow=pct(st["share_of_power_owned"]), cells=pct(st["share_of_audible_cells_owned"]),
        ucells=pct(st["share_of_audible_cells_in_units"]), pitch=pct(st["share_of_readings_with_pitch"] or 0),
        agr=st["median_agreement"],
        json=pre_text(commented([("the Level of its loudest source: its first records", level_recs(r["record"]))])) if r["record"] else ""))
real = '''
<h2 id="real">Check 1. The extractors on recordings of real places</h2>
<p>Ten recordings of real places, each made with two microphones and published under an open license. They were
picked to be as unlike each other as possible: a street, a kitchen, a living room, an office, a cafe, a forest, rain,
a railway platform, a workshop and a stairwell. From each, the ten seconds with the most sudden rises in level were
taken, brought to 16,000 samples a second, and set to one loudness (the loudest twentieth of the ear's picture at
70 dB, which stands in for a microphone gain). The extractors and their settings are those of the sections above.</p>
<p>Three things differ from the example sound. Most of these microphones were worn in the recordist's ears, so the
largest time difference looked for is 800 microseconds in place of 450. No Direction is given, because the spacing of
the microphones is not known; the Features of place are still read and counted. And each recording begins in the
middle of sound that was already going on, so the ear is switched on %(lead)s s before the recording begins, over a
faint noise: everything that sounds at the recording's first moment starts then.</p>
<p>For each recording there are three things to listen to besides the recording itself: everything the sources own,
cut out; what no source owns; and sound generated from the Features' own events alone. The four clips of a place are
played at one loudness, so that they can be compared.</p>
%(table)s
<p><b>Heard from switch-on, the sources hold the sound.</b> They own %(pow_lo)s to %(pow_hi)s of the power. In the
earlier form of this check the ear was given a second of run-in during which nothing could start, and sound that was
already going on was owned by nothing: rain gave one source in ten seconds, and in five of the ten recordings the
sources owned a fifth of the power or less. Engines, a siren already sounding, a train rolling in: none of
these rises by 6 dB within 40 ms out of what was there before. A robot that is switched on hears the first moment of
everything around it as a start, and that is what is done here.</p>
<p><b>A source here is not one thing.</b> What starts at switch-on is everything at once, and it is told apart only by
place. In the kitchen nearly everything falls into a single source, because the recorder's two microphones sit close
together and every sound has nearly the same time difference: joining by place can only keep apart what the
microphones place apart.</p>
<p><b>Real sound emits a great deal.</b> Their Features emit %(ev_lo)s to %(ev_hi)s
events a second. That is many small records, not few large ones: a start for every Feature of every new source, and a
move each time one band, or one reading of place, leaves its tolerance. The Features of place alone give %(pl_share)s
of them.</p>
<p><b>Steady noise is not left whole.</b> The level of a band of noise wavers by more than its tolerance, so every band
of a steady noise keeps emitting moves, and read at every 5 ms step it does so more often than it did read every
%(grid)d ms. On made-up steady noise of ten seconds, a hiss
gives %(nz_hiss)s events a second, a broad noise %(nz_broad)s and a low rumble %(nz_rumble)s. The first build's rule
gave %(nz_old)s events in the same ten seconds, because it asked that a change be large against the sound's own recent
movement. Single Features have no such condition here. Giving each Feature one, or a longer reading for noisy sound,
is not built.</p>
<p><b>The place jitters.</b> The Features of place emit %(pl_lo)s to %(pl_hi)s events a second in these
recordings, though nothing in them is known to move that fast. With walls and several sources sounding at once the
two microphones agree less (middle Agreement %(agr_lo)s to %(agr_hi)s, against nearly 1 in the example), and a
%(grid)d ms reading of the time difference wanders. Most of those events are false. Place needs a longer reading than
the other Features.</p>
<p><b>Limits.</b> Ten seconds of each place, at one loudness setting. The microphones are not the robot's. Three of
the recordings were only published in compressed form (the cafe, the office and the workshop). Seven are marked as
public domain by the people who recorded them, one is under CC BY 3.0 and two are under CC BY-SA 3.0; the excerpts of
those two, and the sounds made from them here, stay under CC BY-SA 3.0.</p>
%(parts)s
''' % dict(
    grid=GRID,
    table=table(["Recording", "Sources", "Events a second, all Features", "From the band levels", "From the Features of place",
                 "Share of the power the sources own", "Share of audible cells they own", "The same for units alone", "Readings with a Pitch", "Middle Agreement"],
                [['<a href="#real-%s">%s</a>' % (r["name"], REAL_SCENES[r["name"]][0]), r["stats"]["sources"], "{:,}".format(own_ev(r["stats"])),
                  "{:,}".format(own_ev(r["stats"], "band")), "{:,}".format(own_ev(r["stats"], *OF_PLACE)),
                  pct(r["stats"]["share_of_power_owned"]), pct(r["stats"]["share_of_audible_cells_owned"]), pct(r["stats"]["share_of_audible_cells_in_units"]),
                  pct(r["stats"]["share_of_readings_with_pitch"] or 0), r["stats"]["median_agreement"]] for r in RL]),
    lead=NOW["switch_on_s"],
    pow_lo=pct(min(st["share_of_power_owned"] for st in RLs.values())), pow_hi=pct(max(st["share_of_power_owned"] for st in RLs.values())),
    ev_lo="{:,}".format(min(own_ev(st) for st in RLs.values())), ev_hi="{:,}".format(max(own_ev(st) for st in RLs.values())),
    pl_share="%s to %s" % (pct(min(own_ev(st, *OF_PLACE) / own_ev(st) for st in RLs.values())), pct(max(own_ev(st, *OF_PLACE) / own_ev(st) for st in RLs.values()))),
    nz_hiss="{:,}".format(round(NZ["a hiss, 3,000 to 6,000 Hz"]["own_events_a_second"]["total"])),
    nz_broad="{:,}".format(round(NZ["broad noise, 200 to 5,000 Hz"]["own_events_a_second"]["total"])),
    nz_rumble="{:,}".format(round(NZ["a low rumble, 100 to 400 Hz"]["own_events_a_second"]["total"])),
    nz_old=", ".join(str(NZ[k]["events_after_the_start"]) for k in ("a hiss, 3,000 to 6,000 Hz", "broad noise, 200 to 5,000 Hz", "a low rumble, 100 to 400 Hz")),
    pl_lo="{:,}".format(min(own_ev(st, *OF_PLACE) for st in RLs.values())),
    pl_hi="{:,}".format(max(own_ev(st, *OF_PLACE) for st in RLs.values())),
    agr_lo=min(st["median_agreement"] for st in RLs.values() if st["median_agreement"] is not None),
    agr_hi=max(st["median_agreement"] for st in RLs.values() if st["median_agreement"] is not None),
    parts='\n'.join(parts))

# ---------- check 2: speech ----------
both = lambda k, f=str: [f(w_[k]), f(m_[k])]
vv = lambda which, k: [pct(w_[which][k]["right"]), pct(m_[which][k]["right"])]
old_ = lambda k: [pct(OLDT["speech"]["slt"][k]["right"]), pct(OLDT["speech"]["bdl"][k]["right"])]
blind_v = "%s and %s" % (pct(w_["which_vowel"]["one"]["by_picking_blindly"]), pct(m_["which_vowel"]["one"]["by_picking_blindly"]))
sp_rows = [
    ["Sentences, and seconds of speech"] + ["%d, %s s" % (x["sentences"], x["seconds_of_speech"]) for x in (w_, m_)],
    ["Speech sounds a second"] + both("speech_sounds_per_second"),
    ["Sources a second: the voice begins a new source after every silence"] + both("sources_per_second"),
    ["Stretches a second"] + both("stretches_per_second"),
    ["Length of a stretch, middle of the range"] + ["%d ms" % x["median_stretch_ms"] for x in (w_, m_)],
    ["Events a second, by kind"] + [", ".join("%s %s" % kv for kv in x["events_per_second_by_kind"].items()) for x in (w_, m_)],
    ["Boundaries between speech sounds that have an event within 20 ms"] + both("boundaries_with_an_event_within_20_ms", pct),
    ["The same for as many randomly placed moments"] + both("boundaries_with_a_random_moment_within_20_ms", pct),
    ["Events that fall within 20 ms of a boundary"] + both("events_within_20_ms_of_a_boundary", pct),
    ["Share of the audible cells that the sources own (and that units alone held)"] + ["%s (%s)" % (pct(x["share_of_audible_cells_owned"]), pct(x["share_of_audible_cells_in_units"])) for x in (w_, m_)],
    ["<b>Which vowel</b> (picking blindly: %s). From the 18 band levels of the one stretch at the vowel's middle" % blind_v] + vv("which_vowel", "one"),
    ["Which vowel, with that stretch's Harmonicity, whether it has a Pitch, and its length added"] + vv("which_vowel", "more"),
    ["Which vowel, with the stretches before and after it and their lengths added"] + vv("which_vowel", "run"),
    ["For comparison, with ticks: from Center, Spread and Peak over 0.1 s"] + old_("vowels_from_center_spread_peak"),
    ["For comparison: from 8 bands, and from all 40 channels, read over the labeled vowel itself"] +
    ["%s, %s" % (a, b) for a, b in zip(old_("vowels_from_8_band_levels"), old_("vowels_from_40_channel_levels"))],
    ["<b>Which kind of speech sound</b>, of six (picking blindly: 17%). From the 18 band levels of the one stretch at its middle"] + vv("which_kind", "one"),
    ["Which kind, with Harmonicity, Pitch or none, and length added"] + vv("which_kind", "more"),
    ["Which kind, with the stretches before and after and their lengths added"] + vv("which_kind", "run"),
    ["For comparison, with ticks: from five values over 0.1 s"] + old_("kind_of_sound_from_emitted"),
    ["<b>With each Feature emitting its own events.</b> Events a second, all Features"] + ["{:,}".format(GO[v]["values_per_second"]) for v in ("slt", "bdl")],
    ["Words a speech recognizer gets from speech generated out of those events (from the recording: %s)" % wsay("recorded")] + [pct(WS_[OWN][v]["words"]) for v in ("slt", "bdl")],
    ["The same for the first build"] + [pct(WS_["events"][v]["words"]) for v in ("slt", "bdl")],
]
need_sp = [
    ["Where the energy sits in frequency", "Adult listeners rely mainly on where spectral energy sits and on how fast the sound starts.", "Center, and the band levels", "Passed on"],
    ["How fast a sound starts", "As above.", "Rise time, at every start of a sound: about %s a second, near one a syllable" % rng("units_per_second"), "Passed on"],
    ["The pattern across frequency that a mouth shape makes, which tells one vowel from another",
     "Used across changes of pitch, level and talker by trained chinchillas, dogs and ferrets and by 6-month-old infants. Four or five bands carry sentences in quiet for practiced adults; children and noise need more.",
     "The level in 18 bands, each band emitting its own moves. The resonance peaks themselves are not extracted (%s)" % sec("peaks"), "Passed on, coarsely"],
    ["Voiced or noisy: a vowel against an \"s\"", "The hearing nerve marks the start of voicing; cortex sites group speech sounds by how they are made.",
     "Harmonicity, and the start and stop of the Pitch", "Passed on"],
    ["Timing inside a syllable, such as the delay between a consonant's release and the start of voicing, which separates \"da\" from \"ta\"",
     "Boundaries lie between about -4 and +42 ms by language and sound; listeners detect a change of 8 to 11 ms (one study).",
     "The times and durations of the records. The start of a sound is placed to 5 ms, the start of the Pitch to %d ms" % GRID, "Passed on down to about %d ms" % GRID],
    ["Rhythm and melody: when syllables start, how long they last, how the pitch moves", "Length is the most consistent cue to stress; pitch is judged against the talker's own range.",
     "The starts of sounds, the durations of the records, and the Pitch with its own moves", "Passed on"],
]
s1 = SP["sentence"]
speech = '''
<h2 id="speech">Check 2. Speech: is enough detail passed on?</h2>
<p>The question is not whether this page can recognize speech. It is whether what the extractors emit carries the
details that higher-level processes would need in order to come to tell the sounds of speech apart: matching
FeatureGroups to Concepts, Transforms and Deltas, prediction and abstraction. It has to be asked at the extractors,
because detail that an extractor drops cannot be put back by anything that comes after it. What a listener needs from
the sound is set out in this project's review, <code>research/egocentric-perception/speech-survey/00-synthesis.md</code>.</p>
<p><b>The short answer.</b> For one talker, yes, once each Feature emits its own events: a speech recognizer gets %(w_own)s
of the words of speech generated from them alone, against %(w_rec)s from the recording
(<a href="#generate-words">the generators</a>). With ticks and three numbers for the whole pattern across frequency,
most of it was not passed on. What is still missing is named at the end of this check.</p>
<p><b>Most of this check was made on the first build</b> of this part, in which one event cut every Feature of a sound
at the same moment. A <b>stretch</b> is that build's word for the span of a source between two such events; each Feature
got one value for a stretch. Those measurements have not been repeated. They are kept because they show where in the
values the detail is; the last three rows of the table are new.</p>
<h3>What listeners use, and whether it is passed on</h3>
%(need)s
<h3>The check</h3>
<p>Recorded sentences that come with the start and end time of every speech sound: 40 sentences each from one woman
and one man, read aloud in a quiet studio (CMU ARCTIC, free for any use). The times were set by an automatic aligner,
so they are approximate. Each sentence was played to the two simulated microphones from straight ahead, 1.5 m away,
and the extractors were run with the settings of the sections above.</p>
%(pic)s
%(table)s
<p>How to read the rows on vowels and kinds. They ask whether a set of emitted numbers differs between speech sounds
at all, which is the least a higher-level process needs. Each spoken sound is given the name of the kind whose average
over the other sentences it is nearest to; the figure is the share named correctly, averaged over the kinds so that
common ones do not count for more. It is a crude reading, so a high figure shows that the difference is in the
numbers, and a figure near blind picking shows that this reading does not find it. The labels are used only to know
where a vowel's middle is; the stretch found there is the extractor's own. The six kinds are vowel, nasal, voiceless
hiss, voiced hiss, stop and glide.</p>
<h3>What the check shows</h3>
<ul>
<li><b>With each Feature emitting its own events, the words come through:</b> %(w_own)s for a speech recognizer, where
the first build gave %(w_first)s.</li>
<li><b>Across frequency, the detail is passed on</b> (this and the next four points: first build)<b>.</b> The band levels of the one stretch at a vowel's middle name
the vowel correctly %(v_one)s of the time. With ticks, Center, Spread and Peak managed %(v_old)s. It is about what 8
bands gave when read over the labeled vowel itself.</li>
<li><b>Across time, a stretch is one speech sound or part of one.</b> There are %(rate)s stretches a second against
%(phones)s speech sounds, and the middle stretch is %(mid)s ms long.</li>
<li><b>Events fall where speech sounds change, and also inside them.</b> An event lies within 20 ms of %(hit)s of the
boundaries between speech sounds, against %(rand)s for as many random moments. With ticks and units the figures were
%(old_hit)s against %(old_rand)s. But only %(atb)s of the events lie at a boundary: the rest cut inside a speech sound, where its
pattern moves.</li>
<li><b>The neighbors and the durations add a little for the kind of sound, and nothing for the vowel</b> with this
reading: %(k_run)s against %(k_one)s for the kind.</li>
<li><b>The voice is not one thing over time.</b> A source ends at every silence, so one talker gives %(srcs)s sources a
second. Stringing them together is left to tracking and matching.</li>
</ul>
<h3>What is still missing</h3>
<ul>
<li><b>The resonance peaks themselves</b> (%(sec_peaks)s): band levels a third of an octave wide blur them.</li>
<li><b>Delays under about %(grid)d ms</b> between a burst and voicing (%(sec_voicing)s).</li>
<li><b>A creaky voice,</b> whose pulses come 7 to 16 ms apart with no steady period: it gets no Pitch
(%(sec_pitch)s). A Pitch under %(low)d Hz, which a %(grid)d ms reading could not give, is read now.</li>
<li><b>Sound above 6,500 Hz,</b> which "s" from women and children needs.</li>
<li><b>Readings against the talker and the rate.</b> Listeners judge pitch against a talker's own range and lengths
against the speech rate. The extractors give bare values; the comparison is left to the higher levels.</li>
</ul>
<p>Whether Concepts for speech sounds would form from these Features is a question for the higher-level processes
and is not tested here. <a href="#generate">The last section</a> turns what was emitted for these sentences back into
sound, so that what is passed on can be judged by ear.</p>
''' % dict(
    need=table(["Detail", "In humans and animals (from the reviews)", "What the extractors emit for it", "Passed on?"], need_sp,
               ["yes", "yes", "later", "yes", "later", "yes"]),
    pic=figures([("ev-speech-events.png", """One sentence from the woman's voice: "%s" Its %d sources are in color, with a white line at
each of the %d events of the first build; the labels above mark where each speech sound begins.""" % (html.escape(s1["text"], quote=False), s1["sources"], s1["stretches"]))], wide=True),
    w_own=wsay(OWN), w_rec=wsay("recorded"), w_first=wsay("events"), grid=GRID, low=2000 // GRID, sec_pitch=sec("pitch"),
    table=table(["", "Woman's voice", "Man's voice"], sp_rows),
    v_one=" and ".join(vv("which_vowel", "one")), v_old=" and ".join(reversed(old_("vowels_from_center_spread_peak"))),
    rate=rng("stretches_per_second"), phones=rng("speech_sounds_per_second"), mid=rng("median_stretch_ms"),
    hit=rng("boundaries_with_an_event_within_20_ms", pct), rand=rng("boundaries_with_a_random_moment_within_20_ms", pct),
    atb=rng("events_within_20_ms_of_a_boundary", pct), k_run=" and ".join(vv("which_kind", "run")), k_one=" and ".join(vv("which_kind", "one")),
    srcs=rng("sources_per_second"), sec_peaks=sec("peaks"), sec_voicing=sec("ev_voicing"),
    old_hit=pct(OLDT["speech"]["slt"]["phone_boundaries_with_a_start_or_stop_within_20_ms"]),
    old_rand=pct(OLDT["speech"]["slt"]["random_moments_with_a_start_or_stop_within_20_ms"]))

# ---------- check 3: several talkers ----------
db = lambda v: ("%+.1f dB" % (v if abs(v) >= 0.05 else 0.0)).replace("+0.0", "0.0")
how = lambda c, k: ("%s, keeping %s" % (db(c[k]["after_db"]), pct(c[k]["kept"]))) if k in c else "not tried"
tk_rows = [[c["case"][:1].upper() + c["case"][1:], c["stretches_per_second"], pct(c["purity"]), pct(c["mostly_one"]), db(c["before_db"]),
            how(c, "by_direction"), how(c, "by_direction_in_each_band"), how(c, "by_pitch"),
            "%s, keeping %s" % (db(c["ideal_db"]), pct(c["ideal_kept"]))] for c in TK["cases"]]
c0, c1, c2, c3 = TK["cases"][0], TK["cases"][1], TK["cases"][2], TK["cases"][3]
o0 = OLDT["talkers"]["cases"][0]
da, dt_ = TK["demo_apart"], TK["demo_together"]
need_tk = [
    ["<b>To keep apart sounds that occur together.</b> Starting together",
     "The strongest cue: a component that leads by 20 to 80 ms drops out of a vowel or a fused noise burst (ESTABLISHED, adults).",
     "The start rule makes units of what starts together", "Used"],
    ["Coming from one place", "In people a shared time difference between the ears joins sounds weakly at best (ESTABLISHED). For hearing a sound out from noise, a 90 degree separation gives about 9 dB in budgerigars and 3 dB in gray treefrogs (ESTABLISHED as behavior).",
     "Units at one place are joined into a source, and unclaimed cells go to the source at their place. Each stretch also carries the direction of each band, but a stretch is not split by it", "Used for joining; not yet for splitting"],
    ["Fitting one series of overtones", "The second cue: a low overtone mistuned by 1 to 3% is heard as a separate tone (ESTABLISHED, adults).",
     "One Pitch for the stretch, and for each band how far it follows that Pitch (%s). Not used for joining" % sec("follows"), "Passed on; not used"],
    ["Recurring together", "Components that keep recurring together are pulled out as a figure (ESTABLISHED: humans, macaques, ferrets).", "Nothing", "Not extracted"],
    ["<b>To link one talker's sounds over time.</b> Likeness from one sound to the next in frequency region, pitch, timbre, level and location, and how fast they follow each other",
     "Differences in each of these split a sequence of sounds into two lines; exciting different places along the ear is the strongest.",
     "The band levels, Pitch, Level and Direction of every stretch, and the times of its events", "Passed on"],
    ["<b>To choose whom to follow.</b>", "The first hearing area of the human cortex carries both talkers; later areas carry mainly the attended one (ESTABLISHED).",
     "Saliency, which is not an extractor (see above)", "Not an extractor's job"],
]
# ---------- what a speech recognizer makes of each step ----------
TW_STEPS = [   # step in the results, how the page words it
    ("alone, recorded", "The talker alone, as recorded"),
    ("both together", "Both together, as they reach the microphones"),
    ("cut out: every cell where this talker is the stronger", "Cut out of the mixture: every cell of the ear's picture in which this talker is the stronger (uses the truth)"),
    ("cut out: stretches mostly this talker's", "Cut out: every stretch most of whose power is this talker's (uses the truth)"),
    ("cut out: stretches sorted by Direction", "Cut out: the stretches sorted by their Direction"),
    ("cut out: bands of stretches sorted by their direction", "Cut out: the bands of each stretch, sorted by the direction of each band"),
    ("alone, generated from its candidates", "Generated: the talker alone, from what the first build emitted for that talker's own recording"),
    ("generated: stretches mostly this talker's", "Generated: every stretch most of whose power is this talker's (uses the truth)"),
    ("generated: stretches sorted by Direction", "Generated: the stretches sorted by their Direction"),
    ("generated: bands of stretches sorted by their direction", "Generated: the bands of each stretch, sorted by the direction of each band"),
    ("generated: bands of stretches, each given to the talker stronger in it", "Generated: the bands of each stretch, each given to the talker stronger in it (uses the truth)"),
    ("generated: every 20 ms, bands sorted by their direction", "Generated: read every 20 ms, the bands sorted by the direction of each band"),
    ("generated: every 20 ms, bands each given to the talker stronger in it", "Generated: read every 20 ms, each band given to the talker stronger in it (uses the truth)"),
]
WM = ("woman", "man")
tw = lambda step: words(WT[step], WM, " and ")
talk_heard = '''
<h3 id="talkers-words">Do a talker's words survive? What a speech recognizer writes down</h3>
<p>The figures above say how far the talkers' power is kept apart. They do not say whether anyone could follow a
talker. As a stand-in for a listener, a speech recognizer (a program trained on ordinary recordings of speech) was
given each step on the way from the mixture to the generated groups, for the %(n)d mixtures of a woman on the left and
a man on the right, and wrote down what it heard. Each figure is the share of that talker's words it got. A recognizer
is not a person; it serves to compare one step with the next.</p>
%(table)s
<p>How to read the table. The mixtures stop where the shorter sentence ends, so a talker alone is not at 100%%; the
first row is the most there is to get. "Uses the truth" marks a sorting that knows whose power is in each cell, which
the extractors do not; it shows the most that kind of sorting could do. Given both talkers together, the recognizer
mostly writes down the man.</p>
<ul>
<li><b>The ear's picture holds both talkers.</b> Giving each cell to the stronger talker and cutting it out, the
recognizer gets %(cells)s of the words, about as many as from each talker alone (%(alone)s).</li>
<li><b>Whole stretches do not.</b> With every stretch given to the talker most of its power came from, it gets
%(truth)s. Sorting by Direction does as well as that (%(dirn)s), so Direction is not what fails. A stretch takes every
band of its span, and the other talker is in some of them.</li>
<li><b>Splitting each stretch by the direction of its bands gets part of it back in the sound cut out</b> (%(bands)s)
<b>and little in the sound generated</b> (%(gbands)s; read every 20 ms, %(g20)s). A band level is the sum of what both
talkers put into that band over the stretch, and a generator cannot take one talker out of a sum.</li>
<li><b>Generated from whole stretches, neither talker can be followed:</b> %(gdir)s. Those are the clips further down.
One talker alone, generated the same way, gives %(galone)s.</li>
</ul>
''' % dict(n=WH["mixtures"], table=table(["Sound given to the recognizer", "The woman's words", "The man's words"],
                                          [[label, pct(WT[step]["woman"]["words"]), pct(WT[step]["man"]["words"])] for step, label in TW_STEPS]),
           cells=tw("cut out: every cell where this talker is the stronger"), alone=tw("alone, recorded"),
           truth=tw("cut out: stretches mostly this talker's"), dirn=tw("cut out: stretches sorted by Direction"),
           bands=tw("cut out: bands of stretches sorted by their direction"), gbands=tw("generated: bands of stretches sorted by their direction"),
           g20=tw("generated: every 20 ms, bands sorted by their direction"), gdir=tw("generated: stretches sorted by Direction"),
           galone=tw("alone, generated from its candidates"))

talk = '''
<h2 id="talkers">Check 3. Several talkers at once: is enough detail passed on?</h2>
<p>Following one voice among several is called the cocktail party problem. Most of it is work for higher-level
processes: linking one talker's successive sounds, which is matching successive FeatureGroups to one Concept
instance, and choosing which talker to follow, which is saliency and attention. The question here is not whether this
page can separate talkers. It is whether the extractors hand those processes what they need.</p>
<p>They need two things. What is emitted must carry the details that tell one talker's sounds from another's. And each
emitted value must come from one talker, because nothing after the extractors can split it.</p>
<p><b>This check was made on the first build</b> of this part, in which one event cut every Feature of a sound at the
same moment. A <b>stretch</b> is that build's word for the span of a source between two such events; each Feature got
one value for a stretch. The check has not been repeated with each Feature emitting its own events. One part carries
over: the rows "read every 20 ms" in the table of words below use a reading of every Feature every 20 ms, which is
close to the most that each Feature's own events could give here.</p>
<p><b>The short answer.</b> Better than with the start rule alone, and still short. Joining by place makes a stretch
come from one talker more often, and the direction of each band, which every stretch now carries, holds most of the
difference between talkers who stand apart. For talkers in the same place only Pitch is left, and it does part of the
job when the voices differ. Judged by whether a talker's words survive, it is far short: from the sorted stretches a
speech recognizer gets a quarter to a half of a talker's words, and from sound generated out of their values
under a tenth (<a href="#talkers-words">below</a>).</p>
<h3>What listeners use, and whether it is passed on</h3>
%(need)s
<h3>The check</h3>
<p>Four recorded voices, two women and two men (CMU ARCTIC), each 1.5 m from the robot and equally strong at the
source, with no room. There are %(n)d mixtures of different sentences for each case. Each talker was also passed to
the microphones alone, so for every cell of the ear's picture it is known how much of its power came from each
talker. The extractors are those of the sections above, unchanged.</p>
%(table)s
<p>How to read the table. The second and third columns say how far a stretch comes from one talker. The next four ask
how much of the difference between the talkers is still in a set of values: the pieces are sorted into as many groups
as there are talkers using those values alone, and the figure is one talker's power over the others' inside that
talker's group, with the share of the talker's power the group holds. 0 dB is equal power and +10 dB is ten times as
much; "before" is the mixture as it reaches the microphones. The sorting stands in for no particular higher-level
process. It only shows whether the difference is there to be used. The last column gives each cell to whichever
talker is stronger in it, the most that this ear's picture holds.</p>
<h3>What the check shows</h3>
<ul>
<li><b>A stretch comes from one talker more often than a unit did.</b> For a woman on the left and a man on the right,
%(pur)s of a stretch's power comes from its main talker and %(mostly)s of stretches are at least four fifths one
talker. With the start rule alone the figures were %(opur)s and %(omostly)s.</li>
<li><b>So a stretch's Direction now says something.</b> Sorted by it, one talker stands at %(dir)s of that talker's
power, from %(b)s. Before joining by place it was %(odir)s.</li>
<li><b>The direction of each band holds most of the rest:</b> %(band)s, out of a possible %(ideal)s. It still helps
with three and four talkers. This is direction used as a flood value, the hearing counterpart of Range read inside a
visual field.</li>
<li><b>In the same place, Direction says nothing and Pitch says something.</b> For a woman and a man, sorting the
voiced stretches by Pitch gives %(p1)s; for two women, whose pitches are close, %(p3)s.</li>
</ul>
%(heard)s
<h3>What it would take</h3>
<p>The paper says features are bound into a FeatureGroup "based on their spatiotemporal locus". The page binds by time
and by place, but it binds whole units and unclaimed cells, and it reads the values afterwards over every band of the
stretch. That is where the words go. Letting each Feature emit its own events does not mend it: a band's level is
still read from cells that hold both talkers. What the recognizer's figures point to is binding before measuring, at the grain
of the ear's picture: decide for each cell (one channel for 5 ms) which place it belongs to, and read each place's
band levels from its own cells only. With the truth standing in for that decision, the recognizer gets %(cells)s of
the words from the sound cut out. Two things are not measured: how well a cell's own time difference makes that
decision without the truth, and how much is left once values read that way go through the generators. The same could
be tried with the bands that do and do not follow the Pitch. Two cautions. In people a shared
time difference joins sounds only weakly, so this is a robot's rule and not a copy of hearing. And this check has no
room: in the recordings of real places Agreement was far lower than here, and how much of the per-band direction
survives a real room is not measured.</p>
<p><b>Limits of the check.</b> The sorting was told how many talkers there were. Each group was given to the talker it
fit best, which favors every set of values equally. The voices are read sentences in a quiet studio, equally loud,
from talkers who do not move.</p>
<h3>Judging it by ear: two talkers standing apart, a woman 40 degrees to the left and a man 30 degrees to the right</h3>
<p>She says "%(t0)s" He says "%(t1)s"</p>
%(l_apart)s
%(l_apart2)s
%(l_apart3)s
%(l_apart4)s
%(l_apart5)s
%(p_apart)s
<h3>Judging it by ear: the same two talkers in the same place, straight ahead</h3>
%(l_tog)s
%(l_tog2)s
%(p_tog)s
''' % dict(
    n=TK["mixtures_per_case"],
    need=table(["Detail", "In humans and animals (from the survey)", "What the extractors emit for it", "Passed on?"], need_tk, ["yes", "later", "later", "no", "yes", "later"]),
    table=table(["Case", "Stretches a second", "Share of a stretch's power from its main talker", "Stretches that are four fifths one talker", "A talker against the rest, before",
                 "In the stretches' Direction", "In the direction of each band", "In the stretches' Pitch", "The most this ear's picture holds"], tk_rows),
    pur=pct(c0["purity"]), mostly=pct(c0["mostly_one"]), opur=pct(o0["purity"]), omostly=pct(o0["units_mostly_one_talker"]),
    b=db(c0["before_db"]), dir=how(c0, "by_direction"), odir=db(o0["by_direction"]["after_db"]),
    band=how(c0, "by_direction_in_each_band"), ideal=db(c0["ideal_db"]), p1=how(c1, "by_pitch"), p3=how(c3, "by_pitch"),
    t0=html.escape(da["texts"][0], quote=False), t1=html.escape(da["texts"][1], quote=False),
    l_apart=listen([("ev-talkers-apart.wav", "both together"), ("ev-talkers-apart-woman-alone.wav", "the woman alone"), ("ev-talkers-apart-man-alone.wav", "the man alone")], "<b>What reaches the microphones.</b> Use headphones.<br>"),
    l_apart2=listen([("ev-talkers-apart-woman-sorted.wav", "the group on the woman's side"), ("ev-talkers-apart-man-sorted.wav", "the group on the man's side")],
                    "<b>The stretches, sorted by their Direction and cut out</b> (%s for this mixture).<br>" % db(da["by_direction"]["after_db"])),
    l_apart3=listen([("ev-talkers-apart-woman-gen.wav", "the group on the woman's side"), ("ev-talkers-apart-man-gen.wav", "the group on the man's side")],
                    "<b>The same two groups, generated from their emitted values alone.</b> Neither can be followed: the recognizer gets %s and %s words.<br>" % (
                        got("woman", "generated: stretches sorted by Direction"), got("man", "generated: stretches sorted by Direction"))),
    l_apart4=listen([(WH["clips"]["woman"]["cut out: every cell where this talker is the stronger"], "the woman"),
                     (WH["clips"]["man"]["cut out: every cell where this talker is the stronger"], "the man")],
                    "<b>For comparison, the most the ear's picture holds:</b> every cell given to the talker stronger in it, and cut out. It uses the truth. The recognizer gets %s and %s words.<br>" % (
                        got("woman", "cut out: every cell where this talker is the stronger"), got("man", "cut out: every cell where this talker is the stronger"))),
    l_apart5=listen([(WH["clips"]["woman"]["alone, generated from its candidates"], "the woman"), (WH["clips"]["man"]["alone, generated from its candidates"], "the man")],
                    "<b>And each talker alone, generated from what the first build emitted for that talker's own recording</b> (%s and %s words).<br>" % (
                        got("woman", "alone, generated from its candidates"), got("man", "alone, generated from its candidates"))),
    heard=talk_heard, cells=words(WT["cut out: every cell where this talker is the stronger"], ("woman", "man"), " and "),
    p_apart=figures([("ev-talkers-apart-truth.png", "Whose sound is stronger in each cell: red the woman, blue the man. Known because each was also recorded alone."),
                     ("ev-talkers-apart-sources.png", "The %d sources the extractors found, each in its own color, with a white line at each event." % da["sources"])], wide=True),
    l_tog=listen([("ev-talkers-together.wav", "both together")], "<b>What reaches the microphones.</b><br>"),
    l_tog2=listen([("ev-talkers-together-woman-sorted.wav", "the group with the higher Pitch"), ("ev-talkers-together-man-sorted.wav", "the group with the lower Pitch")],
                  "<b>The voiced stretches, sorted by their Pitch and cut out</b> (%s for this mixture).<br>" % (db(dt_["by_pitch"]["after_db"]) if "by_pitch" in dt_ else "not tried")),
    p_tog=figures([("ev-talkers-together-truth.png", "Whose sound is stronger in each cell: red the woman, blue the man."),
                   ("ev-talkers-together-sources.png", "The %d sources the extractors found. In one place the two voices fall into the same sources." % dt_["sources"])], wide=True))

# ---------- the other way round: generators ----------
VAR = [   # key in the results, row label, file name part, label beside the player
    ("own events", "<b>Each Feature's own events</b>", "own-events", "each Feature's own events"),
    ("own events, held values only", "Each Feature's own events, holds only: a new value in place of each move", "own-events-held-values-only", "own events, holds only"),
    ("own events, half the tolerance", "Each Feature's own events, at half the tolerances", "own-events-half-the-tolerance", "own events, half the tolerances"),
    ("slices of 20 ms", "Not events, with the first build's Features: every Feature read every 20 ms", "slices-of-20-ms", "every 20 ms"),
    ("events", "First build: every Feature cut at the same events", "events", "first build"),
    ("events, twice the tolerance", "First build, with twice the tolerance (%g dB)" % (2 * SET["change_db"]), "events-twice-the-tolerance", "first build, twice the tolerance"),
    ("events, no Pitch", "First build, without Pitch, Harmonicity or the bands that follow: noise only", "events-no-Pitch", "first build, noise only"),
    ("events, no bands", "First build, without the band levels: Center, Spread and Peak in their place", "events-no-bands", "first build, no band levels"),
    ("slices of 0.1 s, no bands", "Ticks of 0.1 s, with Center, Spread and Peak in place of the band levels", "slices-of-01-s-no-bands", "0.1 s ticks, no band levels")]
gw, gm = GN["slt"], GN["bdl"]
unit_of = lambda key: "events" if key.startswith("own") else "FeatureGroups"
gen_rows = []
for key, label, slug, short in VAR:
    a, b = gw[key], gm[key]
    gen_rows.append([label, "%s, %s %s" % ("{:,}".format(a["values_per_second"]), "{:,}".format(b["values_per_second"]), unit_of(key)), "%s, %s" % (a["contours"], b["contours"]),
                     "%s, %s" % (pct(a["which_vowel"]["generated"]), pct(b["which_vowel"]["generated"])),
                     "%s, %s" % (pct(a["which_kind"]["generated"]), pct(b["which_kind"]["generated"]))])
gen_rows.append(["The recorded sentences themselves", "", "1, 1", "%s, %s" % (pct(gw["events"]["which_vowel"]["natural"]), pct(gm["events"]["which_vowel"]["natural"])),
                 "%s, %s" % (pct(gw["events"]["which_kind"]["natural"]), pct(gm["events"]["which_kind"]["natural"]))])
gen_rows.append(["Picking blindly", "", "", "%s, %s" % (pct(gw["events"]["which_vowel"]["by_picking_blindly"]), pct(gm["events"]["which_vowel"]["by_picking_blindly"])),
                 "%s, %s" % (pct(gw["events"]["which_kind"]["by_picking_blindly"]), pct(gm["events"]["which_kind"]["by_picking_blindly"]))])
PLAYED = ("own events", "own events, held values only", "slices of 20 ms", "events", "events, no Pitch", "events, no bands", "slices of 0.1 s, no bands")
gen_clips = []
for tag in GN["saved"]:
    voice = "the woman" if tag.startswith("slt") else "the man"
    gen_clips.append('<p>%s: "%s"</p>\n%s' % (voice.capitalize(), html.escape(GN["texts"][tag], quote=False),
                     listen([("ev-speech-%s.wav" % tag, "as recorded"), (WH["clips"][tag]["noise in 18 bands, smooth"], "yardstick: noise in 18 bands")]
                            + [("ev-speech-%s-%s.wav" % (tag, slug), short) for key, label, slug, short in VAR if key in PLAYED], "")))
SB = ("slt", "bdl")                 # the woman's voice, then the man's
rate = lambda step, unit="FeatureGroups": "%s, %s %s" % tuple(["{:,}".format(round(WS[step][v]["per_second"]) if unit == "events" else WS[step][v]["per_second"]) for v in SB] + [unit])
gen_rate = lambda key: "%s, %s FeatureGroups" % (gw[key]["values_per_second"], gm[key]["values_per_second"])
ws = lambda step: words(WS[step], SB, " and ")
HELD, HALF, READ = OWN + ", held values only", OWN + ", half the tolerance", "every 20 ms, as read"
heard_rows = [
    ["The recorded sentences", "", words(WS["recorded"], SB)],
    ["Yardstick, not made by the generators: noise in the 18 bands, each band's loudness contour followed up to 16 times a second", "", words(WS["noise in 18 bands, smooth"], SB)],
    ["<b>Generated from each Feature's own events</b>", rate(OWN, "events"), "<b>%s</b>" % words(WS[OWN], SB)],
    ["The same with holds only: a new value in place of each move", rate(HELD, "events"), words(WS[HELD], SB)],
    ["The same at half the tolerances", rate(HALF, "events"), words(WS[HALF], SB)],
    ["For comparison, no events: every Feature emitted at every %d ms reading, the Pitch and the band levels at every 5 ms step" % GRID, rate(READ, "events"), words(WS[READ], SB)],
    ["First build: every Feature cut at the same events", gen_rate("events"), words(WS["events"], SB)],
    ["First build, a change needing %g dB only, not also %g times the sound's own movement" % (SET["change_db"], SET["change_k"]), rate("events, 4 dB only"), words(WS["events, 4 dB only"], SB)],
    ["First build at half the tolerance (%g dB)" % (SET["change_db"] / 2), rate("events, half the tolerance"), words(WS["events, half the tolerance"], SB)],
    ["Not events: every Feature cut every 40 ms", rate("every 40 ms"), words(WS["every 40 ms"], SB)],
    ["Not events: every 55 ms", rate("every 55 ms"), words(WS["every 55 ms"], SB)],
    ["Not events: every 80 ms", rate("every 80 ms"), words(WS["every 80 ms"], SB)],
    ["First build, without Pitch, Harmonicity or the bands that follow: noise only", gen_rate("events"), words(WS["events, noise only"], SB)],
    ["First build, without the band levels: Center, Spread and Peak in their place", gen_rate("events"), words(WS["events, no band levels"], SB)],
]
gw_ = {"slt": gw, "bdl": gm}
PER_GROUP = 48          # values in one FeatureGroup of a voice: measured when each Feature first had its own events, 2,218 and 2,245 values a second at 46.7 and 46.3 FeatureGroups a second
by_kind = lambda v: WS[OWN][v]["by_kind"]
share = lambda v, *kinds: pct(sum(by_kind(v).get(k, 0) for k in kinds) / by_kind(v)["total"])
kind_rows = [[label] + ["{:,}".format(round(sum(by_kind(v).get(k, 0) for k in kinds))) for v in SB] for label, kinds in (
    ("The level in each band (18 Features)", ("band",)), ("How far each band follows the Pitch (18 Features)", ("follows",)),
    ("The Tone of each band and its share (36 Features)", ("tone", "tone_share")),
    ("Direction and the direction each band gives (19 Features)", ("direction",)),
    ("Time difference, level difference, Agreement", ("time_difference", "level_difference", "agreement")),
    ("Level, Center, Spread, Peak", ("level", "center", "spread", "peak")), ("Harmonicity and Pitch", ("harmonicity", "pitch")),
    ("Glide and Flutter", ("glide", "flutter_rate", "flutter_depth")))]
kind_rows.append(["<b>All Features</b>"] + ["<b>%s</b>" % "{:,}".format(round(by_kind(v)["total"])) for v in SB])
gen_heard = '''
<h3 id="generate-words">Can it be understood? What a speech recognizer writes down</h3>
<p>As a stand-in for a listener, a speech recognizer (a program trained on ordinary recordings of speech) was given
every clip and wrote down what it heard. The figure is the share of the spoken words it got, over the %(nsent)d
sentences of each voice. A recognizer is not a person: it is a stricter judge of unusual sound than a practiced
listener, and it says nothing about effort. It serves to compare one way of emitting with another.</p>
%(table)s
<p>How to read the table. Each cell gives the woman's voice, then the man's. The middle column counts what was emitted,
in two units. An event is one Feature emitting one value. A FeatureGroup of the first build, or of a fixed slice,
emits every Feature of the sound again, which for a voice is about %(per_group)d values. So the first build's
FeatureGroups come to about %(first_values)s values a second. Each Feature's own events now emit about twice that,
and %(own_of_all)s of what is emitted with no events at all. The yardstick is the kind of sound the review of speech found people understand: it is
made from the recording with ordinary filters, not from what the extractors emit, and it shows that the recognizer
copes with speech carried by noise.</p>
<ul>
<li><b>Each Feature's own events carry the words:</b> %(wown)s, against %(wrec)s for the recorded sentences and
%(wread)s when every reading is emitted with no events at all.</li>
<li><b>One event for the whole sound does not:</b> %(wev)s. The first build cut every Feature at the same moments and
gave each one value for the span between.</li>
<li><b>Moves and holds do equally well:</b> %(wheld)s with holds only. In speech a move seldom lasts more than one or
two readings (the middle one lasts %(mv_mid)s ms), so saying "from x to y" in place of two values saves no events
here. What the moves add is the time a change took, which the Delta needs.</li>
<li><b>Tighter tolerances add events and hardly any words:</b> %(whalf)s at half the tolerances.</li>
<li><b>The first build's loss was mostly one condition.</b> Its change event asked that the pattern move by
%(cdb)g dB and by %(ck)g times the sound's own recent movement. With the second condition taken out it got %(w4)s.
Halving the %(cdb)g dB with the condition left in changed little (%(w2)s). Fixed slices show the same thing from the
other side: every 40 ms %(w40)s, every 55 ms %(w55)s, every 80 ms %(w80)s.</li>
<li><b>The band levels are what makes it speech.</b> Without them the first build's speech gave %(wnb)s.</li>
<li><b>Pitch matters for the woman's voice here and not for the man's.</b> The first build generated as noise only:
%(wnp)s.</li>
</ul>
<h3 id="generate-count">How many events that is, and from which Features</h3>
<p>Events a second for one talker, each Feature emitting its own, averaged over the %(nsent)d sentences of each voice.
A start counts as an event and so does a stop.</p>
%(kinds)s
<ul>
<li><b>It is not sparse.</b> A voice begins a new source after every silence, and every Feature of the new source
starts, and later stops.</li>
<li><b>The band levels give %(sh_band)s of the events and the repeating share of each band %(sh_follows)s.</b> Those two
are what the generators use to make the speech.</li>
<li><b>The Features of place give %(sh_place)s, for a talker who does not move.</b> A %(grid)d ms reading of place
wanders by more than its tolerance. Place needs a longer reading (%(sec_timediff)s).</li>
</ul>
''' % dict(nsent=WH["sentences_per_voice"], grid=GRID, sec_timediff=sec("timediff"),
           table=table(["Sound given to the recognizer", "Emitted a second", "Words it gets"], heard_rows),
           kinds=table(["Kind of Feature", "Woman's voice", "Man's voice"], kind_rows),
           per_group=PER_GROUP,
           first_values=" and ".join("{:,}".format(int(round(gw_[v]["events"]["values_per_second"] * PER_GROUP, -1))) for v in SB),
           own_of_all=" and ".join(pct(WS[OWN][v]["per_second"] / WS[READ][v]["per_second"]) for v in SB),
           wown=ws(OWN), wrec=ws("recorded"), wread=ws(READ), wev=ws("events"), wheld=ws(HELD), whalf=ws(HALF),
           mv_mid=" and ".join(str(GN[v]["own events"]["move_ms"][1]) for v in SB),
           cdb=SET["change_db"], ck=SET["change_k"], w4=ws("events, 4 dB only"), w2=ws("events, half the tolerance"),
           w40=ws("every 40 ms"), w55=ws("every 55 ms"), w80=ws("every 80 ms"), wnb=ws("events, no band levels"), wnp=ws("events, noise only"),
           sh_band=" and ".join(share(v, "band") for v in SB), sh_follows=" and ".join(share(v, "follows") for v in SB),
           sh_place=" and ".join(share(v, "direction", "time_difference", "level_difference", "agreement") for v in SB))
generate = '''
<h2 id="generate">The other way round: from the values back to sound</h2>
<p>If every extractor had a generator that makes what the extractor detects, could what was emitted be turned back
into the sound, and into speech? This section tries it. The generators use nothing but the records: the time and
duration of each hold and each move of each Feature, and its values. No recorded sound goes in.</p>
<p><b>The short answer.</b> Yes for the sounds of the example. For one talker's speech, yes: a speech recognizer used
as a stand-in listener gets %(wrec)s of the words of the recorded sentences and %(wown)s from speech generated out of
each Feature's own events. With every Feature of a sound cut at the same events, as in the first build, it got
%(wev)s. For two talkers at once the answer is still no (<a href="#talkers-words">check 3</a>).</p>
<h3>The generators</h3>
%(gens)s
<p>The generators are fitted by listening to their own result: the generated sound is passed through the same ear, the
level that came out in each band is compared with the level called for, and the difference is corrected once. The mix
of tone and noise in each band of a voice is set the same way. A band made wholly from the tone is heard again first:
a tone whose pitch and level move as a voice's do reads as following the Pitch less than wholly, so the share called
for is taken as a part of what that band reads. Nothing else is tuned.</p>
<h3>Generated speech</h3>
<p>The %(nsent)d sentences of each of the two voices of <a href="#speech">the speech check</a> were extracted and
generated again in several ways. Seven of them can be heard. The yardstick beside them is not generated from what the
extractors emit; it is explained under the table further down.</p>
%(clips)s
%(pics)s
%(heard)s
<h3>Other measures of the same sentences</h3>
%(table)s
<p>How to read the table. Each cell gives the woman's voice, then the man's. "Loudness contours" compares the generated
sentence with the recorded one in the ear's 18 bands: the correlation, over time, of how loud each band is, averaged
over the bands; 1 would be the same contours. The last two columns ask whether the generated speech sounds can still
be named: each generated vowel, read as 18 band levels over its labeled span, is given the name of the vowel whose
average in the <em>recorded</em> sentences it is nearest to, leaving out the sentence it comes from. Only the vowels
spoken at least 15 times are counted (%(nvow)s of them). These are measurements of the sound, not of a listener.</p>
<h3>What these show</h3>
<ul>
<li><b>These measures do not see what the recognizer sees.</b> By vowel names the first build lost little (%(ev_v)s of
vowels keep their name, against %(nat_v)s for the recorded sentences and %(own_v)s from each Feature's own events); by
the words a recognizer gets it lost a good deal. The vowel measure reads each vowel as one average over its span, so
it cannot see detail inside the span.</li>
<li><b>The band levels are what makes it speech.</b> Without them, with Center, Spread and Peak in their place,
%(nb_v)s of vowels keep their name, and with ticks of 0.1 s as well, %(old_v)s.</li>
<li><b>Pitch adds a little to the words and is kept closely.</b> Generated as noise only, %(np_v)s of vowels keep
their name. With Pitch, the Pitch heard again in the first build's generated sound is within %(poff)s of a semitone
of the Pitch that went in, at the middle of the range.</li>
</ul>
<h3>What is still lost</h3>
<p>The author listened to generated clips of the twelve sounds as the extractors were changed, and each loss named was
traced by measurement before anything was changed. What is still lost, by where the loss is:</p>
<ul>
<li><b>In the extractors: several tones in one band, and two notes at once.</b> A source has one Pitch and a band has
one Tone. In the recording of a street a two-tone horn has 20 to 29 separate lines between 700 and 5,200 Hz; the
generated horn holds 3 or 4. A band with five lines has none that holds half its power, so it gets no Tone.</li>
<li><b>In the extractors: a tone that moves fast.</b> A siren that warbles keeps its energy and loses its tone, because
the Tone of a band is read over a stretch longer than the warble.</li>
<li><b>In the extractors: sound whose place cannot be read.</b> Sound that no start claimed goes to the source at its
place. Where the two microphones do not agree on a place, it goes to none: the highest band of the street is chopped
into pieces 40 ms long.</li>
<li><b>In the extractors: a creaky voice.</b> Voice pulses 7 to 16 ms apart with no steady period get no Pitch and are
made from noise.</li>
<li><b>In the simulated ear: everything under 100 Hz and over 6,500 Hz.</b> In six of the ten recordings of real places
a third or more of the power lies under 100 Hz.</li>
<li><b>In the generators: noise beside a loud band.</b> Noise for a band is made through the ear's own channels, which
are wider than a band, so about a tenth of it falls into the bands beside it. In the band above a siren that made
the generated sound 8 dB too loud.</li>
<li><b>In all of them: small steps.</b> A Feature that drifts by less than its tolerance is held flat, and moves when it
has gone a tolerance.</li>
</ul>
<p>What the review of speech leads one to expect: practiced adults understand sentences from the loudness contours of
4 or 5 bands carried by noise, in quiet, when the contours are followed up to about 16 times a second (ESTABLISHED);
children and unpracticed listeners need more. A contour that moves 16 times a second takes at least 32 values a
second to draw. Read every %(grid)d ms there are 50 readings a second to draw from, and at every 5 ms step 200; each
band emits when it has moved. The first build gave about %(ev_c)s values a second in each band, too few by that count.</p>
<h3>Other sounds</h3>
<p>The example sound generated from its Features' own events is under "Hearing what an extractor extracted" above,
each feature's own generator is in that feature's section, and every one of the ten real recordings has a generated
version in <a href="#real">check 1</a>. Sound that no source owns has no Features and so is not generated.</p>
''' % dict(
    grid=GRID,
    gens=table(["Value", "Its generator"], [
        ["Start, stop, Rise time", "Switches the source on at its start and off at its stop. Rise time is used only when the band levels are left out: read at every 5 ms step, they carry the rise"],
        ["The time and duration of each record", "Each Feature follows its own holds and moves; the durations need no generator of their own"],
        ["Level in each band", "Turns each of the ear's channels in that band up or down until the band has the level called for at that moment"],
        ["Pitch", "A stack of overtones at that rate, in place of noise. The rate follows the Pitch at every 5 ms step, so a move is a slide. The stack is kept running, unheard, for %d ms on either side of a stretch with a Pitch" % NOW["keep_running_ms"]],
        ["Tone of each band, and its share", "A tone at that frequency, given that share of the band's power; the rest of the band stays noise. Used only where the source has no Pitch"],
        ["Harmonicity, and the bands that follow the Pitch", "The share of each band that is given to the overtones; the rest is noise"],
        ["Center, Spread, Peak", "Used only when the band levels are left out: a hump of that middle and width, with a bump at the Peak"],
        ["Glide and Flutter", "Not used when the band levels are: each band's own moves already carry the sliding and the swelling"],
        ["Direction, level difference, the direction of each band", "Delays and weakens one of the two channels, band by band"],
        ["Agreement", "No generator: it says how far the place can be trusted, not what the sound is"],
    ]),
    clips='\n'.join(gen_clips),
    pics=figures([("ev-gen-original.png", "The first of the four sentences as recorded: the ear's picture."),
                  ("ev-gen-own.png", "The same sentence generated from its Features' own events alone.")], wide=True),
    table=table(["Generated from", "Emitted a second", "Loudness contours against the recording", "Vowels that keep their name", "Kinds of speech sound that keep their name"], gen_rows),
    ev_v="%s and %s" % (pct(gw["events"]["which_vowel"]["generated"]), pct(gm["events"]["which_vowel"]["generated"])),
    nat_v="%s and %s" % (pct(gw["events"]["which_vowel"]["natural"]), pct(gm["events"]["which_vowel"]["natural"])),
    own_v="%s and %s" % (pct(gw["own events"]["which_vowel"]["generated"]), pct(gm["own events"]["which_vowel"]["generated"])),
    nb_v="%s and %s" % (pct(gw["events, no bands"]["which_vowel"]["generated"]), pct(gm["events, no bands"]["which_vowel"]["generated"])),
    old_v="%s and %s" % (pct(gw["slices of 0.1 s, no bands"]["which_vowel"]["generated"]), pct(gm["slices of 0.1 s, no bands"]["which_vowel"]["generated"])),
    np_v="%s and %s" % (pct(gw["events, no Pitch"]["which_vowel"]["generated"]), pct(gm["events, no Pitch"]["which_vowel"]["generated"])),
    poff="%s and %s" % (gw["events"]["pitch_off_semitones"], gm["events"]["pitch_off_semitones"]),
    ev_c="%s and %s" % (gw["events"]["values_per_second"], gm["events"]["values_per_second"]),
    nvow="%d and %d" % (gw["events"]["which_vowel"]["classes"], gm["events"]["which_vowel"]["classes"]), nsent=GN["sentences_per_voice"],
    heard=gen_heard, wrec=ws("recorded"), wown=ws(OWN), wev=ws("events"))

notlisted = ''
if EV.get("_missing"):
    notlisted = ('\n<h2 id="notlisted">What hearing extracts that is not on this list</h2>\n<p>%s</p>\n<table>\n'
                 '<tr><th>Feature</th><th>In humans and animals</th><th>What the robot would need</th><th>Recommendation</th></tr>\n%s\n</table>\n' % (
                     EV.get("_missing_note", ""),
                     '\n'.join('<tr><td>%s</td><td>%s</td><td>%s</td><td class="%s">%s</td></tr>' % (html.escape(m["feature"], quote=False), html.escape(m["evidence"], quote=False), html.escape(m["needs"], quote=False), m["class"], m["verdict"]) for m in EV["_missing"])))
part = ('<!--audio-start-->\n' + intro + '\n' + '\n\n'.join(section(x) for x in SECTIONS) + saliency + real + speech + talk + generate + notlisted + '\n<!--audio-end-->\n')

closing = '''<!--audio-sum-start-->
<p><b>For hearing, build first:</b> the ear's split into channels; units by start and sources by place; each Feature
emitting its own events (start, hold, move, stop); and as Features the level in each band, Level, Harmonicity, Pitch,
the Tone of each band, and the locus: Direction, worked out from the time difference by a fixed rule, with the time difference, the level
difference and Agreement beside it. Durations need no extractor: every record carries one, and a Delta carries the
time its change took. Starts, loudness, rarity and the robot's own movement go into saliency.</p>
<p><b>Keep or add after that:</b> Center, Spread and Peak as summaries; Glide and Flutter; which bands follow the Pitch;
and the rows marked Add in the table of what is not on the list.</p>
<p><b>Open, for the author:</b> what a FeatureGroup is when each Feature has its own events, and what a tick is
(<a href="#hearing">Part 2</a>, "Events in place of ticks").</p>
<p><b>Wanted and not solved:</b> binding before measuring, cell by cell, so that two talkers at once come through as
two (<a href="#talkers-words">check 3</a>); several tones in one band, two notes at once, and a tone that moves
fast (<a href="#generate">the other way round</a>, "What is still lost"); sound whose place cannot be read; steady
noise, which keeps every band emitting (<a href="#real">check 1</a>); a longer reading for place; emitting a record
before its hold or move has ended; the resonance peaks of the mouth; a voice kept as one thing across its
silences.</p>
<p><b>Depends on the simulation or the robot:</b> echoes and distance need room acoustics, which the example sound
does not have. Up and down need shaped shells around the microphones. Sound above 6,500 Hz needs the microphones read
faster than 16,000 samples a second, and sound under 100 Hz needs the ear's lowest channel set lower.</p>
<!--audio-sum-end-->
'''

# ---------- write into the page ----------
assert '<!--audio-start-->' in s and '<!--audio-sum-start-->' in s
s = re.sub(r'<!--audio-start-->.*?<!--audio-end-->\n', lambda m: part, s, flags=re.S)
s = re.sub(r'<!--audio-sum-start-->.*?<!--audio-sum-end-->\n', lambda m: closing, s, flags=re.S)

vis = '''<!--vis-events-start-->
<h2 style="border:0;margin-top:1.5rem">Events in place of ticks, for sight as well</h2>
<p>Part 2 has no ticks: each Feature of a sound emits its own events, and a Delta carries the time its change took
(see <a href="#hearing">Part 2</a>, "Events in place of ticks"). The same rule would serve sight. Each Feature of a
field would start when the field appears, emit a move when its value goes past its tolerance, and stop when the field
disappears, and each Delta would say how long the change took. A camera still delivers frames, so an event can be
timed no finer than one frame: 0.033 s at 30 pictures a second.</p>
<table>
<tr><th>Visual extractor</th><th>What would change with events</th></tr>
<tr><td>Field (1)</td><td>Its appearing and disappearing become the start and stop of its Features, as for a source of sound.</td></tr>
<tr><td>Light-dark, color, contrast, scale, tilt, line, corners, curvature, texture, outline, size, gradient (2 to 10, 17 to 19)</td><td>Computed as now, and emitted only when a field appears or a value moves past its tolerance. A still scene emits nothing.</td></tr>
<tr><td>Change and onset (11)</td><td>Stops being a feature and becomes what sets the events off.</td></tr>
<tr><td>Direction and speed of movement (12)</td><td>Needs two frames before its first value. It puts steady movement into one value, so a moving thing is not a run of position events.</td></tr>
<tr><td>Whole-view flow (13)</td><td>Becomes essential. When the robot moves every field shifts, and unless the shared shift is removed every field emits on every frame.</td></tr>
<tr><td>Expansion (14)</td><td>A move of Range, with the time it took, gives the rate of approach. Looming stays as a saliency signal.</td></tr>
<tr><td>Depth from two eyes (15), which side owns an edge (16)</td><td>As now, emitted on change.</td></tr>
</table>
<p>Two differences from hearing. A visual value settles in one frame, so nothing has to be filled in over time,
except for movement. And the robot's own movement is the main source of false events, as a new sound over an old
one is for hearing. This box is reasoning, not measurement: the examples in this part are single pictures and pairs of
pictures, with no sequence to count events on. They have not been reworked, so their records still carry a tick and
their Deltas are shown without durations.</p>
<!--vis-events-end-->
'''
if '<!--vis-events-start-->' in s:
    s = re.sub(r'<!--vis-events-start-->.*?<!--vis-events-end-->\n', lambda m: vis, s, flags=re.S)
else:
    assert '<!--shapes-start-->' in s
    s = s.replace('<!--shapes-start-->', vis + '<!--shapes-start-->')
s = s.replace('<p><a href="#hearing">Part 2, on hearing, starts further down.</a></p>',
              '<p><a href="#hearing">Part 2, on hearing, starts further down.</a> It works with events in place of ticks, and ends by turning the extracted values back into sound.</p>')
if 'h3 { margin-top: 2.2rem; }' not in s:
    s = s.replace('</style>', '  h3 { margin-top: 2.2rem; }\n</style>')
# the visual part: the paper's term in place of the platform's word for a FeatureGroup
VIS_WORDS = [
    ("existing shape: a candidate (one FeatureGroup, with a <code>channels</code> dictionary of its features)",
     "existing shape: one FeatureGroup, which the platform's code calls a <code>candidate</code>, with a <code>channels</code> dictionary of its features"),
    ("from the loci of two candidates that", "from the loci of two FeatureGroups that"),
    ("appears in a candidate's channels", "appears in a FeatureGroup's channels"),
    ("One candidate per field, in the platform's existing candidate shape", "One FeatureGroup per field, in the platform's existing record shape"),
    ("One channel on a line candidate", "One channel on a line's FeatureGroup"),
    ("One line is one candidate FeatureGroup with a tilt", "One line is one FeatureGroup with a tilt"),
    ("One candidate per line", "One FeatureGroup per line"), ("One candidate per corner", "One FeatureGroup per corner"),
    ("raises saliency for candidates at those places", "raises saliency for FeatureGroups at those places"),
    ("are the candidates for joining", "are the ones that could be joined"),
    ("picture shift to the candidate", "picture shift to the FeatureGroup"),
    ("and each candidate's leftover", "and each FeatureGroup's leftover"),
    ("An attribute on the candidate that", "An attribute on the FeatureGroup that"),
    ("after each candidate has been matched", "after each FeatureGroup has been matched"),
    ("attribute on the ball's candidate", "attribute on the ball's FeatureGroup"),
    ("per pair of candidates that meet", "per pair of FeatureGroups that meet"),
    ("this tick's list of candidates", "this tick's list of FeatureGroups"),
    ("a reading between two candidates yet", "a reading between two FeatureGroups yet"),
    ('"first_candidate"', '"first_group"'), ('"second_candidate"', '"second_group"')]
for old, new in VIS_WORDS:
    s = re.sub(re.escape(old).replace(r'\ ', r'\s+'), lambda m: new, s)
open(P, 'w').write(s)
bad = sorted(set(c for c in s if ord(c) > 127))
print('sections', len(SECTIONS), 'bytes', len(s), 'non-ascii', bad, 'to fill', s.count('To be filled in'))
