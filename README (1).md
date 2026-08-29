# Distributed Taxi Trip Analytics using Apache Hadoop, HDFS and Python MapReduce

Individual practical case study for the Big Data Essentials course. This repository
contains all Python Mapper and Reducer programs, supporting scripts, and the exact
commands used to reproduce the full pipeline: HDFS ingestion, data cleaning, nine
required MapReduce analyses, a two-stage MapReduce job, and a Pandas vs. MapReduce
performance comparison.

The full written report (with results, charts, and screenshots) is submitted
separately as a PDF/Word document and is not duplicated here.

## Repository Structure

```
.
├── mappers/
│   ├── mapper_hourly.py
│   ├── mapper_daily.py
│   ├── mapper_location.py
│   ├── mapper_payment.py
│   ├── mapper_distance.py
│   ├── mapper_route.py
│   ├── mapper_duration.py
│   ├── mapper_anomaly.py
│   └── mapper_top_revenue.py          # Stage 2 of the multi-stage job (Top 10 revenue zones)
├── reducers/
│   ├── reducer_hourly.py
│   ├── reducer_daily.py
│   ├── reducer_location.py
│   ├── reducer_payment.py
│   ├── reducer_distance.py
│   ├── reducer_route.py
│   ├── reducer_duration.py
│   ├── reducer_anomaly.py
│   └── reducer_top_revenue.py
├── scripts/
│   ├── clean_taxi_data.py      # Data cleaning + quality report (Section 6 of report)
│   ├── make_sample.py          # Builds the 500k-record stratified sample
│   └── pandas_hourly_500k.py   # Pandas timing script for the performance comparison
├── commands.txt                # All HDFS and Hadoop Streaming commands used
└── README.md
```

> **Note:** rename/place your actual local files to match the structure above so the
> commands in `commands.txt` run without modification. If your filenames differ,
> either rename them or update the paths in `commands.txt` accordingly.

## Environment Assumptions

- **OS:** Windows 10/11
- **Hadoop:** 3.4.3, running as a single-node pseudo-cluster (HDFS + YARN)
- **Java:** JDK compatible with Hadoop 3.4.3 (JDK 8 or 11 recommended)
- **Python:** 3.11, invoked via the Windows `py -3.11` launcher (used as the
  Hadoop Streaming mapper/reducer interpreter)
- **Python packages required for the supporting scripts:** `pandas`, `psutil`
  ```
  py -3.11 -m pip install pandas psutil
  ```
- **Dataset:** NYC TLC Yellow Taxi Trip Records, January–March 2025, downloaded from
  https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page and converted from
  Parquet to CSV prior to cleaning.
- Hadoop daemons (NameNode, DataNode, ResourceManager, NodeManager) must be started
  before running any command below (`start-dfs.cmd` / `start-yarn.cmd`, or your
  environment's equivalent).

## How to Reproduce

### 1. Clean the raw data
```
py -3.11 scripts\clean_taxi_data.py
```
Reads each monthly raw CSV, reports data-quality issues (missing values, invalid
passenger counts, invalid distance/fare, invalid timestamps, duplicates, impossible
durations) with counts and percentages, and writes cleaned CSVs.

### 2. Build the 500k-record sample (used for all MapReduce jobs)
```
py -3.11 scripts\make_sample.py
```

### 3. Set up HDFS and upload data
See `commands.txt` for the exact `hdfs dfs -mkdir`, `-put`, `-ls`, `-du`, and
`hdfs fsck` commands used to create the directory structure and upload both the
raw and cleaned files.

### 4. Run each MapReduce analysis
Each analysis is a standard Hadoop Streaming job of the form:
```
hadoop jar share\hadoop\tools\lib\hadoop-streaming-3.4.3.jar ^
  -files "file:///C:/hadoop/mapper_X.py,file:///C:/hadoop/reducer_X.py" ^
  -input /taxi_project/input/sample ^
  -output /taxi_project/output/X ^
  -mapper "py -3.11 mapper_X.py" ^
  -reducer "py -3.11 reducer_X.py"
```
The exact command for every one of the nine analyses (`hourly`, `daily`,
`locations`, `payment`, `distance`, `routes`, `duration`, `anomalies`) is listed
verbatim in `commands.txt`.

View any job's result with:
```
hdfs dfs -cat /taxi_project/output/<name>/part-00000
```

### 5. Multi-stage MapReduce (Top 10 revenue zones)
Stage 1 (`locations`) must complete first. Stage 2 reads Stage 1's HDFS output
directly as its `-input`:
```
hadoop jar share\hadoop\tools\lib\hadoop-streaming-3.4.3.jar ^
  -files "file:///C:/hadoop/mapper_top_revenue.py,file:///C:/hadoop/reducer_top_revenue.py" ^
  -input /taxi_project/output/locations ^
  -output /taxi_project/output/top_revenue ^
  -mapper "py -3.11 mapper_top_revenue.py" ^
  -reducer "py -3.11 reducer_top_revenue.py"
```

### 6. Performance comparison (Pandas vs. Hadoop)
```
py -3.11 scripts\pandas_hourly_500k.py
```
Compare its printed execution time / memory / record count against the YARN
counters and elapsed time for the equivalent `hourly` MapReduce job (see the
report, Section 13, for the completed comparison table).

## Design Notes

- All mappers read raw CSV lines from `stdin`, parse fields by fixed column index
  (see the schema table in the report, Section 3.1), and emit tab-separated
  `key\tvalue` pairs.
- All reducers use the standard Hadoop Streaming "adjacent-key" aggregation
  pattern: since Hadoop guarantees keys arrive sorted and grouped, each reducer
  accumulates values while the key matches the previous line, and emits a result
  the moment the key changes.
- `mapper_anomaly.py` is the one exception to a single-key-per-record design: a
  single trip record can trigger more than one anomaly type, so it may emit
  several key/value lines per input record (plus one `TOTAL_RECORDS` line per
  record, used as the denominator for anomaly percentages).

## Known Limitations

- This is a single-node Hadoop pseudo-cluster; there is no real multi-node data
  locality or parallelism.
- Running the `hourly` job against the **full** ~8.53M-record cleaned dataset
  (rather than the 500k sample) failed with a shuffle-fetch error
  (`Exceeded MAX_FAILED_UNIQUE_FETCHES`), most likely due to single-NodeManager
  resource constraints under a larger shuffle volume. The 500k-record sample was
  used for all nine required analyses and the performance comparison as a result.
  See the report, Section 15 (Limitations), for details.

## Author

Individual submission — Big Data Essentials, Dr. Kundan Kumar.
