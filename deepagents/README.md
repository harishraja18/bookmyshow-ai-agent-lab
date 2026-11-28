# DeepAgents Practice Lab: Multi-Agent Architectures

Welcome to your DeepAgents / Multi-Agent practice workspace!

---

## 🎯 Architecture: Supervisor & Specialist Team

Rather than asking a single LLM to handle everything, a **DeepAgent** architecture divides responsibilities across specialized agent personas:

```
                      ┌──────────────────────┐
                      │   Supervisor Agent   │
                      │  (Planner & Router)  │
                      └──────────┬───────────┘
                                 │
                 ┌───────────────┴───────────────┐
                 ▼                               ▼
       ┌────────────────────┐          ┌────────────────────┐
       │ Movie Scout Agent  │          │   Booking Agent    │
       │  (Discovery, Taste │          │ (Showtimes, Seats, │
       │  & Recommendations)│          │  Payment & Tickets)│
       └────────────────────┘          └────────────────────┘
```

1. **Supervisor Agent**: Inspects user input and decides which specialist to delegate to (or orchestrates a multi-step pipeline).
2. **Movie Scout Agent**: Expert in movie catalog, genres, director bios, and tailored recommendations.
3. **Booking Officer Agent**: Expert in theaters, IMAX/4DX screen formats, seat layouts, real-time booking and cancellations.

---

## 📁 Files in This Directory
- **`deepagent_starter.py`**: **Your main practice file!** Contains guided sections with `TODO`s to create your specialist agents and supervisor router.
- **`test_deepagent.py`**: CLI tester to chat with your multi-agent system.
- **`example_solution.py`**: Reference multi-agent implementation.

---

## 🚀 How to Run
```bash
python deepagents/test_deepagent.py
```
Or open the **AI Copilot** in the BookMyShow web UI and switch to the **DeepAgent** tab!
