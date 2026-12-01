# Linux-Server-Health-Monitor
A Python-based Linux Server Health Monitoring and Automation Tool for monitoring CPU, memory, disk usage, network statistics and system information, and generating automated health reports.

## Features
- CPU usage monitoring
- Memory usage monitoring
- Disk usage monitoring
- Network statistics
- System information
- Automated health alerts
- JSON health report generation

## Technologies
- Python
- psutil
- pytest
- Linux

## Installation
python -m pip install -r requirements.txt

## Generate Health Report
python -c "from src.linux_monitor.reporter import generate_report; print(generate_report())"

## Run Tests
python -m pytest -v

## Alert Thresholds
- CPU: 80%
- Memory: 80%
- Disk: 80%

## Author
M.J. Praveen Kumar

GitHub: https://github.com/mjpraveenkumar2967
