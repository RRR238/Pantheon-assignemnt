import os
import tempfile
import pytest
from ugen import line_validation, load_and_write, main
import sys


@pytest.fixture
def temp_input_file():
    fd, path = tempfile.mkstemp(suffix=".txt")
    os.close(fd)
    try:
        yield path  # hand the path to the test
    finally:
        if os.path.exists(path):
            os.remove(path)


@pytest.fixture
def temp_output_file():
    fd, path = tempfile.mkstemp(suffix=".txt")
    os.close(fd)
    try:
        yield path
    finally:
        if os.path.exists(path):
            os.remove(path)


def test_line_validation_valid_line():
    line = "1234:Pavol:Orszagh:Hviezdoslav:Poetry"
    assert line_validation(line, 1, "test.txt") is True


def test_line_validation_missing_optional_field():
    line = "1234:Pavol::Hviezdoslav:Poetry"
    assert line_validation(line, 3, "test.txt") is True


def test_line_validation_blank_line():
    assert line_validation("   ", 1, "test.txt") is False


def test_line_validation_invalid_format():
    line = "1234:Pavol:Orszagh:Poetry"
    assert line_validation(line, 2, "test.txt") is False


def test_line_validation_missing_required_fields_0():
    line = ":Pavol:Orszagh:Hviezdoslav:Poetry"  # missing index 1
    assert line_validation(line, 3, "test.txt") is False


def test_line_validation_missing_required_fields_1():
    line = "1234::Orszagh:Hviezdoslav:Poetry"  # missing index 1
    assert line_validation(line, 3, "test.txt") is False


def test_line_validation_missing_required_fields_3():
    line = "1234:Pavol:Orszagh::Poetry"  # missing index 1
    assert line_validation(line, 3, "test.txt") is False


def test_line_validation_missing_required_fields_4():
    line = "1234:Pavol:Orszagh:Hviezdoslav:"  # missing index 1
    assert line_validation(line, 3, "test.txt") is False


def test_load_and_write_valid_input(temp_input_file, temp_output_file):
    with open(temp_input_file, "w", encoding="utf-8") as f:
        f.write("1234:Pavol:Orszagh:Hviezdoslav:Poetry\n")

    with open(temp_output_file, "w", encoding="utf-8") as out:
        load_and_write(temp_input_file, out)

    with open(temp_output_file, "r", encoding="utf-8") as out:
        contents = out.read().strip()
    assert "1234:Pavol:Orszagh:Hviezdoslav:Poetry" in contents


def test_load_and_write_skips_non_txt(temp_output_file, capsys):
    with open(temp_output_file, "w", encoding="utf-8") as out:
        load_and_write("fake.pdf", out)

    captured = capsys.readouterr()
    assert "skipping non-text file" in captured.out


def test_load_and_write_file_not_found(temp_output_file, capsys):
    with open(temp_output_file, "w", encoding="utf-8") as out:
        load_and_write("notexist.txt", out)

    captured = capsys.readouterr()
    assert "file not found" in captured.out


def test_main_valid(tmp_path, monkeypatch):
    # Create a temporary input file
    input_file = tmp_path / "input_unit_test.txt"
    input_file.write_text("1234:Pavol:Orszagh:Hviezdoslav:Poetry\n")

    # Define the output file
    output_file = tmp_path / "output_unit_test.txt"

    # Mock sys.argv
    monkeypatch.setattr(sys, "argv", ["ugen.py", "-o", str(output_file), str(input_file)])

    # Run main()
    main()

    # Check that output file exists and contains expected line
    content = output_file.read_text().strip()
    assert "1234:Pavol:Orszagh:Hviezdoslav:Poetry" in content


def test_main_output_not_txt(tmp_path, monkeypatch):
    # Create a dummy input file
    input_file = tmp_path / "input_unit_test.txt"
    input_file.write_text("1234:Pavol:Orszagh:Hviezdoslav:Poetry\n")

    # Output file with wrong extension
    bad_output = tmp_path / "output_unit_test.pdf"

    # Mock sys.argv to simulate command-line arguments
    monkeypatch.setattr(sys, "argv", ["ugen.py", "-o", str(bad_output), str(input_file)])

    # Expect SystemExit because main() calls exit(1)
    with pytest.raises(SystemExit) as excinfo:
        main()

    # Optional: check the exit code
    assert excinfo.value.code == 1
