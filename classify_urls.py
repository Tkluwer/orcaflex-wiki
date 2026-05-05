"""
Phase 2: URL-to-Category Classifier

Reads both url_index.json files and outputs wiki/.category-map.json mapping
every URL to its wiki output path, page type, and topic group.

Classification rules:
  OrcFxAPI:
    C_*                   -> orcfxapi/c-api/           (type: reference)
    T[A-Z]*               -> orcfxapi/structs/          (type: reference)
    *Proc (callbacks)     -> orcfxapi/structs/          (type: reference)
    Pythonreference,*     -> orcfxapi/python/           (type: reference)
    MATLABreference,*     -> orcfxapi/matlab/           (type: reference)
    Pythoninterface,*     -> orcfxapi/concepts/         (type: source-summary)
    MATLABinterface,*     -> orcfxapi/concepts/         (type: source-summary)
    Pythonexternalfunction* -> orcfxapi/external-functions/ (type: source-summary)
    Nativeexternalfunction* -> orcfxapi/external-functions/ (type: source-summary)
    Externalfunctions     -> orcfxapi/external-functions/ (type: source-summary)
    Externallycalculated* -> orcfxapi/external-functions/ (type: source-summary)
    Modelbuilding,*       -> orcfxapi/source-summaries/ (type: source-summary)
    rest (root slugs)     -> orcfxapi/source-summaries/ (type: source-summary)

  OrcaFlex:
    All pages -> orcaflex/source-summaries/ (type: source-summary)
    Plus topic_group assignment for batch prioritization.
"""

import json
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ── OrcFxAPI classification ──────────────────────────────────────────────

def classify_orcfxapi_slug(slug):
    """
    Classify an OrcFxAPI URL slug.
    Returns (wiki_subdir, page_type, topic_group)
    """
    # C_* functions -> c-api reference pages
    if re.match(r'^C_[A-Z]', slug):
        return ('c-api', 'reference', 'c-api-function')

    # T* structs (T + uppercase letter)
    if re.match(r'^T[A-Z]', slug):
        return ('structs', 'reference', 'struct')

    # Callback proc type definitions
    if slug.endswith('Proc') and not slug.startswith(('Python', 'MATLAB', 'C_')):
        return ('structs', 'reference', 'callback-type')

    # Python reference classes
    if slug.startswith('Pythonreference,'):
        return ('python', 'reference', 'python-reference')

    # MATLAB reference functions
    if slug.startswith('MATLABreference,'):
        return ('matlab', 'reference', 'matlab-reference')

    # Python interface concepts
    if slug.startswith('Pythoninterface,'):
        return ('concepts', 'source-summary', 'python-interface')

    # MATLAB interface concepts
    if slug.startswith('MATLABinterface,'):
        return ('concepts', 'source-summary', 'matlab-interface')

    # Python external functions
    if slug.startswith('Pythonexternalfunction'):
        return ('external-functions', 'source-summary', 'python-ext-fn')

    # Native external functions
    if slug.startswith('Nativeexternalfunction'):
        return ('external-functions', 'source-summary', 'native-ext-fn')

    # General external functions page
    if slug == 'Externalfunctions':
        return ('external-functions', 'source-summary', 'external-functions')

    # Externally calculated stiffness pages
    if slug.startswith('Externallycalculated'):
        return ('external-functions', 'source-summary', 'external-functions')

    # Model building concepts
    if slug.startswith('Modelbuilding,'):
        return ('source-summaries', 'source-summary', 'model-building')

    # Constants (Orcina prefixes)
    if slug.startswith('Orcina') and slug not in ('Orcina',):
        return ('structs', 'reference', 'constants')

    # Root-level general pages
    return ('source-summaries', 'source-summary', 'general')


