---
title: "Text windows"
product: "OrcaFlex"
type: source-summary
source_url: "https://www.orcina.com/webhelp/OrcaFlex/Content/html/Textwindows.htm"
toc_path: "User interface"
source_hash: "641197326cf884e552942fb8e9919de04f282ab2.html"
topics: [user-interface, text-windows, reports, printing, clipboard, statics-progress, export]
entities_referenced: []
concepts_referenced: [text-windows, statics-progress, report-viewing, text-export, printing-text-windows]
related_pages: ["Programwindows.md", "Filemenu.md", "Staticanalysis.md"]
last_ingested: "2026-05-05"
---
# Text windows

## Summary
Simple text windows are used for some reports in OrcaFlex. They support printing via File | Print, copying selected text to the clipboard for pasting into other applications, and exporting to a file. The page also describes the statics progress window, which shows detailed progress messages during a static analysis calculation and can be viewed by clicking the status bar message box during statics or via the Window menu.

## Key Content

### General text windows
Simple text windows are used for some reports. To print a text window, use the File | Print menu. You can also copy text to the clipboard -- simply select a region of text and then use the Edit | Copy menu item (or press `CTRL+C`). From the clipboard you can then paste it into another application. Alternatively, you can export the text to a file using the window's file menu or the popup menu.

### Statics progress window
During a statics calculation, the progress of the calculation is shown in the message box on the status bar. These messages are also sent to a text window, the statics progress window. This text window is not shown by default: it may be viewed, if you wish to watch the process more closely, by clicking on the message box during statics or by selecting the Window | Statics progress menu item. Like other text windows it may be printed, copied or exported, as described above. You can also set a preference to show this window automatically if the statics calculation fails.

## Cross-References
- [[Programwindows.md|Program windows]] -- text windows are a child window type
- [[Filemenu.md|File menu]] -- File | Print
- [[Staticanalysis.md|Static analysis]]
- [Edit menu -- copy](Editmenu.htm#MenuEditCopy)
- [Window menu -- statics progress](Windowmenu.htm#MenuWindowStaticsProgress)
- [Preferences -- show statics progress automatically](Preferences.htm#PreferencesMiscellaneous)
- [Status bar](Statusbar.htm)
