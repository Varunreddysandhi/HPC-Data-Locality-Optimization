# CS 532 — HPC Data Locality Optimization

Open this folder in Visual Studio Code. Install Python 3 and the Microsoft Python extension if needed. Open Terminal > New Terminal.

Windows:
```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe hpc_optimization.py
```

macOS / Linux:
```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python hpc_optimization.py
```

Select the .venv interpreter in VS Code using Python: Select Interpreter.
The program validates both layouts, times seven trials per layout, and writes CSV and PNG results. Allocation and layout conversion are not timed. Results vary by machine. Capture screenshots of the editor and terminal after running locally. Do not claim the included example results were measured on your computer.
