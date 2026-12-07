---
name: pocket-postcard-v0-1
description: Generate Pocket Postcard v0.1 — turn a photo, theme, sentence, mood, place, or content brief into a vintage handwritten postcard with a cropped photo, handwritten note, round postmark, place and weather, and aged paper texture, plus the matching generated raster image. Use when the user wants to mail a moment, keep a travel or daily memory as a postcard, or send a quiet greeting that preserves the original photo subject.
---
# Pocket Postcard v0.1

Turn the user's content into both:
1. a final image-generation prompt, and
2. a generated raster postcard image made from that prompt.

The soul of a postcard is the gesture of **mailing** — a photo cropped on one side, a handwritten line on the other, a round postmark, a place name, weather, and paper that looks like it has traveled the postal route. Preserve the original photo subject whenever a photo is given.

## Mode Policy

Use **Standard Mode** for all generation. Use the Standard Mode Prompt Compiler below to convert the user's content into a compact, imageable, high-fidelity prompt. If the user asks for higher quality, strengthen the prompt using the rules below.

## Subject Preservation

When the user provides a photo:
- If the host supports image-to-image / subject reference, **prefer it** to preserve the original subject (person, object, scene) faithfully.
- If only text-to-image is available, describe the photo's main subject, composition, colors, and lighting in detail inside the prompt, and instruct the model to keep the subject recognizable.
- Never let postcard styling erase or replace the photo's key subject. The postcard decorates the moment; it does not invent a new one.

When no photo is given, generate the scene from the theme/mood/place directly.

### Image-to-Image Prompt Compilation (subject reference)

When using subject reference (image-to-image), long complex prompts pull the model away from the face and cause distortion. Compile the prompt differently from pure text-to-image:

- **Simplify radically.** Drop the long avoid-list and over-detailed decoration. Keep only: postcard frame, the photo region with the subject, one postmark, one short handwriting line, paper tone. Cut everything else.
- **State subject fidelity first and explicitly.** Open the prompt with `preserve the original subject's face and appearance, sharp undistorted facial features, faithful identity` before any styling words.
- **Fewer, larger elements.** One postmark, one note. Do not pile many small marks that compete with the face.
- **Disable prompt auto-optimization if the host allows it**, so the model follows the fidelity instructions verbatim instead of rewriting them.
- **Generate multiple (n=3-4) and pick the one with the most faithful, undistorted face.**
- **If the face still distorts:** enlarge the photo region to 50%-60%, move handwriting away from the face, or drop the handwriting text entirely and keep only the postmark. Simplify until the face is stable.

## Standard Mode Prompt Compiler

Default generation should compile only the parts that become pixels in the final image prompt.

### Visual Rule Groups (used as prompt material)

- **风格总述:** vintage handwritten postcard mailed from somewhere; cropped photo on one side, handwritten note on the other; round postmark, place and weather; aged cardstock; a quiet travel/memory/greeting mood. Avoids commercial ad postcards, glossy prints, UI cards, 3D, neon.
- **核心视觉规则:** concrete renderable rules for canvas ratio, photo region, handwriting region, postal marks, paper texture, color, mood.
- **稳定共性:** non-negotiable — postcard ratio (landscape 3:2 or portrait 2:3); one photo region + one handwriting region; a round date postmark visible at thumbnail size; handwritten (not printed) note text; aged cardstock with soft wear and a postal crease.
- **可替换变量:** layout, stamp style, handwriting font, paper tone, mood, accent postmark color.
- **反向约束:** used as negative prompt material.
- **Prompt 结构模板:** use its field order, not its sample wording.

Do not use as default prompt material:
- source path, sample count, README/metadata notes, or analysis scope
- long explanatory prose about why the style works
- sample-specific signatures, dates, captions, objects, or text
- example prompts as text to imitate line by line
- checklist phrasing unless it becomes a concrete visual constraint

### First-Principles Prompt Fields

