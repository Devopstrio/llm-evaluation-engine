from pipelines.evaluation_pipeline import LLMEvaluationPipeline

def test_full_evaluation_pipeline():
    pipeline = LLMEvaluationPipeline()
    res = pipeline.run_full_evaluation(
        prompt="Explain cloud compliance",
        generated_text="Cloud compliance ensures data protection and security controls.",
        reference_text="Security controls and compliance ensure enterprise data protection."
    )
    assert res["status"] == "EVALUATION_COMPLETE"
    assert res["overall_evaluation_passed"] is True
