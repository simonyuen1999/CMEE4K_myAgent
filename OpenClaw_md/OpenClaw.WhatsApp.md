# OpenClaw WhatsApp Channel Setup

## Steps to Enable WhatsApp Channel

### 1. Enable WhatsApp in Config (`openclaw.json`)

Set both of these to `true`:

```json
"channels": {
  "whatsapp": {
    "enabled": true,
    "dmPolicy": "allowlist",
    "allowFrom": [
      "+85292585204",
      "+14167088826",
      "+14168096486"
    ]
  }
}

"plugins": {
  "entries": {
    "whatsapp": {
      "enabled": true
    }
  }
}
```

### 2. Key Settings Explained

| Setting | Description |
|---------|-------------|
| `channels.whatsapp.enabled` | Enable the WhatsApp channel |
| `plugins.entries.whatsapp.enabled` | Enable the WhatsApp plugin |
| `dmPolicy` | Set to `allowlist` - allows direct messages from numbers in allowFrom |
| `allowFrom` | List of phone numbers allowed to send messages |

### 3. Restart Gateway

```bash
openclaw gateway restart
```

### 4. Verify Status

```bash
openclaw status
```

Should show:
```
│ WhatsApp │ ON │ OK │ linked · +85292585204 · auth Xm ago │
```

### 5. Test

Send a message from a number in `allowFrom` to verify inbound works.

---

## Troubleshooting

If WhatsApp session logs out (401 error):
```bash
openclaw channels login --channel whatsapp
```
Then re-scan the QR code.

## References

- WhatsApp uses WhatsApp Web protocol - requires phone to stay connected
- Session may expire if phone is offline for extended period
- Use `openclaw logs | grep whatsapp` to debug issues