---
title: "Printing, copying and exporting views"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Printing,copyingandexportingviews.htm"
toc_path: "User interface|3D views"
source_hash: "c6d8f56f7df814ebe50b6d7ef273dc2fefe1a938.html"
topics: [user-interface, 3d-views, printing, copying, clipboard, exporting, metafile, monochrome-output, aspect-ratio, printer-setup]
entities_referenced: []
concepts_referenced: [printing-3D-views, copying-to-clipboard, exporting-to-metafile, monochrome-output, aspect-ratio-maintenance, printer-setup]
related_pages: ["3Dviews.md", "Preferences.md", "Filemenu.md", "Editmenu.md"]
last_ingested: "2026-05-05"
---
# Printing, copying and exporting views

## Summary
This page describes how to print, copy to the Windows clipboard, or export OrcaFlex 3D views to Windows graphics metafiles for use in external applications such as word processors and graphics packages. It recommends enabling monochrome output (via Tools | Preferences | Output) when targeting black-and-white printers to avoid light colours appearing as faint grey shades. It also warns that changing the aspect ratio after transfer invalidates the scale bar; in Microsoft Word, dragging picture corners (not sides) preserves the aspect ratio.

## Key Content

3D views may be printed, copied to the windows clipboard, or exported to a windows graphics metafile, so that the pictures may be used in other applications such as word processors and graphics packages.

First select the view and adjust the viewpoint as desired. Then to copy to the clipboard press CTRL+C, or select copy from the popup menu. The popup menu also has commands to print or export the 3D view. If needed, you can first adjust the printer setup using the printer setup command on the popup menu or on the file menu.

If you are printing the view on a black and white printer (or are transferring the view into a document which you intend to print on a black and white printer) then it is often best to first set OrcaFlex to output in monochrome (use the Tools | Preferences | Output menu item). This avoids light colours appearing as faint shades of grey.

After a 3D view has been transferred to another application you should be careful not to change its aspect ratio, since this will produce unequal scaling in the vertical and horizontal directions and invalidate the scale bar. In Word you can maintain aspect ratio by dragging the corners of the picture rather than the sides.

## Cross-References
- [[3Dviews.md|3D views]]
- [Preferences -- Output](Preferences.htm#PreferencesOutput) -- monochrome output preference
- [File menu](Filemenu.htm) -- printer setup, print
- [Edit menu](Editmenu.htm) -- copy
