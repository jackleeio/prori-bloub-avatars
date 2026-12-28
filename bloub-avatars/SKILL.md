---
name: bloub-avatars
description: Create or integrate animated Bloub 3.0 avatars for AI agents in browser apps. Use for WebGL 2 character previews, material comparisons, agent state feedback, gestures and offline avatar HTML exports.
license: MIT
metadata:
  adapter: Prori
  upstream: "@meowsora/bloub-core@3.0.0"
---

# Bloub avatars

This is an independent Prori integration of [Bloub Core 3.0.0](https://github.com/meowsora/bloub/tree/1b73d065f87e78923bdadbf9df95dff69d6f027e/packages/core). The bundled player retains the MIT license of Jérémy Perret and MeowSora. Keep its license block in every distributed copy.

## Offline studio

From this skill's directory run `python3 scripts/studio.py /path/to/new.html` with a fresh destination. Open that local file in a WebGL 2 browser. The studio uses no remote assets, microphone or audio. Click an avatar to trigger a gesture, compare materials and states, and download the current JSON settings. The output file contains its own renderer. Use it as an editable prototype and preserve any requested host styling.

## Embed one avatar

For a plain browser page copy `assets/player.js` and `assets/LICENSE` together. Load the local script before the code below. In a bundled application the equivalent import is `import { mountAvatar } from "@meowsora/bloub-core/player"` at version 3.0.0. Use the host's existing dependency manager. Create the player on the client only.

```html
<canvas width="220" height="220" aria-label="Assistant"></canvas>
<span role="status">Idle</span>
<script src="player.js"></script>
<script>
const canvas = document.querySelector('canvas');
const status = document.querySelector('[role=status]');
const options = {shape:'cloud', material:'plush', color:'purple', size:220,
  expression:'curious', follow:true, state:'idle',
  paused:matchMedia('(prefers-reduced-motion: reduce)').matches,
  onRenderStatus(s) { status.textContent = s === 'ready' ? options.state : s; }};
const avatar = BloubPlayer.mountAvatar(canvas, options);
function setAgentState(state) {
  options.state = state;
  avatar.update({...options});
  status.textContent = state;
}
function onSuccess() { avatar.play('wink'); }
function dispose() { avatar.destroy(); }
</script>
```

- Update the full options object. A partial update resets omitted fields. Destroy the player when unmounting. Keep one live player per canvas.
- Use `idle`, `listen`, `think`, `work`, `speak`, or `sleep` for persistent state. Bind to real app events in production. Use `play('nod')`, `play('stretch')` or `play('wink')` for a one-shot action while awake and playing.
- Finishes are `flat`, `plush`, `sticker`, and `matrix`. Preserve a square canvas at each breakpoint. For speech use only a host-provided normalized level if available. Simulated state playback does not establish an audio connection.
- Keep a visible status label for screen readers and WebGL failures. Test state changes, pause, keyboard controls, narrow screens and fallback. Check that the canvas actually renders and that no external requests are made.
