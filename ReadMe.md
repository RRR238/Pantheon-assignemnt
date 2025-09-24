📦 Setup

Navigate to the project directory:

cd path/to/project


Install dependencies:

pip install -r requirements.txt

▶️ Running the Program

Concatenate input files into one validated output file:

python3 ugen.py -o [output file] [input file]...


Input files can be provided as relative paths (if in the same directory) or absolute paths.

Example:

python3 ugen.py -o output.txt input1.txt input2.txt


Display help:

python3 ugen.py -h

🧪 Unit Tests

Run unit tests with coverage:

coverage run -m pytest test_unit.py


Generate an HTML coverage report:

coverage html


Open the report in your browser from:

htmlcov/index.html

📂 Module Tests

Run module tests against predefined cases:

python test.py ugen.py test_data


test_data is a .txt file located in the same directory as ugen.py.

Output is written to:

test_report.txt


in the same directory.