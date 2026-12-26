I've edited `project/docs/setup.md`. It is much shorter now, but every requirement, command and figure is still there.

- **Cut:** the "setup journey" opening, "the foundation of a successful installation", "game-changer", and "In other words, start from a clean state", which repeated the step before it.
- **Renamed two headings:** "Your Journey Begins Here" is now "Before you start", and "Moving Forward With Confidence" is now "If the setup stops". Nothing in this project links to them, but a link from another site would stop jumping to the section.
- **Kept on purpose:** "Unlocking Seamless Installation" still reads like an advert, but `README.md` links to it. If you want it changed to "Install", the link needs to change in the same edit. I also kept "Setup finished without errors." word for word, because `tests/test_docs.js` looks for it.

**One question:** in "Delete `node_modules` and run it again", does "it" mean only `npm run setup`, or `npm ci` as well? The page doesn't say, and someone whose setup has just failed needs to know. I left the sentence as it was.
