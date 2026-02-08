import subprocess
import sys
import time
import os

# Set environment variable to prevent DeepEval fro opening browser for each test
os.environ["CONFIDENT_OPEN_BROWSER"] = "0"

# List of test files to run
test_files = [
    "test_answer_relevancy.py",
    "test_faithfulness.py",
    "test_contextual_relevancy.py",
    "test_contextual_precision.py",
    "test_contextual_recall.py",
    "test_bias.py",
    "test_completeness.py",
    "test_concision.py",
    "test_hallucination.py",
    "test_tool_argument_accuracy.py",
    "test_geval_custom.py"
]

def run_tests():
    print(f"🚀 Starting execution of {len(test_files)} test suites...\n")
    start_global = time.time()
    
    results = []

    import re
    import webbrowser
    
    # Store the first project URL found
    dashboard_url = None
    url_pattern = r"(https://app\.confident-ai\.com/project/[\w-]+/test-runs/[\w-]+/regression-testing)"

    for i, test_file in enumerate(test_files, 1):
        print(f"[{i}/{len(test_files)}] Running {test_file}...")
        start_time = time.time()
        
        try:
            # Run the script and capture output
            result = subprocess.run(
                [sys.executable, test_file],
                capture_output=True,
                text=True,
                check=False 
            )
            
            duration = time.time() - start_time
            
            # Print the output
            print(result.stdout)
            if result.stderr:
                print("⚠️  Errors/Warnings:\n", result.stderr)

            # Execution Status
            if result.returncode != 0:
                status = "❌ CRASHED"
                pass_count = 0
                fail_count = 0
            else:
                # Count Valid Passes and Fails in the output (DeepEval evaluate() format)
                pass_count = result.stdout.count("✅")
                fail_count = result.stdout.count("❌")
                status = f"Pass: {pass_count} | Fail: {fail_count}"
                
                # Try to capture the URL if we haven't already
                if not dashboard_url:
                    match = re.search(url_pattern, result.stdout)
                    if match:
                        dashboard_url = match.group(0)
                        # Remove the specific test run ID to get the project dashboard
                        # Original: .../project/<ID>/test-runs/<RUN_ID>/regression-testing
                        # Target: .../project/<ID>/test-runs
                        parts = dashboard_url.split('/test-runs/')
                        if len(parts) > 1:
                            dashboard_url = parts[0] + "/test-runs"
            
            results.append((test_file, status, duration))
            print(f"Finished {test_file} in {duration:.2f}s\n" + "-"*60 + "\n")

        except Exception as e:
            print(f"❌ Failed to run {test_file}: {e}")
            results.append((test_file, "❌ EXECUTION ERROR", 0))

    # Summary Report
    print("\n" + "="*80)
    print("📊 FINAL EXECUTION SUMMARY")
    print("="*80)
    print(f"{'Test File':<35} | {'Metric Results':<20} | {'Time (s)':<10}")
    print("-" * 80)
    for name, status, duration in results:
        print(f"{name:<35} | {status:<20} | {duration:<10.2f}")
    print("="*80)
    print(f"Total Time: {time.time() - start_global:.2f}s")
    
    if dashboard_url:
        print("\n🌐 Confident AI Dashboard Report:")
        print(f"🔗 {dashboard_url}")
        webbrowser.open(dashboard_url)

if __name__ == "__main__":
    run_tests()
