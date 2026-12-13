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

Log: `~/Library/Logs/irongang-vofetch.log` (OK, FAIL or SKIP per video).
Stop it: `launchctl unload ~/Library/LaunchAgents/com.irongang.vofetch.plist`

## Changing a voiceover

Edit the script in `Dropbox/Iron Gang Content Engine/6 Voiceover Scripts/<Clip ID>.txt` before the
Wednesday run makes the audio. If you edit it after Wednesday, the Sunday run sees the script is newer
than the audio, edits that video without a voiceover, and tells you.

## Retired

`voiceover_watch.py` and `com.irongang.voiceover.plist` are the old VoiceStudio helper (retired 12/8/2026,
no VoiceStudio). Kept for reference only; don't install them.
