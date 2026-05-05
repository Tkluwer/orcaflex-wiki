---
title: "Importing 3D models"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Importing3Dmodels.htm"
toc_path: "User interface|3D views"
source_hash: "823ad79bc1446609aa4686519d46899d5a31743c.html"
topics: [user-interface, 3d-views, shaded-graphics, importing, 3d-models, assimp, directx, wavefront-obj, pbr, materials, textures, panel-mesh]
entities_referenced: []
concepts_referenced: [shaded-graphics, physically-based-rendering, 3d-model-import, assimp-library, directx-format, wavefront-obj, panel-mesh, pbr-materials, pbr-textures, coordinate-systems, mirror-in-plane]
related_pages: ["Shadedgraphics.md", "3Dviews.md", "Importingwireframedrawingdata.md", "Coordinatesystems.md"]
last_ingested: "2026-05-05"
---
# Importing 3D models

## Summary
Detailed 3D models can be imported into OrcaFlex for use in shaded graphics views to represent model objects such as vessels, buoys, and templates. OrcaFlex supports importing from DirectX `.x`, Wavefront `.obj`, and several panel mesh formats (Wamit, Aqwa, Hydrostar, Sesam, Nemoh, Gmsh). It uses the Open Asset Importer Library (Assimp) for import and renders models using Physically Based Rendering (PBR). Assimp material properties (colour, metallic, roughness, opacity, etc.) and textures (diffuse, emissive, normals, etc.) are supported, with specific valid ranges and colour space conventions documented.

## Key Content

### Supported file formats
Detailed 3D models can be imported into OrcaFlex and used to represent the various model objects in shaded graphics. Included with OrcaFlex installation is a collection of very basic, generic models which you are free to use. If you wish to use a detailed model of a project-specific vessel, buoy, template etc, you can import such models into OrcaFlex in one of the following formats:

1. Microsoft's DirectX `.x` file format
2. Wavefront `.obj` format
3. Wamit `.gdf`, `.fdf` or `.csf` panel mesh
4. Aqwa `.dat` panel mesh
5. Hydrostar `.hst` panel mesh
6. Sesam `.fem` panel mesh
7. Nemoh `.dat` panel mesh
8. Gmsh `.msh` panel mesh

These describe a surface mesh and, possibly, material (colour and texture) properties for such a model.

OrcaFlex displays 3D models using a Physically Based Rendering (PBR) approach. This means that you can render a model that uses materials and textures that define optical properties further than the base colour, to improve the photorealism of the render.

### 3D modelling packages
A number of 3D modelling packages are available which support export in `.x` or `.obj` format. An up-to-date list of these, both commercial and free or open source, with links to their respective websites, is maintained on the Orcina website on the shaded graphics support page.

### Assimp
OrcaFlex uses the Open Asset Importer Library (Assimp) to import both DirectX and OBJ files. You should be able import these file types into OrcaFlex directly from the export of most 3D modelling packages.

To ensure that the 3D model is properly aligned with the OrcaFlex coordinate system, you can either export it with the axes already aligned, or you can apply a translation and rotation to the 3D model within OrcaFlex.

The model can also be switched between the right or left-handed axis convention using the **mirror in plane** option (this also modifies the face normals and winding direction to preserve the lighting and culling characteristics).

Assimp imports 3D models from various file formats into common data structures, and OrcaFlex makes use of a subset of this information. Specifically, of the material properties, OrcaFlex uses the following:

