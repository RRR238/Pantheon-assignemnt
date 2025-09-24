import sys
import subprocess
from pathlib import Path
from typing import List, Dict


def get_test_cases(test_data_file_path: str):
    tests = []
    with open(test_data_file_path) as f:
        for line in f:
            line = line.strip()
            input_file, output_file, input_line, expected_out, expected_warn = line.split("|")
            tests.append({'input_file': input_file,
                          'output_file': output_file,
                          'input_line': input_line,
                          'expected_out': expected_out,
                          'expected_warn': expected_warn})

    return tests


def run_tests(test_cases: List[Dict],
              ugen_file: str):
    report = []
    i = 0
    for case in test_cases:
        i += 1
        input_path = Path(case['input_file'])
        input_path.write_text(case['input_line'] + "\n")
        output_path = Path(case['output_file'])

        # Run ugen.py
        result = subprocess.run([sys.executable, ugen_file, "-o", str(output_path), str(input_path)],
                                capture_output=True, text=True)

        # Read output
        if output_path.exists():
            actual_out = output_path.read_text().strip()
        else:
            actual_out = ""

        actual_warn = result.stdout.strip()

        # Compare
        passed = actual_out == case['expected_out'] and case['expected_warn'] in actual_warn
        report.append(f"Test {i}: {'PASS' if passed else 'FAIL'}")
        report.append(f"  input: {case['input_line']}")
        report.append(f"  expected output: {case['expected_out']}")
        report.append(f"  actual output:   {actual_out}")
        report.append(f"  expected warning: {case['expected_warn']}")
        report.append(f"  actual warning:   {actual_warn}")
        report.append("")

        try:
            if input_path.exists():
                input_path.unlink()
            if output_path.exists():
                output_path.unlink()
        except Exception as e:
            report.append(f"  Cleanup failed: {e}")

    return report


def main():
    if len(sys.argv) < 3:
        print("Usage: python test.py ugen.py test_data")
        sys.exit(1)
    ugen_file = sys.argv[1]
    test_data_file = sys.argv[2]
    test_cases = get_test_cases(test_data_file)
    report = run_tests(test_cases,
                       ugen_file)

    with open("test_report.txt", "w", encoding="utf-8") as f:
        f.write("\n\n".join(report))

    print("Test report written to test_report.txt")


if __name__ == "__main__":
    main()
