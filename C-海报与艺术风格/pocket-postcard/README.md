# Pocket Postcard

**English** · [简体中文](./README.zh-CN.md)

A Codex skill for turning a photo, theme, sentence, mood, place, or content brief into a quiet vintage handwritten postcard — a cropped photo on one side, a handwritten note on the other, a round postmark, a place and weather, and aged paper that looks like it has traveled the postal route. Preserves the original photo subject whenever a photo is given.

The callable skill name is `pocket-postcard-v0-1`.

## Visual Direction

The skill compiles each request into a mailed postcard with:

- a landscape 3:2 or portrait 2:3 cardstock canvas
- one cropped photo region (about 40%–55%) and one handwriting region
- handwritten (never printed) short note in ballpoint / fountain-pen / typewriter style
- one round date postmark in a single high-chroma postal hue (red / blue / green)
- a place name and weather shorthand
- matte aged cardstock with soft wear and a faint postal crease
- a quiet travel / missing-you / daily-joy / seasonal-greeting / farewell mood

It avoids commercial ad postcards, glossy prints, UI e-cards, 3D, neon, cartoon, long clean printed text, and any treatment that erases or replaces the original photo subject.

## Examples

| Kyoto Rain | Qingdao Sea | Library Girl |
|---|---|---|
| ![](./examples/kyoto-rain.png) | ![](./examples/qingdao-sea.png) | ![](./examples/library-girl.png) |

| Winter Miss | City Walk | Daily Joy |
|---|---|---|
| ![](./examples/winter-miss.png) | ![](./examples/city-walk.png) | ![](./examples/daily-joy.png) |

## Installation

Clone the repository directly into the Codex skills directory:

```
git clone https://github.com/kaijie-czyh/pocket-postcard-skill.git \
 ~/.codex/skills/pocket-postcard-v0-1
```

Restart Codex if the skill does not appear immediately. The skill is plain instructions (`SKILL.md`) and works with any agent that supports the Codex skill format and image generation.

## Usage

Invoke the skill by name and provide a photo, theme, place, or brief:

```
用 $pocket-postcard-v0-1 把这张照片做成从京都寄出的明信片
```
```
用 $pocket-postcard-v0-1 做一张雨夜思念的明信片，地点上海
```
```
用 $pocket-postcard-v0-1 把这篇文章的标题寄成一张明信片
```

## Output

For every generation request, the skill returns:

1. the generated raster postcard image
2. the final image-generation prompt
3. the selected variation recipe and a short interpretation note

The workflow uses Standard Mode and generates the image by default. It only stops at prompt-only output when the user explicitly asks for that.

## Subject Preservation

When a photo is given and the host supports image-to-image / subject reference, the skill prefers it to keep the original subject (person, object, scene) recognizable. When only text-to-image is available, the prompt describes the subject in detail so the model keeps it faithful.

## Repository Structure

- `SKILL.md`: the complete skill instructions
- `README.md` / `README.zh-CN.md`: public overview and installation
- `LICENSE`: MIT license
- `examples/`: selected generated postcards
- `tools/test_minimax.py`: optional runner to test compiled prompts against the MiniMax image-01 API (not required to use the skill)

## License

MIT. See `LICENSE`.
