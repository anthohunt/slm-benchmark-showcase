**English** · [Français](README.fr.md)

# Small-model benchmark

[![checks](https://github.com/anthohunt/slm-benchmark-showcase/actions/workflows/checks.yml/badge.svg)](https://github.com/anthohunt/slm-benchmark-showcase/actions/workflows/checks.yml)

**The same 28 questions for every small language model (SLM), scored by fixed rules, with no human or LLM judge.** Built to choose a model for an agent that runs on a VR headset or a phone.

> **Showcase repository.** The code, the full question set and the results are private, in the school's repository. This page describes the bench; the preview below shows a few question titles and scores from recorded runs.
>
> **Status.** Built for a summer 2026 internship: 146 runs recorded between 1 and 10 August 2026. Since 16 November 2026 only Gemma 4 8B is installed on the shared model server, so the small target model (LFM2.5-1.2B) no longer runs.

![A recorded run (Gemma 4 8B): the model's tree and the reference side by side in 3D, then a causal chain](docs/demo.webp)

<details><summary>French interface</summary>

![Un run enregistré (Gemma 4 8B) : l'arbre du modèle face à la référence en 3D, puis une chaîne causale](docs/demo.fr.webp)

*French interface; the questions and graph nodes stay in English, as in the course.*

</details>

*A run recorded on the real bench, opened in replay (no model running): the results grid, the model's answer and the reference as 3D graphs, then a causal chain.*

## Features

- **Results grid.** Every recorded run, question by question, in one grid. The questions of the next run are ticked in the same grid.
- **Replay, compare.** A run opens in a side panel: replay its recorded answers question by question, compare it with another run, or reuse its settings. A live run fills its own column as each question is scored.
- **Detail.** Each question opens on the model's answer and the reference as 3D graphs (rotate, tap a node for its name; 2D on request), then the failed checks and the raw output.
- **Prompt versions.** System prompts are saved as versions per question family; an unsaved edit is flagged in the run's name.

## Method

- **Questions.** 28 in three families: 5 performance indicator trees, 6 causal chains, 17 multiple-choice questions on the course, answered with retrieval from it (RAG).
- **Settings.** The model, the target hardware (Quest 3 headset, 8 or 12 GB smartphone, 16 GB laptop, 32 GB workstation, server) and the system prompt. The hardware sets the context window; devices the model does not fit on are struck out.
- **Checks.** Each answer is validated against a schema, then checked: tree or chain structure, allowed transitions between node types, exact letter for multiple choice.
- **Score.** Main score: number of questions fully correct.

## Architecture

![Bench architecture: the browser starts a run on the school server; the bench searches the course index for multiple-choice questions, asks the model served by Ollama, scores the JSON answer with fixed rules, stores the result and shows each question live](docs/architecture.svg)

<details><summary>French diagram</summary>

![Architecture du banc : le navigateur lance une série sur le serveur de l'école ; le banc cherche dans l'index du cours pour les QCM, interroge le modèle servi par Ollama, note la réponse JSON par des règles fixes, enregistre le résultat et affiche chaque question en direct](docs/architecture.fr.svg)

</details>

## Deployment

- **Hosting.** Docker container on a school server since July 2026, reachable only through the school VPN; no public demo.
- **Models.** The school's shared Ollama server. Models ran on CPU in August 2026; on 16 November 2026 the server loaded them on GPU. These latencies say nothing about a headset.

## Limits and next steps

- Results are not published here: the questions and scores belong to the school.
- Not done yet: storing the exact prompt text with each run, repeating a question to measure variance, keeping the raw output of complete failures.

## Stack

Python, uv, pydantic-ai, Pydantic, LangChain, Chroma, nomic-embed-text, Three.js, Docker Compose.

---

**Anthony Hunt** · [ingevision.cloud](https://ingevision.cloud/?lang=en&p=banc-slm) · [LinkedIn](https://www.linkedin.com/in/anthony-hunt-3948a9196) · [GitHub](https://github.com/anthohunt)
