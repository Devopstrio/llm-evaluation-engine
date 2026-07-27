<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="90" alt="Devopstrio Logo" />

# llm-evaluation-engine

### Technical Whitepaper & Multi-Metric LLM Evaluation Framework

[![Build Status](https://img.shields.io/badge/Build-Passing-brightgreen?style=flat-square)](https://devopstrio.co.uk)
[![Python Version](https://img.shields.io/badge/Python-3.9%2B-blue.svg?style=flat-square)](https://python.org)
[![Metrics Engine](https://img.shields.io/badge/Metrics-ROUGE_Toxicity_Perplexity-7B42F6?style=flat-square)](https://devopstrio.co.uk)

</div>

---

## 🔬 Research Context & Technical Whitepaper

The **LLM Evaluation Engine** provides automated, multi-dimensional evaluation across Large Language Model (LLM) outputs. Modern LLM benchmarking requires going beyond token-matching metrics to evaluate **Semantic Overlap (F1 Precision/Recall)**, **Safety Guardrail Toxicity**, and **Linguistic Perplexity Fluency**.

This framework decouples individual metric evaluators from pipeline execution, allowing machine learning researchers and platform engineers to run scalable benchmark suites against custom ground-truth datasets.

![LLM Evaluation Engine Architecture](docs/images/architecture_diagram.jpg)

---

## 🔄 Sequence Flow & Pipeline Architecture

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

---

## ⚡ Multi-Metric Evaluation Capabilities

### 1. 🎯 Semantic Similarity Evaluator (`evaluators/semantic_similarity.py`)
Computes token precision, recall, and harmonic mean F1 scores against reference target texts to measure semantic alignment.

### 2. 🛡️ Toxicity & Safety Guardrail Detector (`evaluators/toxicity_detector.py`)
Scans model outputs against profanity registers, malicious code exploitation attempts, and safety policy breaches.

### 3. 📊 Perplexity & Fluency Evaluator (`evaluators/perplexity_scorer.py`)
Estimates token entropy and fluency coefficients to flag repetitive, incoherent, or garbled model responses.

---

## 📂 Repository Directory Layout

```
llm-evaluation-engine/
├── .github/
│   └── workflows/
│       └── eval-pipeline.yml    # CI pipeline workflow
├── docs/
│   ├── ARCHITECTURE.md          # Architectural whitepaper specification
│   ├── deployment-guide.md      # Integration & developer guide
│   └── images/
│       └── architecture_diagram.jpg # Sequence diagram visual
├── evaluators/
│   ├── __init__.py
│   ├── semantic_similarity.py   # ROUGE/BLEU F1 similarity scorer
│   ├── toxicity_detector.py     # Toxicity & safety guardrail evaluator
│   └── perplexity_scorer.py     # Perplexity & fluency evaluator
├── pipelines/
│   ├── __init__.py
│   └── evaluation_pipeline.py  # Multi-metric evaluation orchestrator
├── benchmarks/
│   ├── __init__.py
│   └── eval_runner.py           # Batch benchmark dataset runner
├── tests/
│   ├── __init__.py
│   ├── test_evaluators.py       # Evaluators unit test suite
│   ├── test_pipeline.py         # Pipeline integration tests
│   └── test_benchmarks.py       # Benchmark runner tests
├── setup.py                     # Setuptools setup() stub
├── pyproject.toml               # PEP 621 build configuration
├── requirements.txt             # Dependencies
├── pytest.ini                   # Pytest configuration
└── README.md                    # Technical whitepaper documentation
```

---

## 🚀 Quick Start & Integration Guide

### 1. Developer Setup

```bash
# Clone repository
git clone https://github.com/Devopstrio/llm-evaluation-engine.git
cd llm-evaluation-engine

# Install in editable mode
pip install -e .
```

### 2. Run Full Evaluation Pipeline

```python
from pipelines.evaluation_pipeline import LLMEvaluationPipeline

evaluator = LLMEvaluationPipeline()
result = evaluator.run_full_evaluation(
    prompt="Explain KMS encryption.",
    generated_text="KMS encryption provides customer managed keys for S3 buckets.",
    reference_text="KMS encryption uses customer managed keys for secure S3 storage."
)

print(result)
```

### 3. Running Automated Test Suite

```bash
python -m pytest -v tests/
```

<div align="center">

<sub>&copy; 2026 Devopstrio &mdash; Engineering Uninterrupted Global Workforce Productivity.</sub>

</div>
