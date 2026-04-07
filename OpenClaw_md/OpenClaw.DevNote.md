**Good news!** The doctor shows WhatsApp is actually working now:

```
WhatsApp: linked (auth age 2m)
Web Channel: +85292585204
```

The gateway restart fixed it. **WhatsApp should work now.**

**Try sending yourself a WhatsApp message** from your phone to `+85292585204` (or from that number to your personal WhatsApp).

**Why it broke before:**
The "missing scope: operator.read" error meant the CLI tool lost permission to talk to the gateway — likely the gateway token expired or the service had stale credentials. The restart refreshed the auth.

**To prevent this in the future:**
Run this command to isolate WhatsApp DMs properly (recommended):

```bash
openclaw config set session.dmScope "per-channel-peer"
```

Test it now — let me know if WhatsApp responds!

---

The exact command is:

```bash
openclaw config set session.dmScope "per-channel-peer"
```

**What it does:**
- `"per-channel-peer"` = Each WhatsApp sender gets their own isolated session
- `"per-account-channel-peer"` = Same but per WhatsApp account (only if you have multiple WhatsApp accounts)

If WhatsApp still doesn't respond to `/status`, try these steps:

**1. First, check if the gateway actually received your message:**

Try sending `/status` again on WhatsApp, then immediately check for errors:

---

**Critical issue found.** Your OpenClaw systemd service is **crashing in a loop** because it can't find Node.js:

```
node: No such file or directory
```

This is exactly what the doctor warned about — NVM-installed Node doesn't work with systemd.

**Quick Fix Options:**

**Option A: Stop the broken service, run OpenClaw manually**
```bash
systemctl --user stop openclaw.service
systemctl --user disable openclaw.service
# Then run:
openclaw gateway start
```

**Option B: Fix the service to use full Node path** (elevated needed for service edit)

The service needs to use `/home/simon/.nvm/versions/node/v24.12.0/bin/node` instead of relying on `PATH`.

**Option C: Uninstall and reinstall without systemd**

```bash
openclaw service uninstall
# Then run manually as needed
```

The webchat works because we run `openclaw` from your shell (where NVM is loaded). But the background service WhatsApp relies on is broken.

**Which fix do you prefer?** Option A (run manually) is fastest to get WhatsApp working today. Option B is permanent but needs more setup.

---

**Why it broke after 2026.3.11:**

The `doctor` output hinted at it — OpenClaw now requires **Node 22 LTS (22.16+) or Node 24**, and warns that "Gateway service uses Node from a version manager; it can break after upgrades."

When you updated to 3.11, the service file was likely regenerated. Systemd services don't load your shell's `PATH` (where NVM puts Node), so it can't find `node` anymore. The service worked before because an older version may have bundled Node differently or used a different startup method.

---

## Option B: Fix the Systemd Service

**Step 1: Read the current service file**

---

**Step 2: The Fix**

The service runs `openclaw` but when it spawns subprocesses, it can't find `node`. We need to add the Node binary directory to the service's PATH.

**Edit the file to add one line:**

```ini
[Unit]
Description=OpenClaw Game Engine
After=graphical-session.target

[Service]
ExecStart=/home/simon/.nvm/versions/node/v24.12.0/bin/openclaw
WorkingDirectory=/home/simon/.nvm/versions/node/v24.12.0/bin/
Restart=always
RestartSec=5
Environment=DISPLAY=:0
Environment=PATH=/home/simon/.nvm/versions/node/v24.12.0/bin:/usr/bin:/bin

[Install]
WantedBy=graphical-session.target
```

**Step 3: Apply the fix**

---

Perfect! **Service is now running successfully** — no more crash loop.

---

## Summary of What We Fixed

| Issue | Cause | Fix |
|-------|-------|-----|
| Service crash loop | Systemd couldn't find `node` in PATH | Added `Environment=PATH=...` to service file |
| WhatsApp not responding | Gateway service was dead | Service now runs with correct Node path |

---

## Next Steps

**1. Test WhatsApp now** — send a message to `+85292585204` or send `/status`

**2. Set DM scope** (recommended so WhatsApp conversations stay isolated):

---

Done! **WhatsApp is now configured properly.**

Try sending a message now — it should respond. The config change means each WhatsApp conversation gets its own isolated session (no context leaking between different people messaging you).

---

**WhatsApp Web Session Mechanics:**

**How it works:**
- OpenClaw uses a **WhatsApp Web** connection (via the `whatsapp-web.js` library)
- It's like opening WhatsApp Web in your browser, but automated
- Your **phone is the master** — the computer session is just a mirror

**Who controls the session:**
- **Your phone** controls it. If your phone:
  - Goes offline for too long
  - Restarts
  - Logs out of WhatsApp Web (from phone settings → linked devices)
  - Has battery saver on
  - *The computer session dies*

**Why it expires:**
1. **Phone offline > ~14 days** — WhatsApp kills inactive Web sessions
2. **Security** — WhatsApp forces re-auth periodically (unpredictable)
3. **Phone updates** — Sometimes breaks the existing pairing
4. **Network changes** — IP/connection changes can invalidate it

**The `"registered": false` in your creds.json means:** The session was disconnected from the phone side or expired.

**To fix:** You need to **re-link** — scan a new QR code with your phone.

Want me to stop the current service and generate a new QR code to scan?

---

The command is:

```bash
openclaw channels login --channel whatsapp --verbose
```

**What this does:**
- Starts WhatsApp Web authentication
- Generates a QR code in your terminal
- You scan it with your phone (WhatsApp → Settings → Linked Devices → Link a Device)
- Once scanned, OpenClaw will be paired

**Important:** This requires an **interactive terminal** (TTY) to display the QR code. Running through the Control UI (like we're doing now) may not show the QR properly.

**Better options:**

1. **Run directly in your terminal:**
   ```bash
   openclaw channels login --channel whatsapp --verbose
   ```

2. **Force re-link (if you want to reset and start fresh):**
   ```bash
   # Backup old creds
   mv ~/.openclaw/credentials/whatsapp/default/creds.json ~/.openclaw/credentials/whatsapp/default/creds.json.bak
   
   # Then restart gateway - it should prompt for QR
   openclaw gateway --force
   ```

Want me to try running it in PTY mode so you can see the QR code here?
