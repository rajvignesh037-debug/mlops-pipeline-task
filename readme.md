# ML Engineering Internship — Task 0

## Overview

This project implements a simple **MLOps-style data pipeline** that:

* Reads input data
* Loads configuration
* Computes rolling mean
* Generates trading signals
* Produces metrics
* Logs execution details

The pipeline is designed to be **reproducible, configurable, and production-ready**.

---

## Features

* Command Line Interface (CLI)
* YAML configuration support
* Logging
* Error handling
* Reproducibility (seed)
* Metrics generation
* Docker support

---

## Project Structure

```
MLops/
│
├── run.py
├── config.yaml
├── data.csv
├── requirements.txt
├── Dockerfile
├── metrics.json
├── run.log
```

---

## Installation

Install dependencies:

```
pip install -r requirements.txt
```

---

## Running Locally

Run the pipeline using:

```
python run.py \
  --input data.csv \
  --config config.yaml \
  --output metrics.json \
  --log-file run.log
```

---

## Output

The script generates:

### metrics.json

Example:

```
{
  "version": "v1",
  "rows_processed": 9996,
  "metric": "signal_rate",
  "value": 0.49,
  "latency_ms": 68,
  "seed": 42,
  "status": "success"
}
```

### run.log

Logs execution details:

```
Job started
```

---

## Docker

### Build Image

```
docker build -t mlops-task .
```

### Run Container

```
docker run mlops-task
```

---

## Configuration

Example `config.yaml`:

```
seed: 42
window: 5
version: v1
```

---

## Metrics Generated

* rows_processed
* signal_rate
* latency_ms
* version
* seed
* status

---

## Author

ML Engineering Internship Task — Implementation by Candidate