def classify_orcaflex_slug(slug):
    """
    Classify an OrcaFlex URL slug.
    Returns (wiki_subdir, page_type, topic_group)
    """
    # Introduction / getting started
    intro_slugs = {
        'Introduction', "What'snewinthisversion", 'Whatwasnewinpreviousversions',
        'InstallingOrcaFlex', 'RunningOrcaFlex', 'Demonstrationversion',
        'OrcaFlexexamples', 'ValidationandQA', 'Orcina', 'Orcinalicencemonitor',
        'Parallelprocessing', 'DistributedOrcaFlex', 'Referencesandlinks',
    }
    if slug in intro_slugs:
        return ('source-summaries', 'source-summary', 'introduction')

    # UI: menus, views, windows
    ui_patterns = [
        r'menu$', r'^[A-Z][a-z]+menu$', r'^Menus$',
        r'^Toolbar$', r'^Statusbar$', r'^3Dviews$',
        r'^Modelbrowser', r'^Programwindows$', r'^Mouseandkeyboard',
        r'^Navigatingin3D', r'^View(parameters|control|filter)',
        r'^Shadedgraphics$', r'^Replay', r'^Workspace', r'^Windowmenu$',
        r'^Graphs$', r'^Graphmenu$', r'^Modifyinggraphs$',
        r'^Customreplay', r'^Printing', r'^Selectingobjects$',
        r'^Draggingobjects$', r'^Viewfilters', r'^Spreadsheets$',
        r'^Textwindows$', r'^Preferences$', r'^Dataforms$', r'^Dataformediting$',
        r'^Allobjectsdataform$', r'^Comparingdata$', r'^Importingwireframedrawing',
        r'^Importing3Dmodels$', r'^Howobjectsaredrawn$',
    ]
    for pat in ui_patterns:
        if re.match(pat, slug):
            return ('source-summaries', 'source-summary', 'ui')

    # File management
    if slug in ('Datafiles', 'Simulationfiles', 'Logfiles', 'Relativepaths'):
        return ('source-summaries', 'source-summary', 'files')
    if slug.startswith('Textdatafiles'):
        return ('source-summaries', 'source-summary', 'files')

    # Libraries
    if slug in ('Libraries', 'Usinglibraries', 'Buildingalibrary'):
        return ('source-summaries', 'source-summary', 'libraries')

    # Model building / general model concepts
    model_slugs = {
        'Themodel', 'Modelstates', 'Connectingobjects', 'Objectconnections',
        'Objecttags', 'Creatinganddestroyingobjects', 'Coordinatesystems',
        'Directionconventions', 'Datafields', 'Modellingintroduction',
        'Modellingbendrestrictors', 'Modellingcompressioninflexibles',
        'Modellinglinefeeding', 'Modellingnonlinearhomogeneouspipes',
        'Modellingspoolpieces', 'Modellingstressjoints', 'Modellingvesselslowdrift',
    }
    if slug in model_slugs:
        return ('source-summaries', 'source-summary', 'model-building')
    if slug.startswith('Generaldata'):
        return ('source-summaries', 'source-summary', 'model-building')
    if slug.startswith('Linecontact'):
        return ('source-summaries', 'source-summary', 'model-building')
    if slug.startswith('Modelling') and slug != 'Modellingintroduction':
        return ('source-summaries', 'source-summary', 'model-building')

    # Import
    if slug.startswith('Importinghydrodynamicdata'):
        return ('source-summaries', 'source-summary', 'import')

    # Objects: Vessel
    if slug in ('Vessels', 'Vesselmodellingoverview', 'Vesselresponsereports',
                'Vesselmooringstiffnesscalculation'):
        return ('source-summaries', 'source-summary', 'vessel')
    if slug.startswith('Vesseldata') or slug.startswith('Vesselresults'):
        return ('source-summaries', 'source-summary', 'vessel')
    if slug.startswith('Vesseltypes'):
        return ('source-summaries', 'source-summary', 'vessel')

    # Objects: Line
    if slug == 'Lines' or slug == 'Linesetupwizard':
        return ('source-summaries', 'source-summary', 'line')
    if slug.startswith('Linedata') or slug.startswith('Lineresults'):
        return ('source-summaries', 'source-summary', 'line')
    if slug.startswith('Lines,'):  # Lines,Analyticcatenary etc.
        return ('source-summaries', 'source-summary', 'line')

    # Line types
    if slug.startswith('Linetypes') or slug.startswith('Linetypewizard'):
        return ('source-summaries', 'source-summary', 'line-types')
    if slug.startswith('Linewithfloats'):
        return ('source-summaries', 'source-summary', 'line-types')
    if slug.startswith('Homogeneouspipe'):
        return ('source-summaries', 'source-summary', 'line-types')
    if slug.startswith('Hosesandumbilicals'):
        return ('source-summaries', 'source-summary', 'line-types')
    if slug.startswith('Chain'):
        return ('source-summaries', 'source-summary', 'line-types')
    if slug.startswith('Ropewire'):
        return ('source-summaries', 'source-summary', 'line-types')
    if slug.startswith('Covertypes'):
        return ('source-summaries', 'source-summary', 'line-types')

    # Objects: 6D Buoy
    if slug.startswith('6Dbuoys'):
        return ('source-summaries', 'source-summary', '6d-buoy')

    # Objects: 3D Buoy
    if slug.startswith('3Dbuoys'):
        return ('source-summaries', 'source-summary', '3d-buoy')

    # Objects: Turbine
    if slug == 'Turbines':
        return ('source-summaries', 'source-summary', 'turbine')
    if slug.startswith('Turbinedata') or slug.startswith('Turbineresults'):
        return ('source-summaries', 'source-summary', 'turbine')

    # Objects: Constraint
    if slug == 'Constraints':
        return ('source-summaries', 'source-summary', 'constraint')
    if slug.startswith('Constraints,'):
        return ('source-summaries', 'source-summary', 'constraint')

    # Objects: Winch
    if slug.startswith('Winches'):
        return ('source-summaries', 'source-summary', 'winch')

    # Objects: Shape
    if slug.startswith('Shapes'):
        return ('source-summaries', 'source-summary', 'shape')

    # Objects: Link
    if slug.startswith('Links'):
        return ('source-summaries', 'source-summary', 'link')

    # Objects: Attachment
    if slug.startswith('Attachments') or slug.startswith('Attachmenttypes'):
        return ('source-summaries', 'source-summary', 'attachment')

    # Objects: Support
    if slug.startswith('Supports'):
        return ('source-summaries', 'source-summary', 'support')

    # Objects: Turbine blade/wing
    if slug.startswith('Wingtypedata'):
        return ('source-summaries', 'source-summary', 'turbine')
    if slug.startswith('Morisonelements'):
        return ('source-summaries', 'source-summary', 'objects')

    # Theory
    theory_patterns = [
        r'theory', r"Morison'sequation", r'Buoyancyvariationwithdepth',
        r'Rayleighdamping', r'Variableaddedmass', r'Variabledata',
        r'Variationmodels', r'Interpolationmethods',
    ]
    for pat in theory_patterns:
        if re.search(pat, slug):
            return ('source-summaries', 'source-summary', 'theory')

    # Statics
    if slug.startswith('Linestatics') or slug == 'Staticanalysis' or slug == 'Buoyandvesselstatics':
        return ('source-summaries', 'source-summary', 'statics')

    # Dynamics
    dynamics_slugs = {
        'Dynamicanalysis', 'Timedomainmodels', 'Timedomainfiltering',
        'Spectralresponseanalysis', 'Useofdiffractionanalysisdata',
    }
    if slug in dynamics_slugs:
        return ('source-summaries', 'source-summary', 'dynamics')
    if slug.startswith('Dynamicanalysis,'):
        return ('source-summaries', 'source-summary', 'dynamics')

    # Environment
    env_patterns = [
        r'^Environment', r'^Waves,', r'^Waves$', r'^Wavetheory$',
        r'^Windspectra$', r'^Wavescatterconversion',
        r'^Currenttheory$', r'^Seabed',
    ]
    for pat in env_patterns:
        if re.match(pat, slug):
            return ('source-summaries', 'source-summary', 'environment')

    # Fatigue
    if slug.startswith('Fatigueanalysis'):
        return ('source-summaries', 'source-summary', 'fatigue')

    # Modal
    if slug.startswith('Modalanalysis'):
        return ('source-summaries', 'source-summary', 'modal')

    # VIV
    viv_patterns = [
        r'^VIV', r'^Vortex', r'^Wakeoscillator', r'^Milanwake',
        r'^IwanandBlevins', r'^SHEAR7',
    ]
    for pat in viv_patterns:
        if re.match(pat, slug):
            return ('source-summaries', 'source-summary', 'viv')

    # Code checks
    if slug.startswith('Codechecks'):
        return ('source-summaries', 'source-summary', 'code-checks')

    # Results
    if slug.startswith('Results'):
        return ('source-summaries', 'source-summary', 'results')

    # Post-processing
    if slug.startswith('Post-processing'):
        return ('source-summaries', 'source-summary', 'post-processing')

    # Automation / batch
    if slug.startswith('Automation') or slug.startswith('Batchscript'):
        return ('source-summaries', 'source-summary', 'automation')

    # External functions (in OrcaFlex context)
    if slug == 'Externalfunctions':
        return ('source-summaries', 'source-summary', 'automation')
    if slug.startswith('Pythonappliedloads') or slug.startswith('Pythonvariabledata'):
        return ('source-summaries', 'source-summary', 'automation')

    # Vessel theory
    if slug.startswith('Vesseltheory'):
        return ('source-summaries', 'source-summary', 'theory')

    # Line theory
    if slug.startswith('Linetheory'):
        return ('source-summaries', 'source-summary', 'theory')

    # 6D buoy theory
    if slug.startswith('6Dbuoytheory'):
        return ('source-summaries', 'source-summary', 'theory')

    # Other theory
    if slug in ('Winchtheory', 'Shapetheory', 'Slammingtheory', 'Frictiontheory',
                'Frictioncoefficientsdata', 'P-ymodels,Data', 'P-ymodels,Modellingdetails'):
        return ('source-summaries', 'source-summary', 'theory')

    # Restart / transfers
    if slug in ('Restartanalyses', 'Transferringparentmodelstateforrestartanalyses'):
        return ('source-summaries', 'source-summary', 'model-building')

    # Time history
    if slug == 'Timehistorydata':
        return ('source-summaries', 'source-summary', 'results')

    # Catch-all for any remaining known patterns
    if slug.startswith('Compoundobjectpropertiesreport'):
        return ('source-summaries', 'source-summary', 'objects')
    if slug == 'Dragchainresults' or slug == 'Flexjointresults':
        return ('source-summaries', 'source-summary', 'attachment')
    if slug == 'Vesselresponsereports':
        return ('source-summaries', 'source-summary', 'vessel')

    # Fallback
    return ('source-summaries', 'source-summary', 'general')


