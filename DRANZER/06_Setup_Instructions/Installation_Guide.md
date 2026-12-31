# Installation guide: Team DRANZER, Takrarsathi

You need Git, Python 3.12, [uv](https://docs.astral.sh/uv/) and Node 22 or newer. **No keys and no database are needed.**

## 1. On your computer

```bash
git clone https://github.com/Atharvchaskar008/DRANZER-Takrarsathi-HackFusion4.git
cd DRANZER-Takrarsathi-HackFusion4/DRANZER/01_Source_Code/Other_Files
python assemble.py
cd ../../run
uv run start.py
```

`assemble.py` puts the folders back into the layout in which the project runs. `start.py` installs what is missing and starts everything.

| What | Address | Sign in |
|---|---|---|
| Officer dashboard | http://localhost:5173 | `collector`, password `takrarsathi-on-this-computer` (made for local use only) |
| Citizen app | http://localhost:8081 | No number, or a made-up number with code `123456` |
| API documents | http://localhost:8000/docs | |

Cases are kept in memory and disappear when you stop `start.py`.

## 2. With Docker

In the folder `run`: copy `env.example.txt` to `.env`, fill in your own values, then run `docker compose up -d --build`. This starts the backend and the dashboard.

## 3. Android

Install: open the [install page](https://expo.dev/accounts/atharvchaskar333s-team/projects/nivaran-citizen/builds/4fa209c5-49be-4e28-8c1d-87a3324f5286) on the phone. If Android warns about an unknown app, allow this source. The app talks to the live server.

Build your own: `cd frontend/citizen-app`, `npm ci`, `eas login`, `eas build --platform android --profile preview` (needs your own Expo account).

## 4. Your own PostgreSQL

Set `DATABASE_URL`, then in `backend`: `uv run python scripts/run_migrations.py` and `uv run python scripts/seed_supabase.py --skip-embeddings`.

## 5. Tests

In `backend`: `uv run pytest -q` and `uv run python scripts/extension_demo.py`.
