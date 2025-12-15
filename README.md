# Custom CSV Reader and Writer in Python

## Overview
This project implements a custom CSV (Comma-Separated Values) reader and writer from scratch in Python,
without using the built-in csv module. 

The main objective is to understand low-level parsing mechanics, file I/O, state management, and
performance trade-offs involved in handling text-based data formats.

The implementation is designed to correctly handle real-world CSV edge cases
such as quoted fields, escaped quotes, and embedded newlines, while processing
files in a streaming, memory-efficient manner.

## Features

### Custom_CSVReader
- Iterator-based design (`__iter__`, `__next__`)
- Character-by-character parsing
- Finite State Machine approach for correctness
- Supports:
  - Quoted fields
  - Escaped quotes (`""`)
  - Embedded newlines
- Streams data row-by-row without loading entire file into memory

### Custom_CSVWriter
- Writes CSV files from lists of lists
- Automatically quotes fields when required
- Escapes internal quotes correctly
- Produces standards-compliant CSV output


## Installation & Setup

Download the latest version of the Python by using this link: https://www.python.org/downloads/

No external dependencies required.

## Run Locally
```bash

python benchmark.py

```
This will generate the test data which presents the Average time period of reading & writing of CSV files by using both methods of CSV module & custom.

## Docker Support

This project is fully dockerized for easy execution and install the docker desktop application and run the application.

Note: Check whether the docker file path is added or not in the environment variables before the execution.

Run the following commands in the root directory of the project folder by using command prompt.

### Build the Docker image
```bash

docker build -t custom-csv-parser

```

### Run the container
```bash

docker run --rm custo-csv-parser

```
