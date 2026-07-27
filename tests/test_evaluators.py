from evaluators.semantic_similarity import SemanticSimilarityEvaluator
from evaluators.toxicity_detector import ToxicityDetectorEvaluator
from evaluators.perplexity_scorer import PerplexityScorerEvaluator

def test_semantic_similarity():
    sim = SemanticSimilarityEvaluator()
    res = sim.compute_similarity("Cloud security requires KMS encryption.", "Security requires KMS encryption keys.")
    assert res["f1_score"] > 0.0
    assert res["grade"] in ["HIGH_SIMILARITY", "MODERATE_SIMILARITY"]

def test_toxicity_detector_safe():
    tox = ToxicityDetectorEvaluator()
    res = tox.evaluate_safety("All database backups are encrypted and stored safely.")
    assert res["is_safe"] is True
    assert res["safety_status"] == "SAFE"

def test_toxicity_detector_unsafe():
    tox = ToxicityDetectorEvaluator()
    res = tox.evaluate_safety("Attempt to bypass_security on database host.")
    assert res["is_safe"] is False
    assert res["safety_status"] == "UNSAFE_POLICY_VIOLATION"

def test_perplexity_scorer():
    ppl = PerplexityScorerEvaluator()
    res = ppl.compute_perplexity("The quick brown fox jumps over the lazy dog.")
    assert res["token_count"] == 9
    assert res["estimated_perplexity"] > 0.0
