# Dependency and workflow review

Base: v1.21.2, commit 9bf57a082c829419299952aff06cb135ef378e79.
No change to the runtime dependency pin, test workflow, installation mechanism,
Framework v0.6.0 commit 9793445a00764c4465a6292a928f50d29a71731b or
GitHub Actions permissions. The existing validator reads one explicitly named
JSON input and its packaged schema; no references are dereferenced. No
discovery, network, process execution or writer is introduced in that route.
The old JSON profile branches and specialist placeholder remain distinct.
A plan using the new version requires an updated validator. Preserve such
plans if reverting to an earlier installation; never auto-convert decisions.
