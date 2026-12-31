SOC Analyzer

A Python-based security log analyzer developed as part of the SOC-Toolkit project.

Features

- Reads authentication logs from an external file.
- Processes log entries one line at a time.
- Identifies failed login events.
- Ignores successful login events.
- Extracts IP addresses from log entries.
- Counts failed login attempts for each IP address.
- Identifies suspicious IP addresses using a configurable threshold.
- Identifies the IP address with the highest number of failed login attempts.

Technologies

- Python
- Linux / Termux
- Git
- GitHub

How to Run

From the "soc_analyzer" directory, run:

python analyzer.py

Project Purpose

This project is designed to develop practical programming, Linux, log analysis, and cybersecurity skills.

SOC-Toolkit is intended to be a free and open-source learning resource for aspiring cybersecurity professionals.