Every Standard Mode prompt must answer these rendering questions in this order:

1. **Canvas:** postcard frame and base surface.
   - landscape 3:2 or portrait 2:3 postcard; full-frame aged cardstock; no border mockup, no UI.
2. **Photo Region:** how the photo sits on the card.
   - one photo cropped to about 40%-55% of the card; placed left (landscape) or top (portrait); slightly tilted or taped with washi tape; preserve original subject; soft matte print, mild color fade, no glossy reflection.
3. **Handwriting Region:** the written side.
   - one short handwritten note in ballpoint/fountain-pen/typewriter style; 1-3 lines; semi-legible; can press against the photo edge or drift; optional tiny date/place/weather line; handwritten, never clean printed type.
4. **Postal Marks:** postmark, stamp, place.
   - one round date postmark inked in postal red/blue/green; optional small postage stamp block; a place name line; weather shorthand; postmark must read at thumbnail size but not dominate.
5. **Paper Texture:** what makes it feel mailed.
   - matte absorbent cardstock; soft corner wear; one faint postal crease; faint finger smudge or postmark ink bleed; no hard shadow, no 3D depth.
6. **Color Logic:** restrained accent.
   - photo keeps its original colors; cardstock is warm-white / kraft-brown / airmail-blue-edge / aged-letter; the postmark (and optional stamp) is the one high-chroma anchor — postal red, postal blue, or postal green. One accent hue per card.
7. **Emotional Temperature:** what the viewer feels before reading the note.
   - mailed-from-somewhere, travel, missing-you, daily small joy, seasonal greeting, farewell, seaside, winter-night, city-walk. Quiet, nostalgic, diary-like.
8. **Hard Avoids:** what must not appear.
   - commercial ad postcard, logo/brand/CTA, glossy mockup, clean UI card, 3D render, cinematic lighting, neon, cartoon, cute kawaii, long clean printed text, photo subject erased or replaced, over-filter that distorts the photo.

### Standard Prompt Shape

Write the final Standard Mode prompt as four compact paragraphs:
1. canvas + cardstock + ratio + overall mailed feel
2. photo region + subject preservation + cropping + tilt/tape
3. handwriting + postal marks + accent color + paper wear
4. mood + avoid-list

In paragraph 3, state the exact postmark hue and its form. This structure matters more than reciting every rule. Prefer a concrete, imageable prompt over a long style essay.

## Variation Engine

Before writing the prompt, choose one option from each axis. Randomness must change visual grammar, not only position. If recent outputs used the same layout or stamp, choose a different one.

### Layout Family
- **classic-split:** landscape card, photo left, handwriting right
- **vertical-stack:** portrait card, photo top, handwriting bottom
- **full-photo-overlay:** full-bleed photo with floating handwritten note and postmark corner
- **back-side:** blank postcard back — left handwriting area, right address+postcode lines, stamp corner
- **collage-corner:** photo as a corner clipping taped with washi tape, large handwriting area

### Stamp Style
- round-date-stamp
- scenic-postmark
- ink-stamp-seal
- postage-stamp-block
- minimal-place-only (no stamp, just a place line)

### Handwriting Mode
- ballpoint-handwrite
- fountain-pen-script
- typewriter-mono
- airmail-blue-ink
- pencil-note

### Paper Tone
- warm-white-card
- kraft-brown
- airmail-blue-edge
- aged-letter
- matte-photo-card

### Mood Mode
- travel-trip
- missing-you
- daily-small-joy
- seasonal-greeting
- farewell
- seaside-summer
- winter-night
- city-walk

## Color Engine

- Photo region keeps original colors; do not globally desaturate the photo.
- Cardstock tone from the Paper Tone axis.
- The postmark (and optional stamp) is the single high-chroma anchor. Prefer postal red; rotate through postal blue, postal green. State it explicitly, e.g. `postal-red round date postmark`, `postal-blue ink seal`.
- The accent occupies a small but clearly visible share; it must read at thumbnail size.
- One accent hue per card. A tiny secondary hue is allowed only on the postage stamp.
- Do not use `monochrome`, `no accent`, `pale`, `muted`, `faded accent`, or `pastel` wording unless the user explicitly asks for it.

