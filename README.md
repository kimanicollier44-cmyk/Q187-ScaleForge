# Q187-ScaleForge 🏗️

![cover](assets/cover.png)

![Python](https://img.shields.io/badge/python-3.12-blue) ![Offline](https://img.shields.io/badge/offline-deterministic-purple) ![Fleet](https://img.shields.io/badge/Q187-fleet%20ops-blue) ![License](https://img.shields.io/badge/license-MIT-green)
![Role](https://img.shields.io/badge/role-scale-orange)

## What is this about? 📖

Q187-ScaleForge plans the family's growth: it generates the next 187-name wave in the family style, collision-checked against the full 9,537-name bank in Q187x51, and plans data-module splits that keep every file under the GitHub connector's ~5.2 MB request cap.

## What this does? ⚙️

- `wave <n>` generates exactly 187 unique names, zero collisions vs the 9,537-name bank
- `split <engine>` reports each file's size and how many modules it needs under the cap
- `plan` prints the next engine (Q187x52, 9,724 divisions) with names and split reference

## How does this works? 🪜

1. **Load the 9,537-name bank from Q187x51's data modules**
2. **Generate candidate names from the family modifier/topic/suffix pools with a wave-seeded shuffle**
3. **Drop any name that collides (exact or case-insensitive) until 187 remain**
4. **For splits, walk file lines and count modules at 92% of the cap**

## Requirements? 🧰

- Python 3.12 (pure standard library)
- No network access needed — fully offline and deterministic 🔒
- The Q187 family workspace on disk (engine dirs under `~/workspace/`)

## Who is this for? 🎯

- Darion Kellar — owner and operator of the Q187 fleet 👑
- Anyone maintaining, scaling, testing, or deploying the 51 Q187 engines + Repo-DivisionX
- Reviewers who want receipt-backed, reproducible fleet state

## Who is this against? 🚫

- Ad-hoc spreadsheets and hand-kept fleet lists that drift from the engines
- Tools that invent values — every number here traces to a report, a receipt, or a live local run
- Anything that needs a cloud account, a token, or a network call to answer a fleet question

## Where to install this? 📍

- In the Q187 workspace, next to the engines it serves: `~/workspace/q187-scaleforge/`
- Any machine with Python 3.12 — laptop, VM, or container 🐳

## How to install this? 🛠️

```bash
cd ~/workspace/q187-scaleforge
python main.py checks        # self-verification, prints CHECKS n/n
python main.py wave 52   # first working mode
docker build -t credkellar/q187-scaleforge .   # optional container
docker run --rm credkellar/q187-scaleforge
```

## Modes 🕹️

| Command | What it does |
|---|---|
| `python main.py checks` | wave + split self-verification |
| `python main.py wave 52` | generate the next 187 names |
| `python main.py split q187x51` | module plan for an engine dir |
| `python main.py plan` | the Q187x52 build plan |

## Flowcharts per script 🗺️

### `main.py`

```mermaid
flowchart TD
    A["▶️ Start: python main.py"] --> B["Parse mode + args"]
    B --> C["Load seeded fleet data"]
    C --> D["Run the requested mode"]
    D --> E["Print deterministic output"]
    E --> F["✅ Exit 0"]
```

### `make_cover.py`

```mermaid
flowchart TD
    A["▶️ Start"] --> B["Open 2736×912 canvas"]
    B --> C["Draw panels + grid"]
    C --> D["Render title: Q187-ScaleForge"]
    D --> E["💾 Save assets/cover.png"]
```

### `conftest.py`

```mermaid
flowchart TD
    A["🧪 pytest starts"] --> B["conftest puts repo root on sys.path"]
    B --> C["tests import main"]
    C --> D["✅ Fixtures ready"]
```

### `tests/test_main.py`

```mermaid
flowchart TD
    A["🧪 Collect tests"] --> B["Run checks-mode test"]
    B --> C["Run per-mode tests"]
    C --> D["Assert counts + receipts"]
    D --> E["✅ All passed"]
```

### `Dockerfile`

```mermaid
flowchart TD
    A["🐳 docker build"] --> B["FROM python:3.12-slim"]
    B --> C["COPY the proven file set"]
    C --> D["CMD python main.py checks"]
    D --> E["✅ Container self-verifies"]
```

## Full project structure 🌳

```text
q187-scaleforge/
├── ABOUT.txt            # 📄 exactly-350-char description
├── Dockerfile           # 🐳 container, COPY set proven by checks
├── README.md            # 📖 this file
├── assets/
│   └── cover.png        # 🖼️ 2736×912 cover
├── conftest.py          # 🧪 pytest path setup
├── main.py              # 🐍 the tool (stdlib only)
├── make_cover.py        # 🎨 cover factory (Pillow)
├── requirements.txt     # 📦 dependency note
└── tests/
    └── test_main.py     # 🧪 pytest suite
```

## Verified ✅

- `python main.py checks` — see the live CHECKS line when run; the build report records it
- pytest suite in `tests/` — run with the family venv
- Dockerfile COPY set proven: checks pass in a temp dir holding exactly those files

*Part of Darion Kellar's Q187 fleet-ops deck — 10 tools for 52 engines. 🛰️*