| Assimp property | OrcaFlex usage | Valid range |
|----------------|----------------|-------------|
| COLOR_DIFFUSE | Base colour to render the object. | sRGB |
| COLOR_EMISSIVE | Emitted light (does not affect other objects). | sRGB |
| METALLIC_FACTOR | 0 to treat the object as a dialectric, 1 to treat the object as a metal. | 0 to 1 |
| REFLECTIVITY | Modulate the specular highlights. | 0 to 1 |
| REFRACTI | Alternative method of modulating the specular highlights if REFLECTIVITY is omitted. | 1 to 1.8 |
| ROUGHNESS_FACTOR | Modulate from smooth to rough. | 0 to 1 |
| SHININESS | Alternative method of modulating rough to smooth, interpreted as Blinn-Phong power | >= 0 |
| ANISOTROPY_FACTOR | Modulate asymmetry in specular reflection. | 0 to 1 |
| SHEEN_COLOR_FACTOR | An additional grazing component. | 0 to 1 |
| CLEARCOAT_FACTOR | A second layer of specular reflection. | 0 to 1 |
| CLEARCOAT_ROUGHNESS_FACTOR | Modulate the glossiness of the clearcoat layer. | 0 to 1 |
| BUMPSCALING | Modulate the effect of the normal map texture. | 0 to 1 |
| OPACITY | Transparency. | 0 to 1 |

OrcaFlex also uses PBR textures associated with a material to provide per pixel detail. Specifically, OrcaFlex uses the following:

| Assimp texture | OrcaFlex usage |
|---------------|----------------|
| DIFFUSE | Combined with the base colour (COLOR_DIFFUSE), defined in sRGB. |
| EMISSIVE | Overrides the emissive colour (COLOR_EMISSIVE), defined in sRGB. |
| DIFFUSE_ROUGHNESS | Combined with the roughness value (ROUGHNESS_FACTOR). |
| AMBIENT | Ambient occlusion -- indirect shadowing. |
| SPECULAR | Combined with the specular value (REFLECTIVITY). |
| NORMALS | Normal map -- sub vertex surface normals, defined in tangent space ($X$ left, $Y$ forward, $Z$ up). |
| METALNESS | Combined with the metallic value (METALLIC_FACTOR). |
| SHEEN | Combined with the sheen value (SHEEN_COLOR_FACTOR). |

**Note:** Starting in OrcaFlex 11.6, texture coordinates of a 3D model are assumed to adhere to the standard convention that $(0,0)$ corresponds to the **bottom-left** corner of an image. Earlier versions of OrcaFlex assumed $(0,0)$ to be the **top-left**. Please contact Orcina if you need help adapting your existing 3D models to this convention.

### Wavefront OBJ file format
The Wavefront `.obj` file format and the associated material files (`.mtl`) is a commonly used interchange format for 3D meshes and their properties.

The `.mtl` files are optional, if no material files are referenced by the `.obj` file, the object will be drawn in the pen colour defined by that object's drawing data in OrcaFlex.

### DirectX file format
OrcaFlex assumes that DirectX models have a left-handed coordinate convention (with the $z$-axis positive into the screen, and the $x$ and $y$ axes in the plane of the screen), and thus automatically applies a transformation to the 3D model into the OrcaFlex coordinate system on import.

## Cross-References
- [[Shadedgraphics.md|Shaded graphics]]
- [OrcaFlex image gallery](https://www.orcina.com/orcaflex/images/)
- [OrcaFlex examples](OrcaFlexexamples.htm)
- [Assimp library](https://github.com/assimp/assimp)
- [Assimp materials documentation](https://documentation.help/assimp/materials.html)
- [OBJ specification](http://www.martinreddy.net/gfx/3d/OBJ.spec)
- [MTL specification](http://paulbourke.net/dataformats/mtl/)
- [Shaded graphics support page](https://www.orcina.com/support/shadedgraphics/#ImportingModels)
- [Physically Based Rendering (Wikipedia)](https://en.wikipedia.org/wiki/Physically_based_rendering)
- [Blinn-Phong reflection model](https://en.wikipedia.org/wiki/Blinn%E2%80%93Phong_reflection_model)
- [[Coordinatesystems.md|Coordinate systems]]
- [[Importingwireframedrawingdata.md|Importing wire frame drawing data]]
- [Orcina contact](Orcina.htm)
