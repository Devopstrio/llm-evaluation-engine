from typing import Dict, Any, List, Optional, Union

class SemanticSimilarityEvaluator:
    """
    Semantic Similarity & Overlap Scorer (ROUGE / BLEU Approximation Engine).
    Calculates precision, recall, and F1 overlap scores against reference target texts.
    """

    def compute_similarity(self, candidate_text: str, reference_text: str) -> Dict[str, Any]:
        cand_tokens = set(candidate_text.lower().split())
        ref_tokens = set(reference_text.lower().split())

        if not cand_tokens or not ref_tokens:
            return {"precision": 0.0, "recall": 0.0, "f1_score": 0.0, "grade": "FAIL"}

        overlap = cand_tokens.intersection(ref_tokens)
        precision = len(overlap) / len(cand_tokens)
        recall = len(overlap) / len(ref_tokens)

        f1 = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0

        return {
            "precision": round(precision, 3),
            "recall": round(recall, 3),
            "f1_score": round(f1, 3),
            "grade": "HIGH_SIMILARITY" if f1 >= 0.6 else "MODERATE_SIMILARITY" if f1 >= 0.3 else "LOW_SIMILARITY"
        }
