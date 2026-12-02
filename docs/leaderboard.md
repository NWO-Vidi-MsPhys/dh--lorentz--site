# Leaderboard

Every run submitted for a task's test pages, scored against their hidden answers with the task's metric: one tab per
task. Submissions are open until **Friday 11 December 2026, 23:59 CET**.

[Open the leaderboard on its own page](https://glsch-lorentz-workshop-leaderboard.hf.space){ .md-button target="_blank" rel="noopener" }

<iframe class="leaderboard" src="https://glsch-lorentz-workshop-leaderboard.hf.space"
        title="The workshop's leaderboard" loading="lazy"></iframe>

The leaderboard sleeps when no one uses it: when it shows nothing, wait a minute or two while it starts.

## How to submit

With the toolkit, in Python:

```python
from lorentz_toolkit.submit import submission_summary, submit

answer = submit(predictions, team="your team", task="colophons", description="Boxes around the last lines")
print(submission_summary(answer))
```

or from the command line:

```
dh--lorentz--toolkit submit colophons predictions.json --team "your team" --description "Boxes around the last lines"
```

Without the toolkit, the leaderboard's page has an upload form for the predictions' JSON file, and any language can
post to its `/api/submit`. The team's name is yours to choose; each run gets a name of its own and an optional
description. The [toolkit's README](https://github.com/NWO-Vidi-MsPhys/dh--lorentz--toolkit#submitting) says it all:
the formats, the names, the checks, the answers.