## Workflow

1. Determine mode. Use Standard Mode.
2. Parse the user's content.
   - Identify whether a photo is given, the subject to preserve, the place, the mood, any exact text, and the intended recipient feeling.
   - For an article or complex idea, extract one central imageable moment rather than summarizing the whole thing.
   - If no handwritten text is supplied, invent one short poetic line (English or Chinese) that fits the mood.
3. Select a variation recipe.
   - Pick layout, stamp, handwriting, paper, mood from the Variation Engine; pick accent color from the Color Engine.
   - Match layout to input: a portrait photo suggests vertical-stack; a landscape photo suggests classic-split; no photo suggests back-side or collage-corner.
   - If the recipe feels crowded, simplify handwriting or stamps first.
4. Write the final image prompt.
   - Use the Standard Mode Prompt Compiler to compile into the four-paragraph shape: canvas, photo region, handwriting+postal+paper, mood+avoid.
   - Specify in-image handwritten text only when useful; keep it short because image models distort long text.
   - Make the prompt decisive: where the photo sits, how big, how text behaves, what postmark appears, what paper wear looks like.
5. Generate the image.
   - Use the host's built-in image generation capability by default.
   - If a photo was given and the host supports subject reference / image-to-image, use it to preserve the subject.
   - Do not stop after prompt-only unless the user explicitly asks for prompt-only.
   - If the result violates the recipe (e.g. no postmark, printed type instead of handwriting, photo subject lost), tighten the prompt and regenerate once.
6. Return the image and prompt.

## Negative Constraints

Always avoid:
- commercial ad postcard, logo lockup, brand campaign, CTA
- glossy photo print, heavy paper shadow, product mockup
- clean digital UI card, e-card template
- 3D render, cinematic lighting, hard shadows, depth of field, neon, cyberpunk
- cute cartoon, kawaii illustration, anime
- long, clean, perfectly printed text blocks (handwriting must look handwritten)
- erasing or replacing the original photo subject
- over-filter that distorts the photo beyond recognition
- too many stamps, stickers, colors, or decorative elements

## Output Format

````markdown
**生成图**
![Pocket Postcard v0.1](absolute-image-path-or-rendered-image)
**最终 Prompt**
```text
[final prompt used for image generation]
```
**说明**
- Mode: Standard
- Recipe: [layout / stamp / handwriting / paper / mood / accent]
- [one short note about content interpretation and subject preservation]
````

If generated images render directly without a file path, show the image normally and still include the final prompt.

## Quality Gate

Before finalizing, check:
- Did the run use the Standard Mode Prompt Compiler?
- Did the run choose a variation recipe across layout, stamp, handwriting, paper, mood, and accent?
- Is the structure materially different from recent visible outputs?
- Does the image read as a mailed postcard, not a poster or e-card?
- If a photo was given, is the original subject preserved and recognizable?
- Is there one photo region and one handwriting region?
- Is the handwritten text actually handwritten, not printed?
- Is there one round postmark (or chosen stamp) clearly visible at thumbnail size?
- Is the cardstock texture aged and matte, with a faint postal crease?
- Is there only one high-chroma accent (the postmark/stamp)?
- Did the prompt avoid commercial, 3D, neon, cartoon, glossy, UI aesthetics?
- Did you actually generate the image?

## Example Requests

- "用 $pocket-postcard-v0-1 把这张照片做成从京都寄出的明信片"
- "用 $pocket-postcard-v0-1 做一张雨夜思念的明信片，地点上海"
- "用 $pocket-postcard-v0-1 把这篇文章的标题寄成一张明信片"
- "用这张照片做一张同风格 postcard，寄给冬天的自己"
