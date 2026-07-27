from benchmarks.eval_runner import BenchmarkRunner

def test_benchmark_runner():
    runner = BenchmarkRunner()
    dataset = [
        {
            "id": "tc-1",
            "prompt": "What is S3?",
            "generated_text": "S3 is scalable cloud object storage.",
            "reference_text": "S3 is object storage in cloud."
        }
    ]
    res = runner.run_benchmark_dataset(dataset)
    assert res["total_benchmark_tests"] == 1
    assert res["passed_tests_count"] == 1
