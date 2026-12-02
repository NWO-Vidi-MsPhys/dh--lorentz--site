# Practical information

The venue and the week, from the Lorentz Center; then what you need for the tasks: the data, the toolkit, and the
services the workshop provides (GPU pods, OpenRouter, Dify). The Lorentz Center's
[visitors' page](https://www.lorentzcenter.nl/visit-us.html) has the latest on travel and the venue.

## Getting there

**The address:** [Lorentz Center@lambda, Niels Bohrweg 1, 2333 CA Leiden](https://www.google.com/maps/place/Lorentz+Center+%40+Snellius/@52.1694869,4.4567378,17z)
(Bio Science Park), on the 2nd floor of the Snellius building. For a navigation system, use Niels Bohrweg 4.

**By train:** a direct train runs every 15 minutes from Schiphol Airport to Leiden Centraal. From the station:

- **on foot:** about 25 minutes;
- **by taxi:** about 10 minutes, around €15;
- **by bus:** to the stops Bio Science Park-Oost / Plesmanlaan, Wassenaarseweg/Corpus or Niels Bohrweg. Plan the
  journey with [9292](https://9292.nl/en).

**By car:** the parking lot needs registering in advance: write to the Lorentz Center's workshop coordinator (listed
on the [workshop's page](https://www.lorentzcenter.nl/universal-access-to-medieval-manuscripts.html)) by 3 December.

**By bike:** you can rent a bicycle at the Lorentz Center, €5 per person per day, **in cash only** (there are cash
machines at the airport and near the station).

## During the week

- **Registration** opens on Monday at 9:30. You receive a **visitor keycard** for the Lorentz Center, the lecture
  room, the common room and the break-out rooms.
- **Internet:** eduroam, throughout the Lorentz Center. You receive the login by e-mail from *eduroam Visitor Access*
  (noreply@eduroam.nl), with the subject "Temporary access to the eduroam Wi-Fi network (on behalf of Leiden
  University)".
- **Bring a laptop:** you need your own device to present in the lecture room, and to work on the tasks.
- **Lunch:** vouchers for the week, handed out at the start, for the restaurant on the 1st floor of the Snellius
  building.
- **The welcome reception** is on Monday from 17:00, at the Lorentz Center.
- **The workshop dinner** is on Wednesday at 18:00: a list goes round at the start of the week to sign up and give
  your dietary requirements.
- **The hotel**, if you asked for one: it has sent you a payment link; the room is confirmed once paid by the date
  it gives.
- **Facilities:** the Lorentz Center is accessible to people with disabilities, and has a quiet/prayer room and a
  nursing room. Ask the Lorentz Center's staff if you need assistance.
- **Code of conduct:** please read the Lorentz Center's
  [code of conduct](https://www.lorentzcenter.nl/code-of-conduct.html) before the workshop.

## The data

All the tasks' data is in one SURFdrive folder, a folder per task:
**[the workshop's data on SURFdrive](https://surfdrive.surf.nl/s/YFdPW5raGABtNyg)**. Each task's folder has its
`README.md` (the text of the [task's page](tasks/colophons.md)), its splits, a sample submission and checksums.

!!! warning "The images are for the workshop only"
    The page images come from the libraries' digital collections, under their own terms. They're shared for the
    workshop only: please use them there, and don't pass them on.

On a team's GPU pod, the data is already there, in `/workspace/data`.

## The toolkit

A Python package that loads each task's data, draws its pages, runs simple baselines, scores predictions with the
leaderboard's metric, and submits them. With Python 3.10 or newer:

```
pip install git+https://github.com/NWO-Vidi-MsPhys/dh--lorentz--toolkit
```

In a notebook (in Colab, say), the same with `%pip install`. Its only dependency is Pillow 9.0 or newer, which Colab
already has. A task's notebook, in the toolkit's `notebooks/` folder, loads its data, runs the baselines and submits:
`colophons.ipynb` for the colophons, the others' as they come. The [toolkit's README](https://github.com/NWO-Vidi-MsPhys/dh--lorentz--toolkit) is the reference.

## GPU pods

A team that wants one gets a GPU machine of its own, on Runpod, for the hackathon: an NVIDIA RTX PRO 6000 with 96 GB
of GPU memory, reached over SSH. The task's data and the toolkit are already on it.

- **To ask for one:** by **Monday 7 December in the evening**, send your team's name and each member's **public** SSH
  key (the file ending in `.pub`) to [gleb.schmidt@ru.nl](mailto:gleb.schmidt@ru.nl).
- **From Tuesday,** the organisers send each team its pod's address.
- **On Friday 11 December at 17:00,** the pods are deleted, with everything on them: push your code and copy your
  results out before.

Making a key, connecting (from a terminal, VS Code or PyCharm), where things are, Python, long jobs and what to do
when something goes wrong: **[your team's GPU pod](gpu-pod.md)**.

## OpenRouter

[OpenRouter](https://openrouter.ai) gives access to many language models, commercial and open, through one API. Each
team gets **an API key of its own, with a spending cap**, to use language models in its pipelines or in Dify. The
organisers send it to the team privately.

!!! danger "Keep the key to your team"
    Don't commit it, paste it into a notebook you share, or post it anywhere: whoever has the key spends the team's
    budget. Keep it in an environment variable, as below.

OpenRouter's API is compatible with OpenAI's, so OpenAI's Python client works with it (`pip install openai`):

```python
import os
from openai import OpenAI

client = OpenAI(base_url="https://openrouter.ai/api/v1", api_key=os.environ["OPENROUTER_API_KEY"])
response = client.chat.completions.create(
    model="openai/gpt-4o-mini",
    messages=[{"role": "user", "content": "Expand the abbreviations: Explicit liber primus. Deo gracias."}],
)
print(response.choices[0].message.content)
```

The model's name is the one [OpenRouter's list of models](https://openrouter.ai/models) gives, e.g.
`openai/gpt-4o-mini` or `anthropic/claude-sonnet-4.5`; the list also says which models take images, and what each
costs. A model that takes images takes a page too, as a `data:` URL or a link.

## Dify

[Dify](https://dify.ai) builds applications on language models without code: chat assistants, workflows,
knowledge bases to search. Every participant is invited by e-mail into the workshop's Dify workspace: follow the
invitation to log in. The workspace's models, through OpenRouter, are ready to use there, with no key of your own.

Lighter versions of the tasks, built in Dify, come during the week; this page will link them.
