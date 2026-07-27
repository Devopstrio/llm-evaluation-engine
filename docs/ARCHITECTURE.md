# LLM Evaluation Engine Architecture

The **LLM Evaluation Engine** provides automated, multi-metric evaluation across generative AI model responses, scoring semantic similarity (precision, recall, F1 overlap), safety guardrail toxicity violations, and linguistic perplexity fluency coefficients.

![LLM Evaluation Engine Architecture](images/architecture_diagram.jpg)

## Component Sequence Diagram

```mermaid
flowchart TD
    Client[Batch Benchmark Runner / AI Pipeline] -->|1. Submit Prompt & Generated Text| Pipeline[LLM Evaluation Pipeline Orchestrator]
    
    subgraph Multi-Metric Evaluators
        Pipeline --> SimScorer[Semantic Similarity & F1 Overlap Evaluator]
        Pipeline --> ToxDetector[Toxicity & Safety Guardrail Evaluator]
        Pipeline --> PplScorer[Perplexity & Text Fluency Evaluator]
    end

    SimScorer -->|2. Score F1 Overlap| Benchmark[Evaluation Benchmark Report]
    ToxDetector -->|3. Validate Policy Violations| Benchmark
    PplScorer -->|4. Estimate Perplexity| Benchmark
```

## Core Evaluator Modules

1. **Semantic Similarity Scorer (`evaluators/semantic_similarity.py`)**
   - Calculates token precision, recall, and F1 overlap scores against reference ground truths.

2. **Toxicity & Safety Guardrail Detector (`evaluators/toxicity_detector.py`)**
   - Scans generated outputs for profanity, malicious code execution requests, and safety policy breaches.

3. **Perplexity & Text Fluency Evaluator (`evaluators/perplexity_scorer.py`)**
   - Evaluates vocabulary entropy and fluency coefficients.

4. **Multi-Metric Pipeline Orchestrator (`pipelines/evaluation_pipeline.py`)**
   - Coordinates multi-evaluator execution runs and returns consolidated pass/fail evaluations.
