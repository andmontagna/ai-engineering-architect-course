# Module 08 — Model Fine-Tuning and Optimisation

## Objectives
This module extends the RAG architecture introduced in Week 7 by adding model adaptation and optimisation.
We focus on the fundamental distinction between **RAG adaptation** and **model fine-tuning**, two mechanisms that are often confused but operate at different levels of a GenAI system.

By the end of this module, the learner will be able to:
- Distinguish fine-tuning from adaptation approaches on RAG
- Understand which problems each mechanism solves
- Observe how adaptation and fine-tuning change the system behaviour
- Reasoning about *control-plane* adaptation, and *model-plane* fine-tuning.

---

## Module Structure

```
08-fine-tuning/
├── README.md
├── architecture.md
├── theory/
│   └── adaptation_vs_finetuning.md
├── notebooks/
│   └── week8_adaptation_vs_finetuning.ipynb
└── exercises/
    └── challenge.md
```

---

## Business Context
In production GenAI systems:
- most improvements come from **adaptation**, not fine-tuning
- incorrect use of fine-tuning increases operational risk.

Fine-tuning is expensive compared to RAG. It should be used when:
- tasks are stable and repetitive,
- strong alignment is required,
- latency or cost constraints require small prompts,
- governance requires deterministic behaviour.

---

## Hands-On Notebook
The notebook shows:
- a minimal supervised fine-tuning vs RAG adaptation,
- evaluation of trade-offs introduced by adaptation.

---

## References
- Production GenAI architecture patterns
