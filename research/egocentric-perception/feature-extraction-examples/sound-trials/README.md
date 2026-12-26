# Trial and scoring scripts for the sound feature extractors

These scripts made the clips of the trial page (`../sound-step-comparisons.html`) and the scores quoted there
and in the hearing part of the examples page (`../index.html`). The extractors as they stand are not here: they
are in `../current_audio_extractors.py`, which holds the last kept trial (clip 11) in one module.

Run each script from the folder above this one, for example

    python3 sound-trials/differences_a_listener_could_hear.py selfcheck

They read the clips in `../snd/` and the voices in `../speech/`. Those are experiment data and are not in the
repository, so a fresh copy can read these scripts but cannot rerun them until the sound is there.
`heard_from_switch_on.py` keeps what the simulated ear heard in `tmp/heard-from-switch-on/` at the top of the
repository (1.4 GB, ignored by git) and makes it again when it is missing.

| Script | What it is |
|---|---|
| `differences_a_listener_could_hear.py` | The measure: where a generated clip differs from its recording in ways a listener could hear |
| `scores_of_every_clip_side_by_side.py` | The totals of that measure for several clips, for the twelve studied sounds and the eight never studied |
| `sounds_never_studied.py` | Builds and scores the eight sounds that are never studied; only their totals are read |
| `current_extractors_give_clip_11.py` | The check that `../current_audio_extractors.py` gives clip 11 of every studied sound, sample for sample |
| `sound_step_comparisons.py` | Makes clips 1 to 6 and builds the trial page from `sound_step_comparisons.json` |
| `quality_steps.py`, `close_pitch_trial.py` | The steps from a recording to a generated clip, and the Pitch followed closely |
| `two_trials_for_named_losses.py` | Clips 5b and 7: the Peak played as a tone, and each band judged on its own |
| `tone_in_each_band_trial.py` | Clips 5c and 8: a Tone read in each band |
| `pitch_over_its_own_periods.py` | Clip 9: the Pitch read over four of its own periods |
| `what_makes_the_voices_raspy.py` | Clips 10 and 10b: less noise in voiced sound |
| `levels_at_every_step.py` | Clip 11: the level of each band read at every 5 ms step, and the trial of clip 12 that was taken out |
| `heard_from_switch_on.py` | A real place as heard from the moment the ear is switched on, kept on disk |
| `extraction_or_generation.py` | Whether a difference comes from the extractors or from the way sound is made back from them |
| `strongest_tone_over_time.py` | The strongest tone of a recording over time, read from the recording itself |

Some docstrings name other scripts as "a one-off check, not kept in the repository". Those were single
measurements made along the way.
