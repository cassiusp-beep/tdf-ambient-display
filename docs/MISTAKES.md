# Mistakes and the rules they added

Each entry: what went wrong, the harm, the rule. Newest first.

## Dec 13 2026: lit "photoreal" renders with no bounce or environment light (renders)
- **What happened:** the studio rig was three rectangle lights, skylight off, and a shadow-only ground. The floor caught shadows but bounced no light, and there was no environment for the satin PLA and wood to reflect, so the post tops read as flat paint and the box had no floor bounce. I added textures and grain to fix "uncanny" when the root cause was lighting. Cassius had to ask whether the light was bouncing right.
- **Harm:** another render round spent on surface detail while the lighting stayed wrong.
- **Rule:** for any photoreal render, set up light before texture: an environment (HDRI or skylight) for ambient light and reflections, plus a ground or sweep that bounces light, not a shadow-only plane. Check it by comparing the light falloff, floor bounce and reflections with the real photo before tuning materials.

## Dec 13 2026: showed "photoreal" renders that were still visibly CG (renders)
- **What happened:** Cassius asked for photoreal renders and, specifically, the texture of the wood and of the plastic. I fixed the wood and added layer lines to the post sides, then showed the v05 set. The post tops were still flat untextured green, the cut edges a uniform brown, every panel the same tone, and the images clean digital renders with no grain or lens character. He had to ask again ("still looks a bit uncanny... add some noise and texture").
- **Harm:** a wasted review round, and Cassius repeating a request he had already made.
- **Rule:** before showing a "photoreal" render, check every visible surface against the real photo at 100% and list each one: does it carry texture or variation (print lines, char, grain, mottling), or is it a flat colour? Any flat surface is unfinished. Finish with a photographic pass (fine grain, soft vignette, slight lens fringing) unless asked not to. A material the user named is checked on every face it appears on, not just one.

## Dec 13 2026: matched render colours to un-tone-mapped HDR video frames (renders)
- **What happened:** pin colours were sampled from iPhone HLG HDR video frames extracted with ffmpeg without tone mapping, which washes colours to pastel. The renders came out pastel and wrong.
- **Harm:** two render rounds with wrong pin colours; Cassius had to point it out.
- **Rule:** extract frames from iPhone HDR video with AVFoundation (AVAssetImageGenerator), or ffmpeg with an explicit tone-map, and sanity-check one sample against a still photo before matching colours to it.
