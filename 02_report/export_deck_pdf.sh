#!/bin/sh
# Export the deck to PDF with PowerPoint (macOS).
D="$(cd "$(dirname "$0")/../03_deliverables" && pwd)"
osascript - "$D/Orsted_Strategy_Executive_Deck.pptx" "$D/Orsted_Strategy_Executive_Deck.pdf" <<'A'
on run argv
 set src to POSIX file (item 1 of argv)
 set dst to POSIX file (item 2 of argv)
 tell application "Microsoft PowerPoint"
  activate
  open src
  delay 4
  set p to active presentation
  save p in dst as save as PDF
  delay 2
  close p saving no
 end tell
end run
A
