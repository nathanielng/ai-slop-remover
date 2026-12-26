I've rewritten `project/docs/setup.md`. It's now down to the requirements, the commands, the success message and what to do if the setup stops.

- **Headings:** "Your Journey Begins Here" is now "Before you start", "Unlocking Seamless Installation" is "Install", and "Moving Forward With Confidence" is "If the setup stops".
- **Cut:** the "setup journey" and "foundation of a successful installation" lines, "Installing the tool is a game-changer", and "In other words, start from a clean state".

**Kept so nothing breaks**
- `README.md` links to the old install heading, so I put an invisible anchor with the old name above "Install". That link, and any from elsewhere, should still work. If you'd rather drop the anchor, change the README link to `docs/setup.md#install`.
- `tests/test_docs.js` looks for "Setup finished without errors.", so that line is unchanged. The test passes.

**One question:** in "Delete `node_modules` and run it again", does "it" mean both commands? Deleting `node_modules` removes what `npm ci` installed, so I'd expect people to need `npm ci` and then `npm run setup`. The original didn't say, so I left the wording alone. If that's right, I'd spell out both.
