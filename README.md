# Linux Log File Analysis, Automation & SIEM Visualization

## Overview
A hands-on cybersecurity project demonstrating manual log analysis,
Python automation, and SIEM-based threat detection using real Linux
authentication logs.

## Tools & Technologies
- Python 3 (log parsing, CSV export)
- Splunk Enterprise (log ingestion, SPL queries, visualization)
- Linux auth logs (Linux_2k.log from LogHub)
- Google Sheets (structured findings review)
- VS Code

## Project Objectives

### Objective 1 — Manual Log Analysis
Manually reviewed Linux authentication logs to identify suspicious
patterns including failed logins, unknown users, and authentication
failures.

### Objective 2 — Python Automation
Built a Python script to automate detection of suspicious log entries:
- Parsed lines 200–500 of a real Linux auth log
- Detected keywords: Failed password, authentication failure,
invalid user, user unknown
- Exported findings to a structured CSV report

### Objective 3 — Splunk SIEM Analysis
Ingested Linux_2k.log into Splunk Enterprise and ran SPL queries to:
- Filter 608 suspicious events from 2,000 total log entries
- Rank attacking IPs by event count
- Visualize brute force attack patterns over time

## Key Findings
- **150.183.249.110** generated the highest volume of attacks
- **207.243.167.114** made 80 repeated authentication failures
targeting root — consistent with automated brute force
- Attack bursts were time-based, indicating scripted or botnet activity
- Primary target was the root account across all source IPs

## Skills Demonstrated
- Python scripting for cybersecurity automation
- SIEM log ingestion and SPL query writing
- Threat pattern identification and escalation reasoning
- Security reporting and data export workflows
