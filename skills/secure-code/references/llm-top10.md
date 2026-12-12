# OWASP Top 10 for LLM Applications 2026

Identifiers and names from OWASP; the checks are this plugin's summary.

| Risk | Check |
| --- | --- |
| LLM01:2026 Prompt Injection | Treat user, retrieved and tool content as untrusted; do not rely on the prompt to enforce rules. |
| LLM02:2026 Sensitive Information Disclosure | Redact outputs, tool arguments, logs and traces by data classification. |
| LLM03:2026 Excessive Agency | Give the model the fewest tools and permissions; require approval for damaging actions. |
| LLM04:2026 Supply Chain | Verify the origin and integrity of models, adapters, datasets and pipelines. |
| LLM05:2026 Data and Model Poisoning | Control and check data used for training, fine-tuning, embeddings and retrieval. |
| LLM06:2026 Unbounded Consumption | Limit requests, tokens, tool loops and spend per caller. |
| LLM07:2026 Misinformation | Verify model output before it drives decisions or actions. |
| LLM08:2026 Hidden Context Exposure | Keep secrets and access rules out of system prompts and tool schemas. |
| LLM09:2026 Vector and Embedding Weaknesses | Enforce access control on retrieval; isolate tenants in vector stores and caches. |
| LLM10:2026 Improper Output Handling | Validate and encode model output before passing it to another component. |

Source: <https://genai.owasp.org/top-10-for-llm-applications-2026/>, OWASP Foundation, CC BY-SA 4.0.