def build_category_map():
    """Main entry point: read both url_index files, classify all URLs, write output."""
    products = {
        'OrcaFlex': {
            'index_path': os.path.join(BASE_DIR, 'data', 'metadata', 'OrcaFlex', 'url_index.json'),
            'classifier': classify_orcaflex_slug,
        },
        'OrcFxAPI': {
            'index_path': os.path.join(BASE_DIR, 'data', 'metadata', 'OrcFxAPI', 'url_index.json'),
            'classifier': classify_orcfxapi_slug,
        },
    }

    category_map = {}
    stats = {}

    for product, config in products.items():
        with open(config['index_path'], 'r', encoding='utf-8') as f:
            url_index = json.load(f)

        classifier = config['classifier']
        product_stats = {}

        for url, hash_file in url_index.items():
            # Extract URL slug: part after /Content/html/ and before .htm
            m = re.search(r'/Content/html/(.+?)\.htm$', url)
            if not m:
                print(f"WARNING: Could not extract slug from URL: {url}")
                continue
            slug = m.group(1)

            subdir, page_type, topic_group = classifier(slug)

            wiki_path = f"{product.lower()}/{subdir}/{slug}.md"

            category_map[url] = {
                'product': product,
                'url_slug': slug,
                'hash_file': hash_file,
                'wiki_path': wiki_path,
                'page_type': page_type,
                'topic_group': topic_group,
            }

            # Stats
            key = f"{subdir}/{page_type}"
            product_stats[key] = product_stats.get(key, 0) + 1

        stats[product] = product_stats

    # Write output
    output_path = os.path.join(BASE_DIR, 'wiki', '.category-map.json')
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(category_map, f, indent=2, sort_keys=True)

    # Print summary
    print("=" * 60)
    print("URL-to-Category Classifier — Summary")
    print("=" * 60)

    total = 0
    for product in ['OrcaFlex', 'OrcFxAPI']:
        product_total = sum(stats[product].values())
        total += product_total
        print(f"\n{product} ({product_total} URLs):")
        for key, count in sorted(stats[product].items()):
            subdir, ptype = key.split('/')
            print(f"  {subdir:30s} [{ptype:15s}] {count:4d}")

    print(f"\nTotal: {total} URLs mapped")
    print(f"Output: {output_path}")
    print("=" * 60)

    # Validate counts
    expected_orcaflex = 539
    expected_orcfxapi = 478
    orcaflex_count = sum(stats['OrcaFlex'].values())
    orcfxapi_count = sum(stats['OrcFxAPI'].values())

    assert orcaflex_count == expected_orcaflex, \
        f"OrcaFlex count mismatch: {orcaflex_count} != {expected_orcaflex}"
    assert orcfxapi_count == expected_orcfxapi, \
        f"OrcFxAPI count mismatch: {orcfxapi_count} != {expected_orcfxapi}"
    print("\nValidation: counts match expected (539 + 478 = 1017)")


if __name__ == '__main__':
    build_category_map()
