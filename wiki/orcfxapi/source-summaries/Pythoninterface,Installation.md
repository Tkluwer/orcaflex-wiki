---
title: "Python interface: Installation"
product: "OrcFxAPI"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/Pythoninterface,Installation.htm"
toc_path: "Python interface"
source_hash: "04d161e45650be0b4708a3904e18d8fb45c26ca4.html"
topics: ["python", "api", "installation", "embedded-python", "virtual-environments"]
entities_referenced: []
concepts_referenced: ["python-interface", "embedded-python", "virtual-environments", "dll-linking"]
related_pages: ["orcfxapi/source-summaries/Pythoninterface,Introduction.md", "orcfxapi/source-summaries/Python.md", "orcfxapi/source-summaries/C++.md"]
last_ingested: "2026-05-05"
---
# Python interface: Installation

## Summary
Comprehensive guide to installing and configuring Python for use with OrcFxAPI. Covers the three required components (Python, NumPy, OrcFxAPI module), the Orcina-supplied embedded Python distribution, standard python.org installation, alternative distributions, virtual environments, embedded vs non-embedded Python usage, and troubleshooting common issues.

## Key Content

### Requirements
To use the Python interface to OrcaFlex you need to install:
1. **Python** — version 3.9 to 3.14 inclusive. 64-bit strongly recommended (32-bit also supported).
2. **NumPy** — third-party module
3. **OrcFxAPI module** — supplied by Orcina

### Embedded vs Non-Embedded Python

**Embedded Python**: Python code called by OrcaFlex (or the OrcFxAPI DLL). Examples include Python external functions, post calculation actions, user defined results, curvilinear constraints, and Python variable data sources.

**Non-embedded Python**: The Python executable is the main process, and it uses the OrcFxAPI module to call OrcaFlex code in the OrcFxAPI DLL. Pre-processing and post-processing are primary examples.

### Process/DLL/Host Relationships
Three levels in the execution hierarchy:
- **Process**: The outermost level (e.g., a running instance of OrcaFlex)
- **DLL**: Loaded inside a process; the process is the "host process"
- **OrcFxAPI Python module**: The innermost level; its host module is either the OrcaFlex executable or the OrcFxAPI DLL

### Orcina Supplied Embedded Python
The OrcaFlex installer can install an embedded Python distribution based on the python.org embedded package. It includes: `pip`, `NumPy`, `SymPy`, `PyYAML`, and `OrcFxAPI`.

If installed, this becomes OrcaFlex's preferred embedded Python. Because `pip` is included, additional modules from PyPI can be installed via the start menu shortcut command prompt:
```
pip install pandas
```

The embedded Python is installed at: `%AllUsersProfile%\Orcina\OrcaFlex\<ver>\EmbeddedPython` (typically `C:\ProgramData\Orcina\OrcaFlex\11.3\EmbeddedPython`).

While it can be used for non-embedded usage by adding it to the Windows path, this is not the best option — third-party modules can be tricky to install, and a dedicated third-party installation is more practical for non-embedded use.

### Recommended Third-Party Installation (python.org)
Python can be downloaded from python.org and is simple to install.

**Warning**: There is a bug in Python, introduced in version 3.8.0 (32 bit only), which results in Python crashing when using `dynamicsProgressHandler` or `SolveEquation`. This bug was fixed in version 3.12.

For tutorials, see docs.python.org. The book "Learning Python" by Mark Lutz is recommended.

### Getting NumPy and Other Packages
NumPy is required to use the Python interface. SciPy provides useful scientific computing functions.

