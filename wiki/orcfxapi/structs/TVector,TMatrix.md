---
title: "TVector, TMatrix"
product: "OrcFxAPI"
type: reference
language: "C"
source_url: "https://www.orcina.com/webhelp/OrcFxAPI/Content/html/TVector,TMatrix.htm"
source_hash: "9b7428b7802a8ca47e8b845aff3ffd8cf3590e02.html"
topics: [struct, vector, matrix, math-types, fundamental]
related_functions: []
---
# TVector, TMatrix

## Purpose
These types represent 3D vectors and matrices, as well as 2D and 6D variants. They are declared as either arrays or structures depending on the `_IndexedVectorsAndMatrices_` conditional compilation flag.

## Definitions

### 3D Types
If `_IndexedVectorsAndMatrices_` is defined:
```c
typedef double TVector[3];
typedef TVector TMatrix[3];
```

Otherwise (structure form):
```c
typedef struct { double X, Y, Z; } TVector;
typedef struct { TVector X, Y, Z; } TMatrix;
```

### 2D and 6D Variants
If `_IndexedVectorsAndMatrices_` is defined:
```c
typedef double TVector2[2];
typedef double TVector6[6];
typedef TVector2 TMatrix2[2];
typedef TVector6 TMatrix6[6];
```

Otherwise (structure form):
```c
typedef struct { double X, Y; } TVector2;
typedef struct { double TX, TY, TZ, RX, RY, RZ; } TVector6;
typedef struct { TVector2 X, Y; } TMatrix2;
typedef struct { TVector6 TX, TY, TZ, RX, RY, RZ; } TMatrix6;
```

## Notes
- `TVector`: a 3-element vector (X, Y, Z). Used for positions, velocities, etc.
- `TMatrix`: a 3x3 matrix stored as three row vectors. In row-major order, the first 3 elements are the first row (x-direction), the next 3 the second row (y-direction), and the last 3 the third row (z-direction).
- `TVector2`: a 2-element vector (X, Y).
- `TVector6`: a 6-element vector used for (TX, TY, TZ, RX, RY, RZ) — typically translations and rotations.
- `TMatrix2`: a 2x2 matrix.
- `TMatrix6`: a 6x6 matrix.
