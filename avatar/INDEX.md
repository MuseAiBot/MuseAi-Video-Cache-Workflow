# Avatar Index

- Locked: avatar loop and cutout, 300px tall at 1080p, fake-flip sway.
- Builder: `tools/avatar_loop.py`, tested alpha loop output, 300px tall, 4 seconds, 30fps.
- Missing blocker: exact avatar cutout source from Git-FED. Deleted in full delete.
- Never regenerate a substitute. Never use Muse avatar art as video avatar.
- When Git-FED uploads cutout: save here as `avatar/avatar-cutout.png`, build `avatar/avatar-loop.mov`, index bytes and SHA-256 here, update preset.
- Placement: bottom-right main, no background, big, no stretch. Summary bottom-left if used.
