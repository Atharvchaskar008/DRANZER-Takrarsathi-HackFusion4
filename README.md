# Takrarsathi · तक्रारसाथी

**Team DRANZER** · HackFusion 4.0 · *Agentic AI for Intelligent Grievance Redressal*

Report a public problem in Marathi, Hindi or English, by voice, text or photo. AI reads it, fixed rules and people decide, and only the citizen closes the case.

![Architecture](DRANZER/02_Documentation/Architecture_Diagram.png)

## Live links

| What | Link |
|---|---|
| Citizen website | https://www.takraarsathi.in |
| Officer dashboard | https://www.takraarsathi.in/officer/ (the team gives judges a login) |
| Android app | [Install page of the newest APK](https://expo.dev/accounts/atharvchaskar333s-team/projects/nivaran-citizen/builds/4fa209c5-49be-4e28-8c1d-87a3324f5286) |
| Decision traces | [GRV-2026-0043](https://cloud.langfuse.com/project/cmx6itp0h01tcad0j9ua78vqt/traces/4ba8fe1a16f2f4cdbb1fc9dd33068b81?observation=be9ad78b48a0a743) · [GRV-2026-0042](https://cloud.langfuse.com/project/cmx6itp0h01tcad0j9ua78vqt/traces/8d0278a3de2ed52aae330d6885397a05?observation=9b4515fed843774b) · [GRV-2026-0040](https://cloud.langfuse.com/project/cmx6itp0h01tcad0j9ua78vqt/traces/569f5b165a83392c473da7fc3970ddfc?observation=d0fa151a251c6ba3) (open without a login) |

## The problem and our answer

Complaint portals are mostly forms: citizens do not know which office is responsible, officers sort by hand, and cases are "closed" without a repair.
Takrarsathi asks one question at a time, shows a summary before anything is filed, finds the responsible department of Nanded district, warns officers early, and records the reason for every decision.

## The six agents

| Agent | Job |
|---|---|
| Intake | Category, department, deadline; hides the exact place when needed |
| RAG | Finds similar past cases and recent reports of the same problem |
| Policy | Fixed rules decide whether a person must look first |
| Decision | Deadline, delay risk and priority, with reasons |
| Action | Saves the case, sends the work order, writes the log, tells the citizen |
| Case Officer | Follows the case and suggests the next step to the officer |

The first five run in a fixed order in LangGraph. No model can skip a step.

## All seven extensions

1. **Live rule changes.** Rules V1 to V4 are swapped on the running system. A preview shows every affected complaint before approval. Faulty files are refused with row and reason.
2. **Attacks on the AI.** Orders hidden in a complaint are blocked and logged. The real problem still goes to the right office.
3. **Work of several offices.** One complaint becomes linked tasks. The road waits for the pipe, the street light does not. Hand-off loops stop.
4. **Photo proof.** Copied, cut or doubtful repair photos are flagged. A person decides.
5. **Silent citizens and offline phones.** Unsent complaints stay on the device. Reminders are sent. Silence never closes a case.
6. **Recurring places.** Repairs that break again at one place are shown as a pattern, and an officer can order an inspection.
7. **Reopening and escalation.** "Not fixed" goes to the supervisor, then to the district head, under the same number.

## More than the task asked for

- One chat for the website, Android, WhatsApp, SMS, phone and email. Some of these need a linked number or key.
- 21 government schemes with their official sources.
- Five officer roles; each sees only its own work. The district head can open any officer's page (in this source code).
- A 3D map of Vishnupuri as the front page.
- A decision log in which a changed entry shows.

## Technology

FastAPI, LangGraph, Python 3.12 · React 19, Vite, Tailwind CSS · Expo 58, React Native, three.js · PostgreSQL with pgvector (Supabase) · Sarvam, Gemini, ElevenLabs · Langfuse · Twilio · Docker, AWS EC2, Vercel, GitHub Actions

## Screens

| Citizen | Officer |
|---|---|
| ![Citizen app](DRANZER/03_Demo/Screenshots/Citizen_App/app-start.png) | ![Officer dashboard](DRANZER/03_Demo/Screenshots/Officer_Dashboard/officer-today.png) |

All pictures: [Screenshots](DRANZER/03_Demo/Screenshots)

## Set it up

No keys and no database are needed: see the [Installation guide](DRANZER/06_Setup_Instructions/Installation_Guide.md).

## What is where

| Folder | Content |
|---|---|
| [01_Source_Code](DRANZER/01_Source_Code) | Frontend, backend, database, other files |
| [02_Documentation](DRANZER/02_Documentation) | Overview and architecture |
| [03_Demo](DRANZER/03_Demo) | Screenshots |
| [04_Test_Cases](DRANZER/04_Test_Cases) | Test report and sample data |
| [05_Presentation](DRANZER/05_Presentation) | Slides |
| [06_Setup_Instructions](DRANZER/06_Setup_Instructions) | Installation, requirements, settings |

This is a prototype with the organisers' made-up data. It is not an official government service.
