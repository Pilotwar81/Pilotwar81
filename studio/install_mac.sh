#!/bin/bash
# Runs songs.py on this Mac every evening at 20:41 (or when it next wakes up).
# Undo with: studio/install_mac.sh --remove
set -e
cd "$(dirname "$0")/.."
name=com.yaya.songs
plist="$HOME/Library/LaunchAgents/$name.plist"
launchctl bootout "gui/$UID/$name" 2>/dev/null || true
if [ "$1" = "--remove" ]; then rm -f "$plist"; echo "Removed."; exit; fi

echo "First run. macOS will ask to let this read the Music app: press OK."
python3 studio/songs.py --push

mkdir -p "$HOME/Library/LaunchAgents"
cat > "$plist" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>$name</string>
  <key>ProgramArguments</key>
  <array><string>$(command -v python3)</string><string>$PWD/studio/songs.py</string><string>--push</string></array>
  <key>StartCalendarInterval</key><dict><key>Hour</key><integer>20</integer><key>Minute</key><integer>41</integer></dict>
  <key>StandardOutPath</key><string>$HOME/.yaya-songs/log.txt</string>
  <key>StandardErrorPath</key><string>$HOME/.yaya-songs/log.txt</string>
</dict></plist>
EOF
launchctl bootstrap "gui/$UID" "$plist"
echo "Done. It looks every evening at 20:41. Log: ~/.yaya-songs/log.txt"
