---
title: "Shapes: Labels"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Shapes,Labels.htm"
toc_path: "Modelling, data and results|Shapes"
source_hash: "f35c05031dce4f2f1756c1944369fd1527114d46.html"
topics: [shapes, labels, text, annotation, 3D view, drawing]
entities_referenced: [Shape]
concepts_referenced: [label shape, text labels, annotation, 3D view, orientation, alignment, escape sequences]
related_pages: [Shapes.md, Shapes,Drawing.md, Shapes,Wireframe.md]
last_ingested: "2026-05-05"
---
# Shapes: Labels

## Summary
A label shape has no physical effect on the model and no geometric shape. It is used solely to draw text labels on the 3D view. Multiple text labels can be defined for each shape, each with configurable position, text, colour, and alignment.

## Key Content

### Overview
A label shape has no physical effect on the model, and no geometric shape. It is used solely to draw text labels on the 3D view. The size of the text can be controlled by the label scale preference.

Label shapes have the following data:

### Orientation
This consists of three rotation angles, rotation 1, 2 and 3, defining the shape's orientation, $\Sxyz$, relative to the connection axes, $\Cxyz$. $\Sxyz$ is calculated by first aligning the shape with $\Cxyz$, such that $\Sxyz = \Cxyz$. Rotation 1 is applied about $\vec{S}_x (=\vec{C}_x)$, followed by rotation 2 about the new $\vec{S}_y$ direction, and finally rotation 3 about the new (and final) $\vec{S}_z$ direction.

### Labels
Multiple text labels can be defined for each shape. Each text label is specified by the following data:

#### Position
The position of the label, with respect to the shape's local axes.

#### Text
The label's text. Line breaks can be inserted in the text using the escape sequence `\n`. The backslash character can be escaped itself using `\\`.

#### Colour
The colour in which the label is drawn.

#### Alignment
The horizontal and vertical alignment of the text. The horizontal alignment can be left justified, right justified or centred. Vertically, the text can be top aligned, bottom aligned or centred.

## Cross-References
- [[Shapes.md|Shapes]] -- overview of all shape types including label shapes
- [[Shapes,Drawing.md|Shapes: Drawing]] -- axis pen colour for label shapes
- [[Shapes,Wireframe.md|Shapes: Wire frame]] -- another drawing-only shape type
