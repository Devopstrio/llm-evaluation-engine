# Developer & Integration Guide: LLM Evaluation Engine

This guide covers local installation, Python evaluation pipeline usage, batch dataset benchmarking, and automated test execution.

## 1. Installation

```bash
# Clone repository
git clone https://github.com/Devopstrio/llm-evaluation-engine.git
cd llm-evaluation-engine

# Install package in developer mode
pip install -e .
```

## 2. Python Pipeline Usage Example

```python
from pipelines.evaluation_pipeline import LLMEvaluationPipeline

# Instantiate evaluation pipeline
pipeline = LLMEvaluationPipeline()

# Run full multi-metric evaluation
result = pipeline.run_full_evaluation(
    prompt="Explain cloud security standards.",
    generated_text="Cloud security requires KMS customer managed keys and zero-trust IAM.",
    reference_text="Security standards require KMS customer managed keys and zero-trust IAM policies."
)

print("Evaluation Summary:", result)
```

## 3. Batch Benchmark Execution

```python
from benchmarks.eval_runner import BenchmarkRunner

runner = BenchmarkRunner()
dataset = [
    {
        "id": "tc-001",
        "prompt": "What is AWS S3?",
        "generated_text": "AWS S3 is scalable object storage in the cloud.",
        "reference_text": "Amazon Simple Storage Service is object storage."
    }
]

benchmark_report = runner.run_benchmark_dataset(dataset)
print("Benchmark Report:", benchmark_report)
```

## 4. Running Pytest Test Suite

```bash
python -m pytest -v tests/
```
