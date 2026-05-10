---
name: simulation-naming
description: Parse and understand simulation file naming conventions with flexible parameter extraction and validation
triggers:
  - simulation filename
  - parse filename
  - case naming
  - Hs
  - Tp
  - Wdir
  - WD
  - case number
  - file naming convention
---

# Simulation File Naming Convention Parser

This skill helps understand and parse simulation file naming conventions used in marine/offshore engineering simulations. It can extract parameters like case numbers, water depth, wave conditions, and current conditions from filenames regardless of parameter order.

## Supported Parameters

- **Case**: Case number (Case### or case##)
- **WD**: Water depth in meters
- **Hs**: Significant wave height in meters  
- **Tp**: Peak wave period in seconds
- **Wdir**: Wave direction in degrees
- **Cdir**: Current direction in degrees
- **Cspeed**: Current speed in m/s
- **Wn**: Number of waves in directional spreading
- **Wspr/Wspread**: Wave spreading exponent/parameter
- **Analysis Types**: sbd (single body diffraction), mbd (multibody diffraction)

## Key Features

- **Flexible ordering**: Parameters can appear in any order in the filename
- **Variable digits**: Supports 1-3 digits for numbers, flexible decimal places
- **Decimal formats**: Handles both comma (7,3) and period (7.3) separators
- **Robust parsing**: Skips unknown text between parameters
- **Multiple extensions**: Works with .sim, .csv, .png, and other file types
- **Validation**: Provides warnings for unusual parameter values

## Usage

When working with simulation files, I will automatically:

1. **Parse filenames** to extract simulation parameters
2. **Validate parameters** and warn about unusual values  
3. **Format parameters** consistently for analysis
4. **Handle variations** in naming conventions gracefully

## Example Filenames

```
Case107_WD23.8_Hs3.14_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex.sim
Case207_WD23.8_Hs3.14_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex_Wn15_Wspread10.sim
Case003_sbd_WD23.8_Hs4.0_Tp6.25_Wdir000_Cdir000_Cspeed000_constraint_floaterflex.dat
Case013_WD23.8_Hs4.0_Tp6.25_Wdir015_Cdir000_Cspeed000_mbd.dat
125x125 case01_WD26_Hs7,3_Tp11,5_Wdir22.5_Cdir0_Cspeed1.7_NoQTF_results.csv
Case101_constraint_WD23.8_floaterflex_Hs0.8_Tp3.00_Wdir000_Cdir000_Cspeed000.png
```

## Canonical Filename Pattern

Production batch files use this format (from `ooe.config.case_naming`):

```
{CASE_ID}_WD{wd}_Hs{hs}_Tp{tp}_Wdir{wdir}_Cd000_Cs000_const_floflex_m9.dat
```

Example: `DUA001_WD23.8_Hs1.67_Tp4.25_Wdir000_Cd000_Cs000_const_floflex_m9.dat`

Components:
| Segment | Description | Source |
|---------|-------------|--------|
| `CASE_ID` | `{PROJECT}{###}` e.g. DUA001 | `generate_custom_case_number()` |
| `WD{wd}` | Water depth (m) | `ooe.config.farm_config` |
| `Hs{hs}` | Significant wave height (m) | seastate data |
| `Tp{tp}` | Peak wave period (s) | seastate data |
| `Wdir{wdir}` | Wave direction (°, 3-digit zero-padded) | wave directions list |
| `Cd000_Cs000` | Current direction/speed placeholders | always zero for wave-only runs |
| `const_floflex_m9` | Constraint type + model suffix | extension parameter |

### Python Parsing

```python
import re

def parse_simulation_filename(filename):
    """Extract wave parameters from a simulation filename.
    
    Returns dict with keys: case_id, wd, hs, tp, wdir, cdir, cspeed
    """
    patterns = {
        'case_id': r'([A-Za-z]+\d+)',
        'wd':      r'WD(\d+\.?\d*)',
        'hs':      r'Hs(\d+\.?\d*)',
        'tp':      r'Tp(\d+\.?\d*)',
        'wdir':    r'Wdir(\d+)',
        'cdir':    r'Cdir(\d+)',
        'cspeed':  r'Cspeed(\d+\.?\d*)',
    }
    result = {}
    for key, pattern in patterns.items():
        m = re.search(pattern, filename)
        if m:
            val = m.group(1)
            result[key] = float(val) if '.' in val else int(val)
    return result

# Example
filename = "DUA001_WD23.8_Hs1.67_Tp4.25_Wdir000_Cd000_Cs000_const_floflex_m9.dat"
params = parse_simulation_filename(filename)
# {'case_id': 'DUA001', 'wd': 23.8, 'hs': 1.67, 'tp': 4.25, 'wdir': 0, 'cdir': 0, 'cspeed': 0}
```

### Generation via ooe

```python
from ooe.config.case_naming import generate_case_filename, generate_custom_case_number

case_number = generate_custom_case_number(base_number=1, wdir=30, seastate=3)
filename = generate_case_filename(
    case_id="DUA001",
    wd=23.8, hs=1.67, tp=4.25, wdir=0,
    extension="const_floflex_m9"
)
```

## Case Numbering Semantics

The case number encodes the constraint model and study type:

| Pattern | Model | Description |
|---------|-------|-------------|
| xx2, xx3, xx4 | Basic FloaterFlex | Standard constraint studies |
| xx5 | Basic + Enhanced Damping | RX=15.0, [2,2]=5.0 custom damping |
| xx6, 6yz | Mode 9B | Mode 9 + velocity-dependent damping (cz=5.0) |
| xx7, xx8, xx9 | Mode 9 | Polynomial constraint studies |
| 1x5, 2x7 | Multi-project | Cross-project campaign studies |

**Wave direction encoding** (xx3 example):
```python
{0: '003', 15: '013', 30: '023', 45: '033', 60: '043', 75: '053', 90: '063'}
```

The tens digit increments by 1 per 15° step; the units digit encodes the seastate number.

## Commands

- **Parse filename**: Extract all parameters from a simulation filename
- **Validate parameters**: Check if parameter values are within expected ranges
- **Format parameters**: Output parameters in a consistent format
- **Compare cases**: Compare parameters between different simulation cases
- **Generate filename**: Create standardized filename from parameters

## Implementation

This skill uses the `parse_sim_names.py` utility script for robust parameter extraction using flexible regex patterns that work regardless of parameter order or formatting variations.

## Cross-References

- [[synthesis/constraint-systems.md|Wiki: Constraint Systems]] — case numbering patterns and their constraint model mapping
- [[synthesis/workflow-overview.md|Wiki: Workflow Overview]] — the batch creation pipeline that uses these filenames
- [[synthesis/ooe-package.md|Wiki: ooe Package]] — `ooe.config.case_naming` module with `generate_case_filename()` / `generate_custom_case_number()`
- Skill: `constraint-systems` — which constraint model each case pattern maps to