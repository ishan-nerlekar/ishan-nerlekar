### Hi, I'm Ishan 👋

Systems software engineer at Arista Networks, working on Wi-Fi access-point software in Go, Python and C. Outside work I build evaluation infrastructure for AI agents and test whether benchmark graders can be trusted.

**Highlights**
- 🔍 Audited the graders of **15 eval and RL libraries**: **38 issues and 16 PRs in 13 projects**, found with one tool that points at any grader (Inspect, lm-evaluation-harness, any Python function or command) with no per-grader code
- ✅ Merged in GitNexus: [the agent benchmark's `list_repos` oracle accepted a filter on the wrong field](https://github.com/abhigyanpatwari/GitNexus/pull/4154); my [review-scoring issue](https://github.com/abhigyanpatwari/GitNexus/issues/4296) was fixed in #4301
- 📏 Measured on real data: OpenCompass's MT-Bench parser silently drops **35 of 5,440** published GPT-4 judgments, mostly 10s, 9s and 1s ([#2781](https://github.com/open-compass/opencompass/pull/2781)); LiveBench's maintainers confirmed a scoring bug I reported and re-scored 2,432 answers ([#599](https://github.com/LiveBench/LiveBench/pull/599))
- 🧪 Terminal-Bench: **12 lenient verifiers** in 2.0, confirmed under Harbor and filed with test fixes ([#92–#103](https://github.com/harbor-framework/terminal-bench-2/issues/92)); in 4.0, **24 wrong solutions** that score full reward, 8 new issues ([#2730–#2737](https://github.com/harbor-framework/terminal-bench/issues/2730)) and 3 fix PRs
- 🛠️ UK AISI Inspect: scorer bugs filed on inspect_ai and inspect_evals; fix PR for [curly quotes and dashes in `exact()`/`f1()`](https://github.com/UKGovernmentBEIS/inspect_ai/pull/6897)
- 🔧 PR to Prime Intellect verifiers: [zero reward for format violations](https://github.com/PrimeIntellect-ai/verifiers/pull/3106)
- 🧠 [KernelMind](https://github.com/ishan-nerlekar/KernelMind): the grader auditor, a Docker harness for coding agents, and 20 validated systems-debugging tasks
- 🩺 [ICD-11 Note Coder](https://github.com/ishan-nerlekar/icd11-note-coder): BM25 retrieval over WHO terminology with LLM reranking, budget caps and a no-model fallback

**Writing**
- [I pointed one tool at the graders behind 15 eval and RL libraries](https://thegradersaidyes.hashnode.dev/i-pointed-one-tool-at-the-graders-behind-15-eval-and-rl-libraries)
- [I stress-tested Inspect's scorers](https://thegradersaidyes.hashnode.dev/i-stress-tested-inspect-scorers)
- [The verifier is the weakest link: Prime Intellect's RL environments](https://thegradersaidyes.hashnode.dev/the-verifier-is-the-weakest-link-prime-intellect-s-rl-environments)
- [A Second Look: auditing Terminal-Bench 4.0](https://thegradersaidyes.hashnode.dev/a-second-look-auditing-terminal-bench-4-0-after-the-big-audit)
- [The Grader Said Yes: auditing Terminal-Bench 2.0](https://thegradersaidyes.hashnode.dev/the-grader-said-yes-auditing-terminal-bench-2-0-with-near-miss-solutions)

**Stack:** Go · Python · C/C++ · Linux · Docker · LLM APIs · Inspect · lm-evaluation-harness · Harbor

🌐 [Portfolio](https://ishannerlekar.vercel.app) · 💼 [LinkedIn](https://linkedin.com/in/ishan-nerlekar-41a992200/)
