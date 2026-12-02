# Leaderboard

Every submitted run is scored against hidden answers with the task's metric. Each task or, when applicable, subtask has
a dedicated tab. Submissions are open until the end of the workshop.

[Open live leaderboard](https://glsch-lorentz-workshop-leaderboard.hf.space){ .md-button target="_blank" rel="noopener" }

<iframe class="leaderboard" src="https://glsch-lorentz-workshop-leaderboard.hf.space"
        title="The workshop's leaderboard" loading="lazy"></iframe>

The leaderboard sleeps when no one uses it: when it shows nothing, wait a minute or two while it starts.

## Submission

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

Without the toolkit, the leaderboard's page has an upload form for the predictions' JSON file.
Submission is also possible via a post request to `/api/submit`. 

The team's name is defined by the task; each run automatically gets a name and may have an optional
description. 

For details, see [toolkit's README](https://github.com/NWO-Vidi-MsPhys/dh--lorentz--toolkit#submission). Expected structure of `predictions.json` can be found in the tasks' descriptions.
