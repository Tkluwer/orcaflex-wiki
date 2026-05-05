---
title: "Shaded graphics"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shadedgraphics.htm"
toc_path: "User interface|3D views"
source_hash: "b66e5b0ef31dabc1a2104c24298d3232140be5fd.html"
topics: [user-interface, 3d-views, shaded-graphics, PBR, physically-based-rendering, sea-surface, sky, seabed, shadows, 3d-models, video-export, codec, hardware-requirements, DirectX-12]
entities_referenced: [Vessel, Line, 6DBuoy, Shape, Wing]
concepts_referenced: [shaded-graphics, physically-based-rendering, viewer-position, perspective, sea-surface-rendering, sky-rendering, seabed-rendering, shadows, video-export, XVID-codec, MPEG-4, DirectX-12, wire-frame, fill-mode, projection-mode]
related_pages: ["3Dviews.md", "Viewparameters.md", "Navigatingin3Dviews.md", "Environment,Drawing.md", "Vessels.md", "6Dbuoys.md", "Shapes.md"]
last_ingested: "2026-05-05"
---
# Shaded graphics

## Summary
The shaded graphics mode renders the OrcaFlex model as a collection of solid objects with lighting, shading, perspective, and hidden line removal, using a physically based rendering (PBR) approach. It simulates realistic light behaviour including sea surface refraction/reflection, procedurally generated sky with volumetric clouds, shadows, and textured seabed. Users can import detailed 3D models for vessels, 6D buoys, wings, and shapes. This page also covers hardware requirements (DirectX 12), viewer position definition, and video export guidance including recommended XVID codec configuration for shaded replays.

## Key Content

### Using the shaded graphics mode
To a large extent there is no extra work required to build a model for the shaded graphics mode. You can build a model (or take an existing model) in wire frame mode and simply change to shaded graphics mode to see a high quality shaded rendering of your model. OrcaFlex presents the scene using a physically based rendering (PBR) approach, which aims for realism by simulating the behaviour of light in the real world. There are, in addition, a number of things you can do to improve your experience with the shaded graphics mode as described below.

### Sea surface
The sea surface height is sampled across a grid in concentric rings of tiles, with the size of each tile doubling at every level. Thus, the detail is finer close up and coarser further away. To render the surface with higher precision you can increase the sea grid resolution, but this will increase the drawing time. To achieve visual richness whilst keeping a relatively low grid resolution, small ripples can be added to the surface.

The colour of the sea surface is determined by the light transmitted though the surface, and reflected from the environment. The transmitted light is sampled from the scene with no angle of refraction, but a slight offset is made to approximate the effect. The reflected light is sampled from the sky and directly from the sun. The light is also attenuated by absorption and scattering events in the water volume, which are modulated by the more intuitive clarity parameter. This attenuation applies to the scene when the viewer is underwater too if the underwater POV is enabled.

### Sky
The sky is also procedurally generated which allows for advanced atmospheric effects such as varying sky colour and volumetric clouds. You can customise the sky using the sun position and cloud parameters.

### Seabed
The seabed is drawn with a solid pen colour, or as a procedurally textured surface -- refer to the seabed type for more detail on this. If there are objects on the other side of this surface then they can be obscured. The degree of translucency of the seabed can be adjusted to avoid this.

### Shadows
Shadows are cast by objects in the scene according to the sun position and can add depth and realism to the rendering.

### Importing 3D models
Objects like lines are straightforward to draw. OrcaFlex uses the line type outer contact diameter to determine the thickness of each segment of the line.

Other objects, such as vessels, present more difficulties. OrcaFlex will, by default, draw a solid, filled-in shape based on the wire frame data of the object. While this can often be sufficient, you may prefer something more elaborate, in which case you can import a more detailed 3D model, e.g. the turret-moored FPSO above. You can import 3D models for 6D buoys, wings and shapes as well as for vessels.

We provide with OrcaFlex a very basic collection of generic models which you are free to use. These are an FPSO, a turret-moored FPSO, an installation vessel, a semisub and a subsea template. For information on generating and importing 3D models specific to your project please refer to importing 3D models.

### Viewer position
Because the isometric wire frame view is perspective-free, it does not have a viewer position associated with it. Shaded graphics mode, however, does use perspective and so, as well as the view centre, requires in addition the concept of the **viewer position**. In OrcaFlex we define the viewer position to be in a line in the view direction (defined by the view azimuth and view elevation) at a distance of view size $\times$ 1.5 from the view centre. It is possible to rotate the view around both the view centre and around the viewer position.

### Video export
As with wire frame views, OrcaFlex can export video files of replays in shaded views. When producing videos it is very important to use compression, otherwise the video file size quickly becomes unreasonably large. The software that performs this compression is called a *codec*.

For wire frame replays OrcaFlex uses a Windows codec called run-length encoding. This codec is not, however, suitable for shaded replays; in fact, there is no suitable built-in codec in Windows. Consequently, if you wish to export shaded-mode videos, you may need to install an appropriate codec yourself. We recommend using an MPEG-4 codec, many of which are available. In our experience the freely available XVID codec performs very well.

The XVID codec can be downloaded from [Xvid](https://www.xvid.com/). Once installed we recommend that you make the following minor configuration changes to the XVID encoder:

1. Set **target quantizer** to 2.00.
2. In **other options** on the **encoder** page *uncheck* the **display encoding status** setting.

The XVID encoder settings can be found in Start Menu | Programs | Xvid | Configure Encoder.

In order to export videos from 64 bit OrcaFlex, you must have a 64 bit codec installed. The latest versions of the XVID codec install both 32 and 64 bit versions. However, if you installed an older version of XVID you might only have the 32 bit version of the codec installed: in this case, you will need to install the latest version for 64 bit compatibility.

If you wish to install and use a different codec, you must define its properties on the preferences form. Packages containing a number of different video codecs are available on the internet, but you should be aware that these are usually the decoders only (for *viewing* video): they do not generally contain the encoder part necessary to *create* video, so cannot be used by OrcaFlex to export video.

### Hardware requirements
The shaded graphics mode requires a DirectX 12 compatible graphics card. If your machine's graphics capabilities are insufficient then the shaded graphics mode may fail to function properly or indeed fail to function at all. For example, low quality, blocky images usually indicate a graphics card with insufficient memory. This problem can also manifest itself by failure to draw the sky, which instead appears plain white.

For best results you should centre your model close to the global origin. The move selected objects facility can help you do this.

## Cross-References
- [[3Dviews.md|3D views]] -- overview of 3D view windows
- [[Viewparameters.md|View parameters]] -- view azimuth, elevation, size, centre
- [[Navigatingin3Dviews.md|Navigating in 3D views]] -- rotation controls including viewer position rotation
- [Environment](Environment.htm) -- sea surface, seabed definitions
- [Environment -- Drawing](Environment,Drawing.htm) -- sea grid resolution, ripples, clarity, underwater POV, sun position, clouds, seabed type, translucency, shadows
- [[Vessels.md|Vessels]] -- vessel objects
- [[6Dbuoys.md|6D buoys]] -- 6D buoy objects
- [6D buoys -- Wings](6Dbuoys,Wings.htm)
- [[Shapes.md|Shapes]] -- shape objects
- [[Lines.md|Lines]] -- line objects
- [Line types -- Contact data](Linetypes,Contactdata.htm) -- outer contact diameter
- [Importing 3D models](Importing3Dmodels.htm)
- [Replays](Replays.htm)
- [Preferences](Preferences.htm) -- video preferences
- [[Modelbrowser.md|Model browser]] -- move selected objects facility