The recommended approach uses the standard python.org distribution (OrcaFlex's Python support is developed against this). Third-party modules can be installed via:
- **pip** (included in most Python releases): `pip install numpy`, `pip install yaml`
- **PyPI** repository
- **Christoph Gohlke's page** (for versions not on PyPI) — download `.whl` wheels and use `pip install`

If you have written your own module, you can add it to the Python library or include it in the same directory as your Python script. For embedded Python scripts, you must tell Python where to find the module.

### Installing the Python Interface to OrcaFlex
The Python interface is included on the OrcaFlex installation disk and is installed when you install OrcaFlex, but only if Python is already present.

To install manually (e.g., if Python was installed after OrcaFlex), run `InstallPythonInterface.bat` in the `OrcFxAPI\Python\` sub-directory of the OrcaFlex installation directory. **Run this via Windows command prompt** (not double-click) to see output messages.

For most reliable behaviour, your Python installation directory should be on your Windows path.

### Alternative Installation Options
Distributions like Anaconda, Enthought, Python-XY pre-package NumPy and SciPy. However, some install Python in ways OrcaFlex cannot locate the Python DLL, or modify the Python DLL such that calls from OrcaFlex fail. These problems manifest as errors when running embedded Python code, though calling the API from Python console may work.

### Using Non-Standard Python Distributions
OrcaFlex is developed and tested against the standard python.org distribution. Non-standard distributions may not set the same registry values, causing detection failures.

OrcaFlex has a **Python info** tool on the _About_ form (under _Help_ menu) that lists detected Python installations. If Python is already loaded in the OrcaFlex process, the loaded distribution is marked in bold.

If the OrcFxAPI module is not installed in the distribution OrcaFlex uses:
- Copy `OrcFxAPI.py` and `OrcFxAPIConfig.py` to `\Lib\site-packages\`
- Or use pip: `pip install OrcFxAPI`

### Issues Installing the Python Interface
The `ImportError: No module named OrcFxAPI` error occurs because the OrcFxAPI module is not in the Python library. Solutions:
- Run `InstallPythonInterface.bat` from `\OrcFxAPI\Python\` (requires Python on Windows path)
- If the same error persists, add Python to the Windows path by editing the `Path` environment variable (via Control Panel → System → Advanced system settings → Environment Variables). Add both the Python installation directory and the `\Scripts` subdirectory.

### Using the Interface
Include in your scripts:
```python
import OrcFxAPI
```

If just calling OrcaFlex from a Python script, you can use an earlier version of OrcaFlex with a later version of Python (e.g., OrcaFlex 10.0 with Python 3.9).

### Embedded Python Discovery
OrcaFlex searches for a Python distribution in this order:
1. Environment variable `OrcaFlexEmbeddedPythonRoot`
2. Registry key `HKCU\Software\Orcina\OrcaFlex\<ver>\EmbeddedPython` (value `Normal` for standard, `Demo` for demo)
3. Registry key `HKLM\Software\WOW6432Node\Orcina\OrcaFlex\<ver>\EmbeddedPython`
4. Search registry (`HKCU\SOFTWARE\Python` and `HKLM\SOFTWARE\Python`) for registered installations — latest supported one is used

For items 1-3, the value should be a directory containing a Python installation. Because settings are shared between 32 and 64 bit processes, the value may alternatively contain `Win32` and `Win64` sub-directories.

To force a specific Python version, use one of the environment or registry settings listed above.

### Importing OrcFxAPI for Embedded Python Code
When writing embedded Python scripts:
- You **do not need to** include `import OrcFxAPI` (OrcaFlex imports it for you)
- In some cases, you **must not** include `import OrcFxAPI`

The reason is that the `OrcFxAPI` Python module has module-level state tied to the host OrcaFlex module. In scenarios with multiple instances of the OrcFxAPI DLL (e.g., Distributed OrcaFlex client loading different OrcaFlex versions), a one-to-one relationship between host module and Python module is required.

**Starting with OrcaFlex 11.6**, embedded Python code can import `OrcFxAPI` explicitly in some scenarios:
1. If OrcaFlex is the host module → explicit import allowed
2. For a process loading a single OrcFxAPI DLL instance → explicit import allowed
3. For processes with multiple OrcFxAPI DLL instances → `EnableMultipleOrcFxAPIPythonModuleSupport` library policy must be set, and explicit import is NOT allowed

The DOF client sets `EnableMultipleOrcFxAPIPythonModuleSupport` by default. This can be suppressed via registry:
- Key: `HKLM\SOFTWARE\WOW6432Node\Orcina`
- Name: `DOFSuppressMultipleOrcFxAPIPythonModuleSupport`
- Type: `DWORD`, Value: `1`

### Importing My Modules for Embedded Python Code
For embedded Python scripts, Python does not automatically check the script's directory for modules. Add the location to the Python path at runtime before importing:
```python
import sys
sys.path.append("location of your script")
```

For external functions, OrcaFlex passes the model directory in `info.ModelDirectory`. For post calculation actions and user defined results, it's provided in `info.modelDirectory`.

### OrcaFlex Unable to Locate Python DLL
OrcaFlex discovers Python installations via the Windows registry (not the Windows path). Possible causes for "Python DLL not found" errors:
1. The Python version installed is not supported by OrcaFlex
2. **Bitness mismatch**: 64-bit OrcaFlex needs 64-bit Python; 32-bit OrcaFlex needs 32-bit Python

### Using a Specific Version of OrcaFlex
If multiple OrcaFlex versions are installed, specify which to use via `OrcFxAPIConfig`:
```python
import OrcFxAPIConfig
OrcFxAPIConfig.setLibPath(r"C:\Program Files (x86)\Orcina\OrcaFlex\11.3\OrcFxAPI\Win64\OrcFxAPI.dll")

import OrcFxAPI
model = OrcFxAPI.Model()
```
Note: `import OrcFxAPI` must come AFTER `OrcFxAPIConfig.setLibPath()`.

### Virtual Environments
OrcaFlex is aware of `virtualenv` and `venv`. When OrcaFlex loads the Python DLL, it first checks the `VIRTUAL_ENV` environment variable. Activating an environment in a command prompt and then starting OrcaFlex inherits the environment variables.

Because a virtual environment isolates both the executable and packages, it allows enforcing a specific Python version. This is useful for controlling which Python version OrcaFlex loads when working on projects using different versions.

### Anaconda Environments
OrcaFlex also checks the `CONDA_PYTHON_EXE` environment variable when loading the Python DLL. Starting OrcaFlex from an Anaconda console will use the active Anaconda environment.
