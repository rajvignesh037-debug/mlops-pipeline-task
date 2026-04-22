# Use rolling mean to smooth price fluctuations before generating signal
import argparse
import yaml
import pandas as pd
import numpy as np
import json
import logging
import time
import os

parser = argparse.ArgumentParser()
parser.add_argument("--input")
parser.add_argument("--config")
parser.add_argument("--output")
parser.add_argument("--log-file")

args = parser.parse_args()

logging.basicConfig(
    filename=args.log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Job started")

start_time = time.time()

try:

    # Load config
    with open(args.config) as f:
        config = yaml.safe_load(f)

    # Validate config
    if "seed" not in config:
        raise Exception("Missing seed in config")

    if "window" not in config:
        raise Exception("Missing window in config")

    if "version" not in config:
        raise Exception("Missing version in config")

    seed = config["seed"]
    window = config["window"]
    version = config["version"]

    np.random.seed(seed)

    logging.info(f"Config loaded: seed={seed}, window={window}, version={version}")

    # Load dataset
    if not os.path.exists(args.input):
        raise Exception("Input file not found")

    df = pd.read_csv(args.input)

    if len(df.columns) == 1:
       df = df[df.columns[0]].str.split(",", expand=True)
       df.columns = ["timestamp","open","high","low","close","volume_btc","volume_usd"]

    df.columns = df.columns.str.strip().str.lower()

    # convert numeric columns
    numeric_cols = ["open", "high", "low", "close", "volume_btc", "volume_usd"]
    df[numeric_cols] = df[numeric_cols].astype(float)
    if df.empty:
        raise Exception("Empty dataset")

    if "close" not in df.columns:
        raise Exception("Missing close column")

    logging.info(f"Rows loaded: {len(df)}")

    # Rolling mean
    df["rolling_mean"] = df["close"].rolling(window).mean()

    logging.info("Rolling mean computed")

    df = df.dropna()

    # Signal
    df["signal"] = (df["close"] > df["rolling_mean"]).astype(int)

    logging.info("Signal generated")

    # Metrics
    rows_processed = len(df)
    signal_rate = df["signal"].mean()

    latency_ms = int((time.time() - start_time) * 1000)

    metrics = {
        "version": version,
        "rows_processed": rows_processed,
        "metric": "signal_rate",
        "value": float(signal_rate),
        "latency_ms": latency_ms,
        "seed": seed,
        "status": "success"
    }

    # Write metrics
    with open(args.output, "w") as f:
        json.dump(metrics, f, indent=2)

    logging.info("Metrics written")
    logging.info("Job completed successfully")

except Exception as e:

    logging.error(str(e))

    error_metrics = {
        "version": "v1",
        "status": "error",
        "error_message": str(e)
    }

    with open(args.output, "w") as f:
        json.dump(error_metrics, f, indent=2)