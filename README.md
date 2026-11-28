<img src="./assets/hero.svg" width="100%" alt="Rahul Rajkumar. I build simulators, sports analytics and AI that runs on your own machine. Builds: 1 MeetingScribe, 0 cloud calls. 2 Cricket PI, 23,000+ matches. 3 F1P, 0.174 regret. 4 TripWise, 300 places. 5 VentureScope, 5 modules." />

<p align="center">
  <a href="mailto:rahulrajkumar07@outlook.com">Email</a>
  &nbsp;·&nbsp;
  <a href="https://f1principalsim-orpin.vercel.app/">Play F1P</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/Thatblazerguy?tab=repositories">All repositories</a>
</p>

<br/>

```ts
const rahul = {
  studying:   "CS @ Ramaiah Institute of Technology",
  builds:     ["simulators", "sports analytics", "local-first AI"],
  obsessions: ["cricket", "Formula 1", "clean data models"],
  principle:  "Real problem in, computed numbers out",
  currently:  "teaching MeetingScribe to tell speakers apart",
} as const;
```

## Featured builds

<img src="./assets/flagship-meetingscribe.svg" width="100%" alt="MeetingScribe, offline meeting minutes. Audio in, transcription with faster-whisper, speaker diarization, extraction with spaCy and a local LLM, minutes of meeting out. 0 cloud calls, 169 tests." />

<p align="center"><sub>MeetingScribe is private. I'm happy to walk you through it, <a href="mailto:rahulrajkumar07@outlook.com">just ask</a></sub></p>

<p align="center">
  <a href="https://github.com/Thatblazerguy/CricketPerformanceIntelligence"><img src="./assets/card-cpi.svg" width="49%" alt="Cricket Performance Intelligence. 23,000+ matches modelled delivery by delivery" /></a>
  <a href="https://github.com/Thatblazerguy/f1principalsim"><img src="./assets/card-f1p.svg" width="49%" alt="F1P: Team Principal. 0.174 positions lost per pit call, vs 0.208 for the rule-based engineer" /></a>
  <a href="https://github.com/Thatblazerguy/TripWise"><img src="./assets/card-tripwise.svg" width="49%" alt="TripWise. 0 mocked fares" /></a>
  <a href="https://github.com/Thatblazerguy/VentureScope"><img src="./assets/card-venturescope.svg" width="49%" alt="VentureScope. 3 signal sources: ArXiv, GitHub and market data" /></a>
</p>

<details>
<summary><b>Under the hood</b></summary>

<br/>

| Project | The hard part |
|:--|:--|
| **MeetingScribe** | Streaming ASR that only commits words consecutive hypotheses agree on. Speaker diarization with Silero VAD, ECAPA-TDNN embeddings, automatic speaker-count estimation and Viterbi resegmentation. A deterministic spaCy pass runs before the local LLM, so explicit decisions and deadlines are never hallucinated. |
| **Cricket Performance Intelligence** | Scouting scores shrunk toward the comparison group with empirical Bayes and adjusted for run-rate environment. A Monte Carlo match simulator samples every delivery from phase, matchup and venue rates, and is backtested against real matches. Cosine-similarity player analogues. |
| **F1P** | A pit-strategy network distilled from a Monte Carlo rollout teacher, from 113 ms per decision down to about 55 µs. On held-out circuits its mean regret is 0.174 places vs 0.208 for the rule-based engineer, and it finishes 0.63 places better per car over 200 paired races. |
| **TripWise** | Ranking, scheduling around opening hours, budget fitting and price-drop detection are all deterministic, unit-tested TypeScript. Live fares (Ignav) and hotels (LiteAPI) carry their source and timestamp. When a provider fails, the page says so. |
| **VentureScope** | A multi-agent pipeline that crawls ArXiv, GitHub and market signals, scores them against your own domain and risk profile, and surfaces the whitespace. A Gemini copilot is available from every tab. |

</details>

## More from the garage

| Project | What it is | Built with |
|:--|:--|:--|
| [**CricketDB**](https://github.com/Thatblazerguy/CricketDB) | Normalized relational database for international cricket across Test, ODI and T20I, with a REST API and analytics queries | `SQL` `Node` `HTML` |
| [**ReCircuit**](https://github.com/Thatblazerguy/Recircuit-2) | Repair it, pass it on or recycle it: an answer for any old device in under a minute, with drop-off points around Bengaluru | `HTML` `CSS` `JS` |
| [**RITMUN**](https://github.com/Thatblazerguy/RITMUNUI) | Site and delegate dashboard for the RIT Model UN society, with committees, accounts and the brand | `HTML` `CSS` `JS` |
| [**f1simlogin**](https://github.com/Thatblazerguy/f1simlogin) | The original vanilla-JS F1 management sim with Supabase cloud saves, before it became F1P | `JS` `Supabase` |
| [**BreakFree**](https://github.com/Thatblazerguy/breakupservices) | A tongue-in-cheek landing page for a breakup service. Yes, really | `HTML` `CSS` `JS` |

## Toolbox

<p align="center">
  <img src="https://skillicons.dev/icons?i=ts,js,py,react,vite,tailwind,threejs,electron,nodejs,express,fastapi&perline=11&theme=dark" alt="TypeScript, JavaScript, Python, React, Vite, Tailwind, Three.js, Electron, Node.js, Express, FastAPI" />
  <br/>
  <img src="https://skillicons.dev/icons?i=postgres,mongodb,sqlite,supabase,pytorch,sklearn,docker,git,githubactions,vercel&perline=11&theme=dark" alt="PostgreSQL, MongoDB, SQLite, Supabase, PyTorch, scikit-learn, Docker, Git, GitHub Actions, Vercel" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/faster--whisper-11141C?style=flat-square&logo=openai&logoColor=A3A9B8" alt="faster-whisper" />
  <img src="https://img.shields.io/badge/Ollama-11141C?style=flat-square&logo=ollama&logoColor=A3A9B8" alt="Ollama" />
  <img src="https://img.shields.io/badge/spaCy-11141C?style=flat-square&logo=spacy&logoColor=A3A9B8" alt="spaCy" />
  <img src="https://img.shields.io/badge/SpeechBrain-11141C?style=flat-square&logo=pytorch&logoColor=A3A9B8" alt="SpeechBrain" />
  <img src="https://img.shields.io/badge/Gemini-11141C?style=flat-square&logo=googlegemini&logoColor=A3A9B8" alt="Gemini" />
  <img src="https://img.shields.io/badge/Streamlit-11141C?style=flat-square&logo=streamlit&logoColor=A3A9B8" alt="Streamlit" />
</p>

## On track

<img src="https://raw.githubusercontent.com/Thatblazerguy/Thatblazerguy/output/contributions.svg" width="100%" alt="Contributions in the last year, longest streak, current streak and best day" />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Thatblazerguy/Thatblazerguy/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Thatblazerguy/Thatblazerguy/output/github-snake.svg" />
  <img alt="Contribution grid" src="https://raw.githubusercontent.com/Thatblazerguy/Thatblazerguy/output/github-snake-dark.svg" width="100%" />
</picture>

<br/><br/>

<a href="mailto:rahulrajkumar07@outlook.com"><img src="./assets/footer.svg" width="100%" alt="Box, box. Got a role, an idea or a cricket stat to argue about? Email rahulrajkumar07@outlook.com" /></a>

<p align="center"><sub>Every figure on this page comes from the repositories above</sub></p>
