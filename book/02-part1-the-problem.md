# Part One — The Problem of the Near Layer

## 1. The Sprite Nobody Designed

A parallax scene is a stack of planes at different depths, scrolling at different rates. The math is trivial: a layer with scroll factor *s* moves *s* pixels for every one pixel the camera moves. *s* < 1 is far away. *s* = 1 is the gameplay plane. *s* > 1 is in front of the player.

Most of the stack is well understood.

| Position | Scroll factor | Convention |
|---|---|---|
| Far sky / atmosphere | 0.05 – 0.2 | Flat color or gradient, no detail |
| Far background | 0.2 – 0.4 | Silhouettes, low contrast |
| Mid background | 0.4 – 0.7 | Muted detail, atmospheric haze |
| Near background | 0.7 – 0.95 | Near-full contrast, most detail |
| Gameplay plane | 1.0 | Actors, terrain, collision |
| **Near foreground** | **1.0 – 1.5** | **← undefined territory** |
| **Whip / overlay** | **1.5+** | **← undefined territory** |

Look at that bottom band. Every other row has a tradition behind it — atmospheric perspective, silhouette value scales, haze curves. The near foreground has a number and nothing else.

This is why foreground layers fail in almost the same way everywhere. The artist, asked for a foreground sprite, does the only thing the medium has taught them: they draw a background and put it in front. More detail. More color. More shape. Because in every other layer of the stack, more is more.

**In the near layer, more is less.**

The near layer inverts the rules of every other layer. That inversion is the whole subject of this book.

## 2. The Airwindows Principle

**C.J.** — Here's the thing about audio processing that nobody tells you. When you build a reverb, you have two dials: one for how much reverb, one for how much of the reverb you let the listener notice. The second dial is the real one. A great room is a room you don't think about. You just hear the singer and somehow they sound like they're standing somewhere.

The same is true of visual composition. When a scene works, you don't see the layers. You see distance. You see that the tree is close and the mountain is far and the knight is in the middle where you need him. You never think about the tree. The moment you think "that's a nice tree sprite" the illusion has broken and something else has taken its place — you are now looking at a picture of a scene instead of being inside one.

So the design target is not "good sprite." The design target is "sprite that has already been forgotten by the time the player looks at it."

This is a strange target because you cannot test for it directly. You cannot look at a sprite and ask "is this forgettable?" You have to test the scene and ask whether the sprite has disappeared into it.

**L.S.** — In engine terms: the near layer passes when removing it makes the scene feel *shallower*, and fails when removing it makes the scene feel *clearer*. That's a measurable thing. We build it into the validator.

## 3. What the Near Layer Costs

Before the laws, the cost. Every foreground sprite spends three currencies and there is no free lunch in any of them.

**Currency one: read space.** The near layer occludes. Every opaque pixel in the near layer is a pixel of gameplay the player cannot see. This is not a small cost. In a side-scroller the action corridor is where the player's attention is anchored, and the near layer's job is to be *next to it*, not over it.

**Currency two: contrast budget.** A scene has a finite amount of contrast it can spend before it becomes noise. The near layer, being closest, naturally wants the most contrast. Spending it there means spending it nowhere else. If the foreground is the darkest, sharpest thing on screen, the eye goes to the foreground — and the foreground is not the game.

**Currency three: attention.** The eye is drawn to motion, contrast, and edges. The near layer has all three, magnified by its scroll speed. Every foreground element is a small bid for the player's focus. Three bids is a crowd. One bid is a frame.

**C.J.** — This is the part I want tattooed on every art director. You are not adding a tree. You are spending attention and you are buying depth. If the trade isn't favourable, don't make the trade. A forest scene with no foreground at all is better than a forest scene with a foreground that eats the knight.
