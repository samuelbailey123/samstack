# Ketchup as a video

Reached from [`SKILL.md`](../SKILL.md) when the user asks for a video. A short silent subtitled slide video replaces the summary and visuals; everything else there still holds. The reply is the opening sentence, the video (its path where the surface can't play one), one line naming any work left that you can do, and the action items, which call each option by the name the video gives it. Writing and rendering, in a scratch folder outside the repo, is the one exception to read-only.

It needs `ffmpeg` and a way to draw frames: a headless browser, Pillow or ImageMagick. If something is missing, install nothing: say so in one line and give the text catch-up. If the render fails midway, say so in one line and give only the action items.

## Slides

- First write the one sentence the user should leave with and one line per slide, and drop each slide that doesn't change what they know. At most 10.
- One point per slide, shown as a picture made from the screenshots, recordings, diffs and data the work produced. Lists, tables and unconnected boxes belong in the text.
- Build on one picture and change it from slide to slide, so a colour or shape means the same thing throughout. Point at what changed with arrows, highlights and motion.
- Label the thing itself, in words a person would say. Caption only what the picture doesn't show.
- One subtitle per slide, about ten words, saying what the picture means. It sits in a strip below the slide, the same height on every slide, so it covers nothing.

## Render

Landscape mp4, with motion between slides. Draw the frames from the slides, since a screen recording blurs and drifts, and burn each subtitle in for the slide's whole hold.

The hold is the time a slide is fully on screen, not counting motion in or out: at least one second for each three words it adds, subtitle and changed labels included, words inside a screenshot not.

Before showing it, look at one frame of each slide from the rendered file at chat size, and measure each hold by matching frames to the slide; a still-frame detector counts the faint ends of a fade as still. Fix, render and check again until every slide can be read in its hold.
