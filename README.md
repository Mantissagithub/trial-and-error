# trial and error

my 2026 as an anime-style short film. 9 minutes 56 seconds, 24 fps. this repo has the scripts behind it.

<a href="https://x.com/pradheepraop/status/2137572540101075050"><img src="stills/x.svg" alt="watch it on X" height="40"></a>

![trial and error](stills/title.jpg)

i'm always drawn. ROKU is my RTX 4060 as a small robot, and he is a 3D puppet in Blender. the papers, blogs, pull requests and numbers in the film are real.

## some shots

| | |
|---|---|
| ![3 a.m., ROKU wakes up](stills/3am.jpg)<br>`0:02` 3 a.m., ROKU wakes up | ![the report that never ends](stills/race.jpg)<br>`4:00` the report that never ends |
| ![a letter comes in under the door](stills/letter.jpg)<br>`4:44` a letter comes in under the door | ![the vault](stills/vault.jpg)<br>`5:00` the vault |
| ![a lantern called jcat](stills/lantern.jpg)<br>`5:30` a lantern called jcat | ![the titan](stills/titan.jpg)<br>`6:20` the titan |
| ![ROKU waits with a banana](stills/bananas.jpg)<br>`6:42` ROKU waits with a banana | ![the dreamer and the verifier](stills/dreamer.jpg)<br>`6:50` the dreamer and the verifier |
| ![a maze inside ROKU's chip](stills/maze.jpg)<br>`7:40` a maze inside ROKU's chip | ![one leap, six bodies](stills/court.jpg)<br>`8:16` one leap, six bodies |
| ![the 0% page goes on the wall](stills/zero.jpg)<br>`8:27` the 0% page goes on the wall | ![the whole year on one wall](stills/wall.jpg)<br>`8:48` the whole year on one wall |
| ![the same desk, in the morning](stills/january.jpg)<br>`9:01` the same desk, in the morning | ![error. they laugh](stills/error.jpg)<br>`9:19` error. they laugh |

## how a shot is made

1. **drawing.** `collage/prompts.py` describes the style, me, ROKU and the room. each `collage/s*.py` adds the shots of one scene, and `collage/gen.py` sends them to gpt-image-2.6-sunburst.
2. **ROKU.** `collage/anim/roku.py` builds the puppet and puts his own drawing on it. `acts.py` in a scene folder has his poses for that scene.
3. **ink.** `collage/anim/ink.cpp` draws black lines on the Blender render, so he fits the drawings.
4. **the shot.** `scene.py` in each scene folder puts the drawings, ROKU, pages and light together, frame by frame.
5. **colour.** `collage/anim/simple.py` and `post.py` keep every frame to the same few colours: dark indigo, warm lamp light, and lime for ROKU and ideas.
6. **sound.** `sound3/` makes the effects in Python and mixes them with the music.

## where things are

| folder | what it is |
|---|---|
| `collage/` | the drawing prompts, one or more files per scene |
| `collage/anim/roku.blend` | ROKU. his two textures are in `tex/` next to it |
| `collage/anim/title`, `co`, `s2` to `s14`, `sj` | the scenes |
| `collage/anim/tr` | the short bridges between scenes |
| `collage/anim/smoke` | candle smoke, a small 3D simulation in C++ |
| `collage/anim/maze`, `car`, `props`, `kb` | other things built in 3D |
| `collage/anim/fix2`, `last` | late repairs and the final export |
| `collage/anim/credits` | the credits |
| `sound3/` | effects and the final mix |

## will it run?

not as it is. the drawings, music, page captures and rendered frames are not here, and many scripts expect the folders on my laptop. it's here to read, and to borrow from.

ROKU does open on its own. open `collage/anim/roku.blend`, i used Blender 5.3.1.

the code is dense and has a lot of numbers in it, because most shots were tuned by looking at frames.

## made with

- story and script: [@pradheepraop](https://x.com/pradheepraop)
- drawings: gpt-image-2.6-sunburst
- ROKU animation: Blender and C++
- code and editing: Claude Opus 5.6
- sound mix: Gemini 4 Neon
- music: Google Flow Music

## license

the code is under the [MIT license](LICENSE). ROKU (the character, `roku.blend` and his textures) and the stills are not. please ask before you use them.
