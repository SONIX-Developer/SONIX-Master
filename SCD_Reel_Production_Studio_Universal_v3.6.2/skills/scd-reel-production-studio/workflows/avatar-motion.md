# Avatar Head Animation and Natural Character Motion

## Identity lock
For Sumeeth / SONIX, use the bundled `../assets/sonix-anime-avatar.png` as the immutable source. Preserve face shape, dark tousled hair and crimson accents, red eyes, subtle smile, black hoodie, crimson lining/drawstrings, red S emblem, and original proportions. Never repaint or redesign the character to make animation easier.

## Natural head animation principles
- Animate from a clear performance intention, not random motion: attentive idle, curious tilt, confident acknowledgment, or a small reaction.
- Use restrained head yaw/pitch/roll, tiny shoulder follow-through only if separately approved, occasional natural blink, and subtle eye-direction shifts.
- Avoid perfectly periodic blinking, constant bobbing, mechanical nod loops, exaggerated squash/stretch, twitching, or continuous idle movement.
- Use eased starts/stops, slight overlap between head and eye motion, and brief settling after a turn. Keep motion low-amplitude and asymmetric enough to avoid a looped puppet feel.
- Preserve screen direction and eyeline across cuts. Do not rotate the whole portrait as a substitute for a real head turn.
- Add parallax only to separated layers with clean masks; keep hair/face boundaries stable. If clean separation is unavailable, animate the camera framing, background, rings, light, or typography instead.

## Practical 2D rig approach
1. Duplicate the original file and keep it untouched.
2. Inspect whether clean layers exist. Prefer a layered source with head, hair, eyes, mouth, neck, and torso separated; do not invent missing pixels with aggressive inpainting.
3. Build a simple pivot/mesh rig only where edges can remain clean. Anchor the neck/shoulder joint and avoid stretching facial landmarks.
4. Use a small number of meaningful key poses with smooth interpolation; add secondary eye/blink motion sparingly.
5. Render a 2–3 second proof, inspect frame-by-frame, then proceed only if identity remains stable.

## Natural human-made feel
- Use motivated motion: every movement should reveal information, emphasize a phrase, establish hierarchy, or transition between ideas.
- Combine primary motion (headline/card/avatar) with restrained secondary motion (cursor, underline, tiny parallax, background drift); avoid moving every layer at once.
- Use varied but coherent timing: quick accents for emphasis, slower settles for important reveals, and short still holds for comprehension.
- Avoid generic AI tells: random particles, endless glow, elastic overshoot on everything, synchronized object entrances, meaningless camera shake, repetitive zooms, and perfectly looping idle motion.
- Prefer clean masks, believable depth, consistent shadows, real interface proportions, and deliberate negative space.

## QA
Review face shape, eye alignment, hairline, emblem geometry, hoodie edges, neck/shoulder stability, mask edges, flicker, and identity consistency. Reject any visible face distortion, emblem corruption, edge tearing, or identity drift. If clean motion is not possible, keep the avatar static and animate the surrounding design.
