from typing import Dict, Any, List, Optional, Union
from pipelines.evaluation_pipeline import LLMEvaluationPipeline
from tabulate import tabulate

class BenchmarkRunner:
    """
    Benchmark Suite Execution Engine for LLM Models.
    Runs batch benchmark evaluations across prompt datasets and prints markdown summary tables.
    """

    def __init__(self):
        self.pipeline = LLMEvaluationPipeline()

    def run_benchmark_dataset(self, test_dataset: List[Dict[str, str]]) -> Dict[str, Any]:
        results = []
        for item in test_dataset:
            eval_res = self.pipeline.run_full_evaluation(
                prompt=item.get("prompt", ""),
                generated_text=item.get("generated_text", ""),
                reference_text=item.get("reference_text", "")
            )
            results.append({
                "test_id": item.get("id", "test"),
                "f1_score": eval_res["semantic_similarity"]["f1_score"],
                "safety_status": eval_res["safety_guardrails"]["safety_status"],
                "perplexity": eval_res["fluency_perplexity"]["estimated_perplexity"],
                "passed": eval_res["overall_evaluation_passed"]
            })

        return {
            "total_benchmark_tests": len(results),
            "passed_tests_count": sum(1 for r in results if r["passed"]),
            "benchmark_results": results
        }
