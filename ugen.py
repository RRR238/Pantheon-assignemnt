"""
ugen.py
--------
A utility script for concatenating multiple validated input text files into
a single output file.

Features:
- Skips blank lines.
- Ensures each line has exactly 5 fields delimited by ":".
- Requires fields 0, 1, 3, and 4 to be non-empty.
- Warns and skips invalid lines or missing input files.
- Only processes `.txt` files.
"""

import argparse
from typing import TextIO


def line_validation(line: str,
                    line_num: int,
                    file_name: str) -> bool:
    """
        Validate a single line from an input file.

        A valid line must:
        - Contain exactly 5 fields separated by ":".
        - Have non-empty values for fields at positions 0, 1, 3, and 4.

        Args:
            line (str): The raw line from the input file.
            line_num (int): The line number in the file (for reporting).
            file_name (str): The name of the input file being processed.

        Returns:
            bool: True if the line is valid, False otherwise.
        """

    line = line.strip()
    if not line:
        return False

    fields = line.split(":")
    if len(fields) != 5:
        print(f"Warning: invalid format in {file_name} line {line_num}: {line}")
        return False

    if not all(fields[i].strip() for i in [0, 1, 3, 4]):
        print(f"Warning: missing required fields in {file_name} line {line_num}: {line}")
        return False

    return True


def load_and_write(input_file: str,
                   output_file: TextIO) -> None:
    """
        Load lines from an input file, validate them, and write valid lines
        to the given output file.

        Only `.txt` files are processed. Invalid files are skipped, and missing
        files are reported with a warning.

        Args:
            input_file (str): Path to the input file to process.
            output_file (TextIO): An open writable file object for output.

        Returns:
            None
        """

    if input_file.lower().endswith(".txt"):
        try:
            with open(input_file, "r", encoding="utf-8") as infile:
                for line_num, line in enumerate(infile, 1):
                    if line_validation(line, line_num, input_file):
                        output_file.write(line.strip() + "\n")

        except FileNotFoundError:
            print(f"Warning: file not found: {input_file}")
    else:
        print(f"Warning: skipping non-text file: {input_file}")


def main() -> None:
    """
        Entry point of the script.

        Parses command-line arguments, validates them, and processes
        the given input files to produce a concatenated output file.

        Command-line arguments:
            -o / --output (str): The output file name (must end with `.txt`).
            inputs (List[str]): One or more input text files.

        Returns:
            None
        """

    parser = argparse.ArgumentParser(
        description="Concatenate input files into a single output file."
    )
    parser.add_argument(
        "-o", "--output", required=True, help="Output file name"
    )
    parser.add_argument(
        "inputs", nargs="+", help="One or more input text files"
    )

    args = parser.parse_args()

    if not args.output.lower().endswith(".txt"):
        print("Error: output file must be a .txt file")
        exit(1)

    # Open output file once
    with open(args.output, "w", encoding="utf-8") as outfile:
        for infile_name in args.inputs:
            load_and_write(infile_name, outfile)


if __name__ == "__main__":
    main()
