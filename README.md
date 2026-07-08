# Log Analyzer

A simple command-line application written in Python that analyzes log files and generates a summary report.

## Features

- Count ERROR, WARNING, and INFO log entries
- Detect the most active IP address
- Generate a report.txt file
- Accept log files from the command line
- Handle missing file errors gracefully

## Technologies

- Python 3
- Regular Expressions (Regex)
- File Handling
- Dictionaries
- Exception Handling

## Project Structure

```
log-analyzer/
│
├── log_analyzer.py
├── sample.log
├── report.txt
├── README.md
└── .gitignore
```

## Usage

Run the application:

```bash
python3 log_analyzer.py sample.log
```

Example output:

```text
=== Log Analyzer ===

Summary
-------
ERROR   : 3
WARNING : 2
INFO    : 3

Most Active IP
--------------
192.168.1.20 -> 3 log entries
```

## Author

Furkan Bayir