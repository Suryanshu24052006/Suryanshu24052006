## Suryanshu Gautam Chandel

B.Tech student at IIT (BHU) Varanasi. I build full-stack web apps and LLM systems, and I measure how they behave under load.

[LinkedIn](https://www.linkedin.com/in/suryanshu-chandel-43866736a/) · [All 16 projects in interactive 3D](https://suryanshu24052006.github.io/Suryanshu24052006/)

**Languages:** TypeScript, Python, C++, SQL<br>
**Web:** React, Node.js, FastAPI, WebSockets, Server-Sent Events<br>
**Data and infrastructure:** PostgreSQL, Redis, Docker, GitHub Actions<br>
**ML and LLMs:** PyTorch, QLoRA, GRPO, LangGraph, MCP, LightGBM, ONNX

## 16 projects and how they work

The dots show data moving through each system. Click a diagram to rotate it in 3D. Blue is a processing step, purple the core engine, amber a data store, red a check, green the output. The Render demos sleep when idle, so a first visit can take a minute.

### Weave

Collaborative editor that keeps working offline, built on a CRDT written from scratch. 100 people typing in one document: **39,500 deliveries/s, p95 under 200 ms**, every copy identical.

[Code](https://github.com/Suryanshu24052006/Weave) · [Live demo](https://weave-majb.onrender.com) · TypeScript, React, Node.js, WebSockets, SQLite

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#weave"><img src="docs/img/weave.webp" alt="Animated 3D diagram of how Weave works" width="100%"></a>

### FinReason

Qwen3-1.7B fine-tuned on a 6 GB laptop GPU to answer numeric questions on financial reports. **FinQA test accuracy 29.1% → 65.0%.** The model writes the calculation and a safe interpreter runs it.

[Code](https://github.com/Suryanshu24052006/Finreason) · [Examples](https://huggingface.co/spaces/Suryanshu1000/finreason) · PyTorch, QLoRA, GRPO, llama.cpp, FastAPI

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#finreason"><img src="docs/img/finreason.webp" alt="Animated 3D diagram of how FinReason works" width="100%"></a>

### KubeSleuth

Investigates Kubernetes outages and writes the root-cause report, with read-only access. Its rules and LLM agent together found the cause in **15 of 18 live runs** (rules alone 10 of 18, agent alone 8 of 17).

[Code](https://github.com/Suryanshu24052006/kubesleuth) · [Replays](https://suryanshu24052006.github.io/kubesleuth/) · LangGraph, MCP, Kubernetes, Prometheus, Loki

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#kubesleuth"><img src="docs/img/kubesleuth.webp" alt="Animated 3D diagram of how KubeSleuth works" width="100%"></a>

### RepoLens

Answers questions about a codebase and checks every `file:line` citation. On 100 SWE-bench Lite issues, hybrid search put the right file in the top 5 for **79%, against 64% for BM25** (p = 0.0004).

[Code](https://github.com/Suryanshu24052006/Repolens-) · [Live demo](https://suryanshu24052006.github.io/Repolens-/) · Python, BM25, embeddings, AST call graph

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#repolens"><img src="docs/img/repolens.webp" alt="Animated 3D diagram of how RepoLens works" width="100%"></a>

### CiteGuard

Document Q&A that shows an exact quote or refuses. On 115 held-out questions about the FastAPI docs, it **refused 88% of out-of-scope questions; plain RAG refused none**.

[Code](https://github.com/Suryanshu24052006/citeguard-rag) · [Live demo](https://citeguard-rag-xjrp.onrender.com) · FastAPI, Qdrant, SQLite FTS5, cross-encoder

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#citeguard"><img src="docs/img/citeguard.webp" alt="Animated 3D diagram of how CiteGuard works" width="100%"></a>

### PermVault-RAG

Company document search that applies access rules **before** searching, so a page you may not see is never searched, scored or cited. CI fails if any query skips the filter.

[Code](https://github.com/Suryanshu24052006/permvault-rag) · [Live demo](https://permvault-rag.onrender.com) · FastAPI, LangGraph, Qdrant, MCP, Next.js, Three.js

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#permvault"><img src="docs/img/permvault.webp" alt="Animated 3D diagram of how PermVault-RAG works" width="100%"></a>

### VeriConflict-RAG

Document Q&A for files that contradict each other. It catches conflicting versions on upload, checks every claim, and says "I don't know" when the evidence is not settled. On a synthetic 200-question benchmark, correct answers rose from **34% to 50%, with 0 wrong out of 80 given**.

[Code](https://github.com/Suryanshu24052006/vericonflict-rag) · [Demo with recorded answers](https://suryanshu24052006.github.io/vericonflict-rag/) · Python, FastAPI, SQLite, PyTorch, Hugging Face

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#vericonflict"><img src="docs/img/vericonflict.webp" alt="Animated 3D diagram of how VeriConflict-RAG works" width="100%"></a>

### ShieldGRPO

Security layer that limits what a tool-using agent can do after a prompt injection. In scripted worst-case tests, the 42 attacks its policy covers went from **100% to 0% success**; 6 more use tools it leaves open. Fine-tuning a 1.5B agent on a 6 GB laptop GPU raised task success from **7% to 82%** on unseen tasks of the same types.

[Code](https://github.com/Suryanshu24052006/shieldgrpo-agent) · Python, PyTorch, TRL, FastAPI, Pydantic

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#shieldgrpo"><img src="docs/img/shieldgrpo.webp" alt="Animated 3D diagram of how ShieldGRPO works" width="100%"></a>

### TickForge

Limit-order-book matching engine. **Median 71 ns per request, 2x faster than the `std::map` baseline**, with no heap allocation on the hot path. Checked against a reference book on 500,000 random orders.

[Code](https://github.com/Suryanshu24052006/tickforge) · C++20, lock-free queues, sanitizers, fuzzing

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#tickforge"><img src="docs/img/tickforge.webp" alt="Animated 3D diagram of how TickForge works" width="100%"></a>

### JobPulse

Tells you when a cron job or website quietly stops working. In the CI stress test, **four workers ran checks 3.9x as fast as one**, and 100 simultaneous failure reports opened exactly one incident.

[Code](https://github.com/Suryanshu24052006/jobpulse) · [Live demo](https://jobpulse-36r4.onrender.com) · FastAPI, React, PostgreSQL, Redis, Docker

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#jobpulse"><img src="docs/img/jobpulse.webp" alt="Animated 3D diagram of how JobPulse works" width="100%"></a>

### NEXUS

Real-time task board with zero dependencies. **About 1,500 requests/s at p95 65 ms**, and a change reaches 500 open tabs in about 30 ms.

[Code](https://github.com/Suryanshu24052006/nexus-mission-control) · [Live demo](https://nexus-mission-control-kr09.onrender.com) · Node.js, Server-Sent Events, SQLite, Canvas

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#nexus"><img src="docs/img/nexus.webp" alt="Animated 3D diagram of how NEXUS works" width="100%"></a>

### FraudWatch

Card fraud detection on 284,807 real transactions, split by time. Choosing the alert threshold by money lost instead of the default 0.5 **cut total cost by about 25%** on the test period.

[Code](https://github.com/Suryanshu24052006/fraudwatch) · [Live demo](https://fraudwatch-18ue.onrender.com) · LightGBM, SHAP, scikit-learn, FastAPI

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#fraudwatch"><img src="docs/img/fraudwatch.webp" alt="Animated 3D diagram of how FraudWatch works" width="100%"></a>

### OptiVision

Chest X-ray pneumonia classifier that runs entirely in the browser: a **4.5 MB model, test Macro-F1 0.900, about 75 ms per image**. A research project, not a medical device.

[Code](https://github.com/Suryanshu24052006/OptiVision-DL) · [Live demo](https://suryanshu1000-optivision-dl.static.hf.space) · PyTorch, ONNX, quantization, WebAssembly

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#optivision"><img src="docs/img/optivision.webp" alt="Animated 3D diagram of how OptiVision works" width="100%"></a>

### TraceOps MCP

Lets AI agents query a database without letting them break it. All **45 attack variants were blocked in 8 runs out of 8**, and removing any one of its four guards makes the tests fail.

[Code](https://github.com/Suryanshu24052006/traceops-mcp) · [Trace viewer](https://traceops-ui.onrender.com) · MCP, FastAPI, SQLite, Next.js

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#traceops"><img src="docs/img/traceops.webp" alt="Animated 3D diagram of how TraceOps MCP works" width="100%"></a>

### DeepLOB Lab

Shows that a standard trading benchmark leaks its answers: its labels lag the price. With honest labels, **F1 falls from 82 to 44, yet the models trade more profitably** before costs.

[Code](https://github.com/Suryanshu24052006/deeplob-lab) · [Dashboard](https://suryanshu24052006.github.io/deeplob-lab/) · PyTorch, scikit-learn, backtesting

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#deeplob"><img src="docs/img/deeplob.webp" alt="Animated 3D diagram of how DeepLOB Lab works" width="100%"></a>

### Audio Notes

Upload a recording of any length and get a transcript and a summary. A background worker processes it in parts, and past recordings can be reopened.

[Code](https://github.com/Suryanshu24052006/audio-notes) · [Live demo](https://audio-notes-phi.vercel.app) · Next.js, FastAPI, PostgreSQL, Gemini, Docker

<a href="https://suryanshu24052006.github.io/Suryanshu24052006/#audionotes"><img src="docs/img/audionotes.webp" alt="Animated 3D diagram of how Audio Notes works" width="100%"></a>
