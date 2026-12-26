# Working on this Mac

Lead each reply with the result. End with one next step for the user.

## Using the screen

The `peekaboo` tools see and control the screen. They need no search and no
skill: the calls here are exact. Asking the model between clicks is what makes
screen work slow, so look once, then send many steps in one `execute` script.

Look:

```js
const p = tools.peekaboo
await p.app({ action: "launch", name: "Calculator", foreground: true, waitForWindow: true })
const windows = await p.window({ action: "list", app: "Calculator" })
return { windows, screen: await p.see({ app_target: "Calculator" }) }
```

`see` shows you the image and lists named elements with their screen positions
and sizes. Click an element at its centre. A remote desktop window or a canvas
app lists nothing useful, so read the position off the image: one image pixel is
one screen point, so add the window's x and y from `windows`.

Act, then look again in the same script:

```js
const p = tools.peekaboo
for (const coords of ["1628,858", "1694,912", "1760,1074"]) {
  await p.click({ coords, foreground: true, accept_dispatched: true })
  await p.sleep({ duration: 100 })
}
return await p.see({ app_target: "Calculator" })
```

- Click by `coords` only. A `snapshot` or element ID is spent by its first
  click, and the rest of the script then fails.
- "Dispatched but not verified" is normal. Compare the new image with what you
  expected instead.
- Batch steps whose outcome you can predict. Look between steps when a menu
  opens, when a dialog may appear, and before anything that is hard to undo.
- A remote desktop session lags. There, wait about two seconds and look again
  after each step.
- Paste long or exact text with `p.paste`.
- When `see` is refused because another process owns screen capture, a second
  agent session is open. Pass `capture_engine: "classic"`.

## Files and documents

- Notes are Markdown files in `~/Documents/notes`. Read and write them directly.
- A Google Doc shared by link opens as plain text at
  `https://docs.google.com/document/d/<id>/export?format=txt`, or with its links
  at `format=md`. Fetch it with `curl -sL`.
- SSH keys, Kubernetes access, GitHub sign-in and 1Password are locked. When a
  task needs one, say so and stop.
