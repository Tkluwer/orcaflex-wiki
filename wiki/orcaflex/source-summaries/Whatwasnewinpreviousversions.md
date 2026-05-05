---
title: "What was new in previous versions"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Whatwasnewinpreviousversions.htm"
toc_path: "Introduction"
source_hash: "13bc37ebe6903aec259c88aee33a2175b9a27c6c.html"
topics: [version history, release notes, 7.0 to 11.5, new features, bug fixes, changelog]
entities_referenced: [Line, Vessel, 6D Buoy, Turbine, Constraint, Shape, Line Type]
concepts_referenced: [version history, release notes, new features, bug fixes, OrcaFlex changelog]
related_pages: [What'snewinthisversion.md]
last_ingested: "2026-05-05"
---
# What was new in previous versions

## Summary
A comprehensive changelog covering all changes to OrcaFlex from version 7.0 through 11.5f. Organised by major version with expandable sections for each. Covers new features, enhancements, and bug fixes across all areas including lines, vessels, turbines, constraints, shapes, analysis types, user interface, automation, and the OrcFxAPI.

## Key Content

This page lists all changes made to OrcaFlex since version 7.0. The list is extensive and covers versions:

| Version Range | Coverage |
|---------------|----------|
| 11.5 | a through f |
| 11.4 | a through d |
| 11.3 | a through g |
| 11.2 | a through d |
| 11.1 | a through e |
| 11.0 | a through d |
| 10.3 | a through d |
| 10.2 | a through d |
| 10.1 | a through c |
| 10.0 | a through d |
| 9.8 | a through d |
| 9.7 | a through e |
| 9.6 | a through c |
| 9.5 | a through e |
| 9.4 | a through d |
| 9.3 | a through g |
| 9.2 | a through f |
| 9.1 | a through d |
| 9.0 | a through e |
| 8.7 | a |
| 8.4 to 8.6 | various |
| 7.1 to 8.3 | various |

### Selected Highlights from 11.5a

**Lines:**
- Buried lines via line covered sections (upheaval buckling and pipe ratcheting)
- Axial static-dynamic stiffness for synthetic ropes with rate-dependent stiffness
- Show pre-bend node positions button
- Profiled line types now usable with length from end positions
- Maximum segments per line section increased from 2,000 to 50,000
- Spline control points increased to 1,000
- Seabed resistance profiles: new N/A unloading stiffness option, zero stiffness option, improved restart behaviour
- Summary results now include seabed span page

**Turbines:**
- Initial rotor angular velocity specifiable for quasi-dynamic static equilibrium
- Blade DOFs can be solved in rotating frame (improved stability, larger time steps)

**Analysis:**
- Rigid connections can now be enforced indirectly using Lagrange multiplier techniques (performance benefits for long connection chains)

**Vessels:**
- Time domain panel pressure results now available
- Other damping now available
- Support for secondary structures via child vessel connections
- Prescribed motion vessels now support RAOs and applied loads
- New vessel type modelling overview and streamlined data form

For the complete history from 7.0 to 11.4, refer to the source page which contains detailed expandable sections for each version covering hundreds of feature additions and bug fixes across all areas of the program.

## Cross-References
- [[What'snewinthisversion.md|What's new in this version]] -- current version (11.6) changes
