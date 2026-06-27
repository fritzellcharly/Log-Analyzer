# Industrial Log Analyzer

## Description

This project is a log analyzer developed in Python.
It processes a log file and generates a structured report containing statistics about the different types of events occurring in the system.

The goal is to make it easier to read and analyze large volumes of industrial logs.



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



## Example output

The program generates a report including:

- Distribution of logs by category
- Analysis of the most active assets
- Frequency of system events
- Most common messages
- Most used tags

It also includes a final correlation section between log types and assets.



## Overall result

The script produces a complete report containing:

- Category statistics
- Detailed breakdowns
- Top occurrences per section
- Total number of processed logs



## Usage

```bash
python log_Analyzer.py
