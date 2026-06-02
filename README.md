# Simple Port Scanner

This is a minimal TCP port scanner written in Python.

Usage:

```bash
python port_scanner.py <target> [-p 1-1024] [-t 100] [--timeout 0.5]
```

Examples:

```bash
# scan common ports 1-1024 on 192.168.1.10
python port_scanner.py 192.168.1.10 -p 1-1024

# scan specific ports
python port_scanner.py example.com -p 22,80,443

# use fewer/more threads and a longer timeout
python port_scanner.py 10.0.0.5 -p 1-500 -t 200 --timeout 1.0
```

Notes:

- The script performs TCP connect scans only.
- Use responsibly and only scan systems you own or have permission to test.

Web frontend
-----------

You can run a simple web UI backed by Flask:

Install dependencies in the workspace venv or system Python:

```powershell
python -m pip install -r requirements.txt
```

Start the webapp:

```powershell
python webapp.py
```

Open http://localhost:5000 in your browser, fill in the form and click "Start Scan".

UI improvements
---------------

- The web UI now uses Bootstrap for a cleaner layout.
- You can download scan results as CSV from the UI.
- The UI disables controls while scanning and shows a spinner and elapsed time.


