# Preface: Two Kinds of Invisible

**L.S.** — When we shipped the seven-layer framework in ParallaxForge V2, the backgrounds worked. The midground worked. The terrain generator worked. Then we added foreground images and the whole thing fell apart in a way that took me a week to name.

The scenes got worse when we added more art. Not uglier — worse. Harder to read. The knight disappeared behind a bush. The procedural castle became a dark smear. Players stopped seeing depth and started seeing stickers. We had built a camera and then glued cardboard to the lens.

The problem was not the sprites. The problem was that nobody had written down what a foreground sprite is. Background layers have conventions inherited from a hundred years of animation. The near layer has none. It is the last undocumented position in the stack, and because it is undocumented, every artist re-invents it badly.

**C.J.** — I spent thirty years building audio processors where the interface is deliberately almost nothing. No meters, no graphs, no glowing knobs. You put the thing on a track and you listen, and if it sounds worse you take it off. The whole design philosophy reduces to one sentence: *the tool must be able to leave.*

That sentence is the entire reason I'm in this book. A foreground sprite is a tool. It sits on top of your scene the way a compressor sits on top of a vocal. If the listener notices it working, it has failed. If the viewer notices the sprite as a sprite, it has failed. Depth is not something you add. Depth is what remains when every layer does its job and then gets out of the way.

**L.S.** — So this is a book of laws and a book of types. The laws say what the near layer is for. The types say what it looks like when it's doing that job. And because we built ParallaxForge to be driven by Claude Code, every law and every type is written to be machine-readable — a spec an agent can hold in context, check against, and reject work that violates.

It is a short book. The subject doesn't deserve a long one.
