"""Retrieval-Augmented Generation helpers — the two functions you implement."""

from __future__ import annotations


def rank_topk(tfidf_rows: list[tuple[str, int, float]], k: int = 3) -> list[int]:
    """Rank documents for a query and return the top-k ``doc_id``s (best first)."""
    if k <= 0 or not tfidf_rows:
        return []

    scores: dict[int, float] = {}
    for _, doc_id, tfidf in tfidf_rows:
        doc_int = int(doc_id)
        scores[doc_int] = scores.get(doc_int, 0.0) + float(tfidf)

    ranked = sorted(scores.items(), key=lambda item: (-item[1], item[0]))
    return [doc_id for doc_id, _ in ranked[:k]]


def build_rag_prompt(query: str, context_texts: list[str]) -> str:
    """Build the model prompt: prepend the retrieved context, then the user's query."""
    lines = ["Context:"]
    if context_texts:
        lines.append("\n\n".join(context_texts))
    lines.append(f"User: {query}")
    lines.append("Assistant:")
    return "\n".join(lines)
