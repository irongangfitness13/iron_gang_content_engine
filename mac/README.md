# Voiceover downloads on your Mac (since 12/13/2026)

The scheduled runs make your voiceovers with Artlist ("Josh v2"), but their cloud machine can't
download the audio from Artlist. Your Mac can. So:

1. The Wednesday run makes next week's voiceovers and saves one small link file per video in
   `Dropbox/Iron Gang Content Engine/7 Voiceovers/<Clip ID>.vo.url`.
2. `vo_fetch.py` on your Mac checks that folder every 15 minutes and downloads each one to
   `<Clip ID>.vo.mp3` in the same folder. Dropbox syncs it.
3. The Sunday run picks up the mp3 and mixes it into the video.

Your Mac has to be on (awake or waking up) with Dropbox running at least once between Wednesday
morning and Sunday 4:23 AM. If it isn't, Sunday edits those videos without a voiceover and tells you.

Needs: Dropbox syncing on the Mac, and Python 3 (`/usr/bin/python3`; if macOS asks to install the
command line developer tools the first time, say yes).

## One-time setup (about 5 minutes, in Terminal)

1. Get the files: download `vo_fetch.py` and `com.irongang.vofetch.plist` from this folder on GitHub
   (github.com/irongangfitness13/iron_gang_content_engine, folder `mac`) into your Downloads folder.
2. Copy the helper:
   `mkdir -p ~/IronGang && cp ~/Downloads/vo_fetch.py ~/IronGang/`
3. Test it (changes nothing):
   `/usr/bin/python3 ~/IronGang/vo_fetch.py --dry-run`
   It should print nothing, or "WOULD DOWNLOAD" lines. "folder not found" means your Dropbox isn't at
   `~/Dropbox` or `~/Library/CloudStorage/Dropbox`: save the path once with
   `echo '{"dropbox": "/path/to/Dropbox/Iron Gang Content Engine"}' > ~/.irongang-vo-fetch.json`
4. Make it run on its own:
   `sed "s#__HOME__#$HOME#g" ~/Downloads/com.irongang.vofetch.plist > ~/Library/LaunchAgents/com.irongang.vofetch.plist`
   `launchctl load ~/Library/LaunchAgents/com.irongang.vofetch.plist`
5. If macOS asks whether python3 may access files in Dropbox, click Allow.

Log: `~/Library/Logs/irongang-vofetch.log`. Every run writes a CHECK line (which folder, how many link
files), then OK, FAIL or SKIP per video. No new CHECK line in the last 15 minutes while the Mac was awake
means the helper isn't running.

Update the helper: download the new `vo_fetch.py` and copy it over the old one with step 2. The
scheduled job picks it up on its next run.

## If the log says "can't read"

macOS lets Terminal read your Dropbox folder but blocks background jobs from it until you allow them.
Running the helper by hand in Terminal works; the scheduled run doesn't. To allow it:

1. System Settings > Privacy & Security > Full Disk Access.
2. Click +, press Cmd+Shift+G, type `/usr/bin/python3`, press Return, click Open, and turn it on.
3. Run the job once: `launchctl start com.irongang.vofetch`, then check the log for a CHECK line.

This gives every python3 script you run full disk access, not just this one. If the log still says
"can't read", the Python that `/usr/bin/python3` hands off to needs the same switch: repeat step 2 with
the path this prints:
`/usr/bin/python3 -c "import sys; print(sys.base_prefix + '/Resources/Python.app')"`
Stop it: `launchctl unload ~/Library/LaunchAgents/com.irongang.vofetch.plist`

## If the log says "Resource deadlock avoided" or WAIT

Dropbox keeps new files "online only" on your Mac until something opens them, and macOS won't let a
background job make Dropbox download them. Fix it once (found 12/16/2026):

1. In Finder, open your Dropbox folder, then `Iron Gang Content Engine`.
2. Right-click `7 Voiceovers` and choose Make available offline. Wait for the green checkmark.
3. Run the job once: `launchctl start com.irongang.vofetch`, then check the log for OK lines.

## Changing a voiceover

Edit the script in `Dropbox/Iron Gang Content Engine/6 Voiceover Scripts/<Clip ID>.txt` before the
Wednesday run makes the audio. If you edit it after Wednesday, the Sunday run sees the script is newer
than the audio, edits that video without a voiceover, and tells you.

## Retired

`voiceover_watch.py` and `com.irongang.voiceover.plist` are the old VoiceStudio helper (retired 12/8/2026,
no VoiceStudio). Kept for reference only; don't install them.
