# Automating Python Projects with Pip, PyPi & Scripting

A small automation tool that writes timestamped log files and fetches data from a public API, using a pip-installed package (`requests`) and a `requirements.txt` for reproducible setups.

![Tests passing](screenshot.png)

## Features

- `generate_log(data)` writes a list of entries to `log_YYYYMMDD.txt`, one entry per line
  - Returns the filename and prints a confirmation message
  - Raises `ValueError` if the input is not a list
  - An empty list creates an empty log file
- `fetch_data()` fetches a sample post from the JSONPlaceholder API using `requests`
- Runnable from the command line

## Installation

```bash
git clone https://github.com/Evans324/course-7-module-6-pip-pypi-scripting-lab.git
cd course-7-module-6-pip-pypi-scripting-lab
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python -m lib.generate_log
```

This writes a log file such as `log_20261215.txt` and prints the title of a fetched post.

```python
from lib.generate_log import generate_log

generate_log(["User logged in", "Report exported"])
```

## Running the tests

```bash
pytest
```

## Author

Evans