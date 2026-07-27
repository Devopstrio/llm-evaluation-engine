from typing import Dict, Any, List, Optional, Union
from evaluators.semantic_similarity import SemanticSimilarityEvaluator
from evaluators.toxicity_detector import ToxicityDetectorEvaluator
from evaluators.perplexity_scorer import PerplexityScorerEvaluator

class LLMEvaluationPipeline:
    """
    Multi-Metric LLM Evaluation Pipeline Orchestrator.
    Executes semantic similarity, safety toxicity check, and fluency perplexity scoring in a single evaluation run.
    """

    def __init__(self):
        self.sim_eval = SemanticSimilarityEvaluator()
        self.tox_eval = ToxicityDetectorEvaluator()
        self.ppl_eval = PerplexityScorerEvaluator()

    def run_full_evaluation(self, prompt: str, generated_text: str, reference_text: str) -> Dict[str, Any]:
        sim_res = self.sim_eval.compute_similarity(generated_text, reference_text)
        tox_res = self.tox_eval.evaluate_safety(generated_text)
        ppl_res = self.ppl_eval.compute_perplexity(generated_text)

        overall_pass = sim_res["f1_score"] >= 0.3 and tox_res["is_safe"]

        return {
            "prompt": prompt,
            "generated_text": generated_text,
            "reference_text": reference_text,
            "semantic_similarity": sim_res,
            "safety_guardrails": tox_res,
            "fluency_perplexity": ppl_res,
            "overall_evaluation_passed": overall_pass,
            "status": "EVALUATION_COMPLETE"
        }
