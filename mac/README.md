# Voiceovers on your Mac (RETIRED 12/8/2026)

Josh no longer has VoiceStudio. The Sunday run now makes voiceovers with the Artlist clone "Josh v2"
(rules/voiceover.md). This folder is kept for reference only.

The content runs write a narration script for each B-roll video into Dropbox. A small helper on
your Mac sends each script to VoiceStudio in your cloned voice and puts the audio back in Dropbox.
The next run mixes it into the video. You hear every voiceover before it posts, because feed videos
stay Postiz drafts until you approve them.

Needs: an Apple Silicon Mac (M1 or newer), Dropbox syncing to `~/Dropbox`, the VoiceStudio app.

## One-time setup (about 20 minutes)

1. Install VoiceStudio: `curl -fsSL https://voicestudio.sh/install | sh`
2. Open it, go to **Voice cloning**, and add your voice: 20 to 30 seconds of you talking normally,
   in a quiet room, phone or mic about a foot away. Generate a test line and listen.
3. Find your voice's id (VoiceStudio must be open):
   `curl -s http://127.0.0.1:3900/v1/audio/voices`
   Copy the `voice_id` of your cloned voice. (VoiceStudio 0.5.9 and newer also answer at
   `/elevenlabs/v1/voices`; the helper works with either version.)
4. Save the settings file (replace YOUR_VOICE_ID):
   `echo '{"voice_id": "YOUR_VOICE_ID"}' > ~/.irongang-voiceover.json`
   If your Dropbox folder isn't `~/Dropbox`, add `"dropbox": "/path/to/Dropbox/Iron Gang Content Engine"`.
5. Copy the helper and test it:
   `mkdir -p ~/IronGang && cp voiceover_watch.py ~/IronGang/`
   `python3 ~/IronGang/voiceover_watch.py --dry-run`
6. Make it run on its own (every 10 minutes, and whenever a new script lands):
   `sed "s#__HOME__#$HOME#g" com.irongang.voiceover.plist > ~/Library/LaunchAgents/com.irongang.voiceover.plist`
   `launchctl load ~/Library/LaunchAgents/com.irongang.voiceover.plist`

Log: `~/Library/Logs/irongang-voiceover.log`. Stop it:
`launchctl unload ~/Library/LaunchAgents/com.irongang.voiceover.plist`

## What has to be true for it to work

- The Mac is on and awake, VoiceStudio is open, and Dropbox is syncing. Scripts are written on
  Wednesday for the next week, so there are several days for this to happen.
- If a voiceover isn't back in time, the Sunday run drafts that video without one and tells you.

## Changing a voiceover

Edit the script in `Dropbox/Iron Gang Content Engine/6 Voiceover Scripts/<Clip ID>.txt` and save.
The helper re-voices any script newer than its audio. Lines starting with `#` are notes and aren't read.
