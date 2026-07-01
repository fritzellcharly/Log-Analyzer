# Industrial Log Analyzer

## Description

This project is a log analyzer developed in Python.
It processes a log file and generates a structured report containing statistics about the different types of events occurring in the system.

The goal is to make it easier to read and analyze large volumes of industrial logs.



## Project Structure
 
```
Analyzer
├── LICENSE
├── log_Analyzer.py     # Main script
├── log_Report.txt      # Generated report
├── logs
│       ├── logs1.txt
│       ├── logs2.txt
│       ├── logs3.txt       # Large log file (1300+ lines, progressive severity)
│       └── logs.txt        # Sample ICS log file
└── README.md
```


## How it works

The program reads a log file and extracts several types of information:

- Log levels (INFO, WARNING, ERROR, CRITICAL)
- Related assets (PLC, HMI, ENG, etc.)
- Events (BOOT, LOGIN, COMM_LOSS, POWER_FAILURE, etc.)
- Associated messages
- Technical tags

For each category, it computes:
- Total number of occurrences
- The most frequent item (Top Occurrence)



## Log Format
 
```
2026-06-24 08:04:21 WARNING PLC01 TAG=TEMP_REACTOR_01 VALUE=91.5 LIMIT=90.0 MSG="High temperature alarm"
2026-06-24 08:05:22 ERROR PLC02 EVENT=COMM_LOSS DEVICE=RIO02 MSG="Remote I/O communication lost"
```



## Example output

The program generates a report including:

- Distribution of logs by category
- Analysis of the most active assets
- Frequency of system events
- Most common messages
- Most used tags

It also includes a final correlation section between log types and assets.



## Overall result

```
           Log Analysis Report

Kinds : Number of alerts
INFO.................................... : 17
WARNING................................. : 12
ERROR................................... : 7
CRITICAL................................ : 3

Top Occurrence in Kinds
INFO : 17

Assets : Number of alerts
PLC01................................... : 7
PLC02................................... : 11
PLC03................................... : 8
PLC04................................... : 8
HMI01................................... : 3
ENG01................................... : 2

Top Occurrence in Assets
PLC02 : 11

Events : Number of alerts
BOOT.................................... : 4
LOGIN................................... : 1
COMM_LOSS............................... : 3
COMM_RESTORE............................ : 3
REMOTE_SESSION.......................... : 1
NETWORK_LATENCY......................... : 3
POWER_FAILURE........................... : 3
UPS_FAILURE............................. : 2
POWER_RESTORE........................... : 2
ACKNOWLEDGE............................. : 1
CONFIG_CHANGE........................... : 1
LOGOUT.................................. : 1

Top Occurrence in Events
BOOT : 4

Messages : Number of alerts
Controller startup complete............. : 4
Operator login successful............... : 1
High temperature alarm.................. : 5
Remote I/O communication lost........... : 3
Communication restored.................. : 3
High vibration detected................. : 4
Sensor malfunction...................... : 2
Primary power failure detected.......... : 2
Backup power unavailable................ : 2
Load shedding initiated................. : 1
Backup generator online................. : 2
Operator logout......................... : 1

Top Occurrence in Messages
High temperature alarm : 5

Tags : Number of alerts
TEMP_REACTOR_01......................... : 6
WATER_PRESSURE.......................... : 1
MOTOR_SPEED............................. : 1
VIBRATION_MOTOR_01...................... : 4
VIBRATION_SENSOR........................ : 2

Top Occurrence in Tags
TEMP_REACTOR_01 : 6

More Detail

INFO : Number of assets
PLC01................................... : 2
PLC02................................... : 5
PLC03................................... : 2
PLC04................................... : 3
HMI01................................... : 3
ENG01................................... : 2

Top Occurrence in INFO
PLC02 : 5

WARNING : Number of assets
PLC01................................... : 5
PLC03................................... : 4
PLC02................................... : 3

Top Occurrence in WARNING
PLC01 : 5

ERROR : Number of assets
PLC02................................... : 3
PLC03................................... : 2
PLC04................................... : 2

Top Occurrence in ERROR
PLC02 : 3

CRITICAL : Number of assets
PLC04................................... : 3

Top Occurrence in CRITICAL
PLC04 : 3

Total number of log : 39
```


## Usage

```bash
python3 log_Analyzer.py logs/logs.txt
```
