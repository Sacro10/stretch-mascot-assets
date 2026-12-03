# Stretch — exercise video production brief

Version 1.0 · December 2, 2026 · Handoff for Claude

Produce the ten current exercise families as thirty logical level variants. Start with the seated set. This is a production script and animation specification, not a finished exercise prescription. Final technique, range and user repetition/hold targets need review by an exercise professional experienced with older adults before publication. The references below inform individual movements; they do not validate all proposed adaptations or endorse this app.

## The creative standard

The character demonstrates. The interface explains. The voice offers one useful instruction at a time.

Use the approved reference reconstruction and its existing exercise rig from the [GitHub release](https://github.com/Sacro10/stretch-mascot-assets/releases/tag/mascot-rig-v1). Preserve its face, body shape, cream-and-sage materials, textures and proportions. Pose it through the skeleton. Do not substitute an earlier procedural model, retopologize the original, warp a still image, or generate a new character for each clip.

The mascot should read as a patient movement companion. Use the existing expression; no pantomime, winking, lip-sync, bouncing celebration or applause between repetitions. Do not create facial animation the rig cannot perform. A mostly quiet character is deliberate.

Avoid generic encouragement, miraculous benefits, stock wellness metaphors, fake precision and cinematic embellishment. No “unlock your potential,” “transform your mobility,” “age is just a number,” “perfect form,” “reverse aging,” or promises about preventing falls. Do not infer pain relief, corrected posture or physical readiness from completing a video.

Use specific language: move one foot; put it down; return to center; rest. No instruction should require the user to understand anatomical jargon. No scolding, infantilizing voice, or excitement about doing more repetitions.

## The format: one video per variant, with a repeatable section

Each MP4 contains: (1) a clearly settled ready pose, (2) one complete demonstration pattern that can repeat, and (3) a controlled return to rest. A side-change transition is separate from a one-sided repeating section. The first rendered frame must be the exercise-ready pose, not the rig's raised-arm bind pose. Animate the setup pose before the visible playback range; do not change the bind mesh.

Deliver time markers per file: `setupEndSec`, `loopStartSec`, `loopEndSec`, `exitStartSec`, and side-change ranges when relevant. Start/end loop boundaries must match position and velocity, with a visible settled point. Do not add a rest in the middle of a moving limb just to hide a bad loop.

The cycle timings in this brief are editorial animation timings, not prescribed duration, repetitions, cadence or breathing rate. Show a pace that is readable. Users choose their own pace. Never loop an isolated stretch hold so it looks endless; show entering and releasing the position. Do not confuse a countdown window with a requirement to move continuously.

Keep narration and captions outside the video. Use the verbatim `setup`, `move`, `focus`, and `finish` copy in the JSON. Read setup first; the app can hold the setup frame until speech finishes and the user is ready. Read the movement cue over the first demonstration. Allow a quiet interval; use the focus line once rather than speaking over every repetition. Read finish once when leaving the exercise, not at every loop boundary. Read side-change copy only at an actual side change. Repeat replays the instruction; it must not restart an exercise unexpectedly.

Voice direction: warm adult conversation, clear articulation, roughly 110–125 words per minute as a starting point, with pauses between actions. No theatrical “coach voice,” breathy motivational delivery or simulated frailty. Adjust for intelligibility rather than forcing the copy into a fixed number of seconds. Use current platform text-to-speech for MVP; do not silently introduce a new voice service.

Shared safety prompt, once before the session: “Keep a sturdy chair or counter nearby. Stop if you feel pain, dizziness, or shortness of breath.” Retain the existing mandatory onboarding guidance about checking with a doctor before starting a new routine.

Shared permission prompt, once when useful: “Move within a comfortable range. You can pause, skip, or choose an easier option at any time.” Do not repeat a disclaimer before every movement or substitute it for clear technique.

## Visual direction and what earns the production quality

- Match the existing app card with a 16:10 composition (1920×1200 master is a useful starting point). Evaluate a real phone-size preview, not only a full-size render. Keep the whole support surface and both feet visible whenever they explain the movement. Use the saved camera as the identity reference; the model's apparent front is not Blender's default front axis.
- Use fixed long-lens/orthographic views. Choose the angle that explains the movement. No orbit, handheld sway, dramatic zoom, lens flare, depth-of-field blur or camera motion disguised as body motion.
- Use a neutral dark matte compatible with the current dark demo card. Keep cream skin/outfit and sage details separate from the chair with controlled lighting. Do not recolor the mascot to the app's persimmon accent or use lake blue as decoration; those UI colors have their own roles.
- Use one sturdy, non-wheeled, non-sliding chair. Seated mobility needs enough clearance beside the hips. Supported sit-to-stand needs an appropriate version with broad, firm armrests. Use a counter when open palms demonstrate support more honestly than pretending to grip a chair rail.
- Keep contact intentional: a planted foot stays planted; a supported palm stays on its support; pelvis meets the seat without clipping. Shift weight before lifting a foot. Hand/foot IK and forefoot roll controls are provided. Individual fingers are not rigged: do not invent a curling grip or show fingers passing through a support.
- Set modest illustrative ranges. No locked knees, forced neck range, swinging legs, overshooting heels, stretched arms, or excessive lean to make a subtle movement more visible. A standing level does not automatically mean removing support.
- Correct a deformation or contact error in Blender. Do not hide it with a cut, crop, blur or a faster movement. Preserve-volume skinning is helpful, but the existence of a joint is not evidence that every large pose is usable.
- Keep the movement readable without animated skeletons, glowing joints or anatomical claims. If a foot detail cannot be understood at phone size, make a separate close view using the same rig and timebase. Keep the supporting leg and chair context visible in a small companion view rather than replacing context entirely.
- Use a calm settled beat at the ready pose and return, so the viewer can identify where the movement begins and ends. This, stable support, and matching narration are the distinctive features—not extra decoration.

## Motion, delivery and accessibility

Render genuine frames at 24 fps. Use quaternion rotations where the rig provides them, eased starts/stops, no interpolation-generated limbs and no playback-speed ramps within a repetition. Avoid generic idle wobble. Slow controlled movement is not the same as putting every control on the same sinusoid.

Deliver for each logical asset ID:

1. `mobility60-<exerciseId>-<level>.mp4`: silent H.264, yuv420p, fast-start, opaque matte. Do not assume HEVC alpha is supported by the existing pipeline.
2. A matching poster PNG at the ready pose.
3. Frame/time markers, narration strings, side ordering and any shared-source relationship in a manifest.
4. The Blender action/scene and an internal review render. Keep very large scene files in GitHub release assets; do not fill Git history with frame sequences.

The app owns title, timer, captions, control labels and optional voice. Do not bake tiny text or a countdown into the MP4. All instructions must also be available as text and through Repeat. Pause stops video and voice; resume continues the correct state. Skip and Make it easier must not leave old narration playing. Reduce Motion uses the matching poster, with full spoken/text instructions. The video must remain understandable muted. No music is needed for instruction.

Do not mirror a clip to manufacture the other side without checking model handedness, support placement and metadata. In narration, “one side / the other side” avoids confusing screen-left with the viewer's left. Side-specific metadata should still be anatomically correct.

## Catalog reconciliation before production integration

- The current checked-out `GentleExercise` catalog still describes ankle circles for `ankles/seated`. This approved production direction uses point-and-flex. The UI name, TTS and video must be reconciled together; do not ship a circle video under point-and-flex instructions, or vice versa.
- `chair/seated` is seated knee straightening, an easier substitution for sit-to-stand. Do not call it a seated sit-to-stand.
- `calf/seated` is an ankle-flex alternative and overlaps the ankle family. Reuse a truly matching render where possible. Do not imply it provides the identical calf stretch or invent benefits to make the two clips sound different.
- `calf/standing` legitimately uses wall support. Level names are not a universal instruction to release support.
- `breathing` keeps its stable ID but uses the clearer display name “Relaxed breathing.” No forced deep breaths or breath holds.
- Session timing and progression remain app logic. These files do not replace the routine engine or weekly check-in. The 30 variants are not a prescription to perform all 30 in one session.

## The complete scripts

Every line below is spoken verbatim when its event occurs. Animation bullets are directions for Claude, not narration. Variant-specific notes override a generic pose when support/contact differs.

### 1. Neck turns — `neck`

**Camera:** Front three-quarter, framed from mid-torso upward; keep the shoulder line and head visible.

**Repeatable pattern:** 12 seconds. These are demonstration timings only.

- 0–2 s: turn toward one shoulder without tipping the head.

- 2–4 s: brief comfortable-looking pause.

- 4–6 s: return to center.

- 6–12 s: repeat toward the other shoulder and return.

**Animation details:**

- Distribute rotation between neck and head. Keep chin approximately level and chest facing forward.

- Use a modest illustrative turn; no full neck circles, end-range head crank, or hand pulling.

**Seated: Seated neck turns** · `mobility60-neck-seated`

- **Setup:** “Sit comfortably with both feet supported. Rest your hands on your thighs.”

- **Move:** “Turn your head gently toward one shoulder. Come back to the middle, then try the other side.”

- **Focus:** “Keep your shoulders quiet. A small turn is enough.”

- **Finish:** “Look ahead again. Let your shoulders relax.”

**Supported: Supported neck turns** · `mobility60-neck-supported`

- **Setup:** “Stand at a counter with your hands resting on it. Find a steady position.”

- **Move:** “Keep your body facing the counter. Turn your head a little to one side, return, then change sides.”

- **Focus:** “Keep your shoulders quiet. A small turn is enough.”

- **Finish:** “Look ahead again. Let your shoulders relax.”

- **Production note:** Both palms stay on the same counter locations; elbows remain softly bent.

**Standing: Standing neck turns** · `mobility60-neck-standing`

- **Setup:** “Stand comfortably with a sturdy chair or counter within reach.”

- **Move:** “Look gently toward one shoulder. Return to the middle before turning the other way.”

- **Focus:** “Keep your shoulders quiet. A small turn is enough.”

- **Finish:** “Look ahead again. Let your shoulders relax.”

- **Production note:** Both feet remain planted. Do not introduce a balance challenge.

### 2. Shoulder rolls — `shoulders`

**Camera:** Front three-quarter, waist-up. Preserve a clear silhouette between upper arms and torso.

**Repeatable pattern:** 12 seconds. These are demonstration timings only.

- 0–3 s: a small backward shoulder circle, returning to relaxed neutral.

- 3–6 s: repeat that backward circle.

- 6–9 s: a small forward circle, returning to neutral.

- 9–12 s: repeat the forward circle.

**Animation details:**

- Use small clavicle movements with compensating upper-arm/elbow rotations; do not swing the arms in large circles.

- Avoid inflated shoulder volume, a repeated neck shrug, or a torso rocking to fake the motion.

**Seated: Seated shoulder rolls** · `mobility60-shoulders-seated`

- **Setup:** “Sit tall and let your arms rest by your sides.”

- **Move:** “Make a small circle with your shoulders, back and down. Let them settle. Then circle forward and down.”

- **Focus:** “Let the shoulders move. Keep your head still.”

- **Finish:** “Let your shoulders settle and your arms rest.”

**Supported: Supported shoulder rolls** · `mobility60-shoulders-supported`

- **Setup:** “Stand at a counter. Rest your hands lightly on it, with your elbows loose.”

- **Move:** “Keep your hands supported while your shoulders make small circles back and down, then forward and down.”

- **Focus:** “Let the shoulders move. Keep your head still.”

- **Finish:** “Let your shoulders settle and your arms rest.”

- **Production note:** Keep the demonstrated range small enough that palms do not slide or stretch away from the wrists.

**Standing: Standing shoulder rolls** · `mobility60-shoulders-standing`

- **Setup:** “Stand in a comfortable position with support close by. Let your arms hang easily.”

- **Move:** “Slowly circle your shoulders back and down. Relax, then make a small circle forward and down.”

- **Focus:** “Let the shoulders move. Keep your head still.”

- **Finish:** “Let your shoulders settle and your arms rest.”

### 3. Gentle marching — `march`

**Camera:** Front three-quarter, whole body. Seat, hands, hips and both feet must remain visible.

**Repeatable pattern:** 8 seconds. These are demonstration timings only.

- 0–2 s: lift the first bent knee a little.

- 2–4 s: lower that foot fully to its original spot.

- 4–6 s: lift the other bent knee.

- 6–8 s: lower and settle before the loop repeats.

**Animation details:**

- Keep the torso quiet and use hip flexion, not a bouncing pelvis.

- Show the planted foot and, when seated, continuous pelvis/seat contact.

- The target is a small clear movement, not high knees or marching speed.

**Seated: Seated marching** · `mobility60-march-seated`

- **Setup:** “Sit with both feet on the floor. Rest your hands beside your hips on the chair.”

- **Move:** “Lift one knee a little, keeping it bent. Put that foot down, then lift the other knee.”

- **Focus:** “Lower each foot gently. Keep breathing as you move.”

- **Finish:** “Bring both feet down. Pause here.”

- **Production note:** Open palms may rest on the seat; do not invent animated finger gripping.

**Supported: Supported marching** · `mobility60-march-supported`

- **Setup:** “Face a sturdy counter and keep both hands supported.”

- **Move:** “Lift one foot just clear of the floor. Set it down before lifting the other.”

- **Focus:** “Lower each foot gently. Keep breathing as you move.”

- **Finish:** “Bring both feet down. Pause here.”

- **Production note:** Use fixed palm targets. Transfer weight over the planted leg before the other foot leaves the floor.

**Standing: Standing marching** · `mobility60-march-standing`

- **Setup:** “Stand beside a counter or sturdy chair. Use it whenever you need support.”

- **Move:** “Lift one foot a little and put it down. Alternate feet at a pace that feels steady.”

- **Focus:** “Lower each foot gently. Keep breathing as you move.”

- **Finish:** “Bring both feet down. Pause here.”

- **Production note:** Keep support in frame. No instruction or animation that asks the user to let go.

### 4. Ankle movement / heel raises — `ankles`

**Camera:** Seated: side three-quarter showing chair and leg, with a separate ankle detail if needed. Standing: side three-quarter showing hand support and the entire foot.

**Repeatable pattern:** 8 seconds. These are demonstration timings only.

- Seated 0–2 s: point the raised foot gently; 2–4 s: draw toes back.

- Seated 4–8 s: repeat on the same foot. Change legs in a separate transition, never inside the looping range.

- Standing 0–2 s: lift both heels; 2–3 s: settle briefly without bouncing.

- Standing 3–6 s: lower heels with control; 6–8 s: both heels rest on the floor.

**Animation details:**

- Point/flex at the ankle; do not replace it with toe curling or knee pumping.

- For heel raises, pivot around forefeet: toes stay grounded, heels lift, knees remain softly extended.

- Use the foot-roll/IK controls to avoid a foot rotating around its ankle while its toes slide.

**Seated: Ankle point and flex** · `mobility60-ankles-seated`

- **Setup:** “Sit back securely. Gently straighten one knee enough to lift your foot.”

- **Move:** “Point your toes away, then bring them toward you. Lower the foot before changing legs.”

- **Focus:** “Keep the movement small and smooth.”

- **Finish:** “Return both feet to a comfortable resting position.”

- **Side change, once:** “Bring both feet down before changing legs.”

- **Production note:** This brief intentionally uses point-and-flex, not ankle circles. The current catalog wording must be reconciled before integration.

**Supported: Supported heel raises** · `mobility60-ankles-supported`

- **Setup:** “Stand at a counter with both hands supported and your feet a comfortable distance apart.”

- **Move:** “Slowly lift your heels. Lower them gently until your whole foot is resting on the floor.”

- **Focus:** “Keep the movement small and smooth.”

- **Finish:** “Return both feet to a comfortable resting position.”

**Standing: Heel raises** · `mobility60-ankles-standing`

- **Setup:** “Stand with a counter close enough to use for support.”

- **Move:** “Rise gently onto the front of your feet, then lower your heels slowly. Use the counter whenever you need it.”

- **Focus:** “Keep the movement small and smooth.”

- **Finish:** “Return both feet to a comfortable resting position.”

- **Production note:** An unassisted render is not a cue to remove support. Keep the counter visible and the movement modest.

### 5. Chair movement — `chair`

**Camera:** Side three-quarter, whole body including the seat surface, feet and hands. Choose the view that reveals the forward lean before rising.

**Repeatable pattern:** 10 seconds. These are demonstration timings only.

- Seated 0–3 s: straighten one knee without locking; 3–5 s: lower it.

- Seated 5–10 s: repeat on the other leg.

- Sit-to-stand 0–2 s: lean forward from the hips while feet stay planted.

- 2–4 s: rise in one controlled movement; 4–5 s: settle upright.

- 5–9 s: send hips back and sit with control; 9–10 s: rest on the seat.

**Animation details:**

- Seated knee straightening is a substitution, not a seated sit-to-stand. Name it explicitly.

- Place center of mass over feet before lifting the pelvis. No vertical levitation or spring launch.

- Keep soles fixed. Land pelvis on the seat without passing through it. Supported hands stay on armrests until releasing is physically necessary.

**Seated: Seated knee straightening** · `mobility60-chair-seated`

- **Setup:** “Sit securely with both feet down. Keep your back comfortably upright.”

- **Move:** “Straighten one knee as far as comfortable, then lower your foot. Try the other leg.”

- **Focus:** “Move slowly enough to stay in control.”

- **Finish:** “Settle into the chair and rest.”

**Supported: Sit-to-stand with arm support** · `mobility60-chair-supported`

- **Setup:** “Use a sturdy chair with firm armrests. Place your feet under you and your hands on the arms.”

- **Move:** “Lean forward a little. Use the chair arms to help you stand. Bring your hips back and sit down slowly.”

- **Focus:** “Move slowly enough to stay in control.”

- **Finish:** “Settle into the chair and rest.”

- **Production note:** Use broad flat armrests so the existing open-hand rig can show believable palm contact. Never pull on a freestanding chair back to stand.

**Standing: Sit-to-stand** · `mobility60-chair-standing`

- **Setup:** “Sit on a sturdy chair with your feet planted and a clear space in front.”

- **Move:** “Lean forward from your hips and stand slowly. Then reach your hips back toward the chair and sit with control. Use your hands if needed.”

- **Focus:** “Move slowly enough to stay in control.”

- **Finish:** “Settle into the chair and rest.”

- **Production note:** The level label does not imply a ban on hand support. Do not model crossed arms as a mandatory progression.

### 6. Side leg movement — `side`

**Camera:** Front view with slight depth, whole body. Keep the pelvis level and both feet visible; supported hands must not be hidden behind the body.

**Repeatable pattern:** 10 seconds. These are demonstration timings only.

- 0–2 s: move one leg or foot a small distance sideways.

- 2–4 s: return to the starting position; 4–5 s: settle.

- 5–10 s: repeat on the other side.

**Animation details:**

- Seated version is a floor slide: the foot stays on the ground. Standing version is a small hip-abduction lift.

- Prevent pelvic hiking, trunk tilting, turned-out toes and a swinging leg.

- Use a small shift over the supporting leg before lifting the other foot; never slide the supporting shoe.

**Seated: Seated side slides** · `mobility60-side-seated`

- **Setup:** “Sit with both feet on the floor and your hands resting on the chair.”

- **Move:** “Slide one foot out to the side. Bring it back, then try the other foot.”

- **Focus:** “Keep your body tall. Let the leg do the moving.”

- **Finish:** “Bring both feet back beneath you and pause.”

**Supported: Supported side leg raises** · `mobility60-side-supported`

- **Setup:** “Face a counter and keep both hands on it.”

- **Move:** “Move one leg a little to the side, then bring it back. Settle before changing legs.”

- **Focus:** “Keep your body tall. Let the leg do the moving.”

- **Finish:** “Bring both feet back beneath you and pause.”

**Standing: Side leg raises** · `mobility60-side-standing`

- **Setup:** “Stand beside a sturdy support. Keep it within easy reach.”

- **Move:** “Lift one leg a small distance sideways. Return your foot to the floor before changing sides. Use support whenever you need it.”

- **Focus:** “Keep your body tall. Let the leg do the moving.”

- **Finish:** “Bring both feet back beneath you and pause.”

### 7. Hamstring stretch — `hamstring`

**Camera:** Side three-quarter showing the extended heel and the hip hinge. Do not crop the pelvis or turn this into a close-up of reaching hands.

**Repeatable pattern:** 12 seconds. These are demonstration timings only.

- A separate setup places the first heel forward.

- 0–3 s: a small forward hinge from the hips.

- 3–8 s: hold the illustrated position without bouncing or increasing the reach.

- 8–11 s: return to upright; 11–12 s: rest.

- Change sides only after returning upright; render that transition separately from the repeatable range.

**Animation details:**

- Use a hip hinge with a long back, not a rounded spine or hands reaching for the toes.

- Keep the forward heel planted. Do not hyperextend or lock the forward knee.

- The display hold is editorial timing, not a prescribed stretch duration.

**Seated: Seated hamstring stretch** · `mobility60-hamstring-seated`

- **Setup:** “Sit securely. Place one heel ahead of you and keep the other foot planted.”

- **Move:** “Keep your back long and tip forward a little from your hips. Return upright before changing legs.”

- **Focus:** “Keep the reach easy. Do not bounce or force it.”

- **Finish:** “Come upright before bringing your feet back together.”

- **Side change, once:** “Return to the starting position before changing sides.”

**Supported: Supported hamstring stretch** · `mobility60-hamstring-supported`

- **Setup:** “Keep your hands on a counter. Place one heel a short step ahead.”

- **Move:** “Soften the back knee and make a small forward hinge from your hips. Come upright before switching legs.”

- **Focus:** “Keep the reach easy. Do not bounce or force it.”

- **Finish:** “Come upright before bringing your feet back together.”

- **Side change, once:** “Return to the starting position before changing sides.”

**Standing: Standing hamstring stretch** · `mobility60-hamstring-standing`

- **Setup:** “Stand beside a counter. Place one heel a short step forward.”

- **Move:** “Bend the other knee a little and tip forward from your hips. Come upright before changing sides. Use the counter if needed.”

- **Focus:** “Keep the reach easy. Do not bounce or force it.”

- **Finish:** “Come upright before bringing your feet back together.”

- **Side change, once:** “Return to the starting position before changing sides.”

### 8. Calf stretch / seated ankle alternative — `calf`

**Camera:** Standing: side three-quarter showing hands, both knees, rear heel and floor. Seated: side view showing the heel and ankle motion.

**Repeatable pattern:** 12 seconds. These are demonstration timings only.

- Seated 0–3 s: draw toes toward the shin with heel supported; 3–8 s: a comfortable-looking pause; 8–12 s: release.

- Standing setup: hands supported before stepping one foot back.

- 0–3 s: gently shift toward the support with rear heel down.

- 3–8 s: a quiet hold; 8–12 s: ease out before moving feet to change sides.

**Animation details:**

- The seated option is ankle flexion, not proof of the same calf stretch as the standing version. Label it as an alternative.

- Standing rear heel stays on the floor; rear knee stays softly straight and front knee bends comfortably.

- Do not lift the rear heel to create extra range, bounce, or silently turn it into an Achilles-loading exercise.

**Seated: Ankle flex — seated alternative** · `mobility60-calf-seated`

- **Setup:** “Sit comfortably and place one heel a little ahead of you.”

- **Move:** “Keeping your heel supported, gently bring your toes toward your shin. Release, then change feet.”

- **Focus:** “Keep the stretch gentle. Ease out before you change sides.”

- **Finish:** “Return to a comfortable position and rest.”

- **Side change, once:** “Return to the starting position before changing sides.”

- **Production note:** Overlaps the point-and-flex family. Reuse a compatible render if it truly matches, rather than inventing a second movement or a new benefit claim.

**Supported: Calf stretch at a counter** · `mobility60-calf-supported`

- **Setup:** “Rest both hands on a counter. Take a short step back with one foot.”

- **Move:** “Keep the back heel down as you gently bend the front knee. Ease back before switching legs.”

- **Focus:** “Keep the stretch gentle. Ease out before you change sides.”

- **Finish:** “Return to a comfortable position and rest.”

- **Side change, once:** “Return to the starting position before changing sides.”

**Standing: Calf stretch at a wall** · `mobility60-calf-standing`

- **Setup:** “Face a wall with both palms supported. Step one foot back.”

- **Move:** “Let the front knee bend a little while the back heel stays down. Ease out before changing legs.”

- **Focus:** “Keep the stretch gentle. Ease out before you change sides.”

- **Finish:** “Return to a comfortable position and rest.”

- **Side change, once:** “Return to the starting position before changing sides.”

- **Production note:** This standing variant still uses wall support. Do not remove support just because its level is named standing.

### 9. Gentle torso turns — `twist`

**Camera:** Front three-quarter showing shoulders and pelvis together, with feet visible at least during setup.

**Repeatable pattern:** 12 seconds. These are demonstration timings only.

- 0–2 s: turn the chest a small distance to one side.

- 2–4 s: quiet pause; 4–6 s: return to center.

- 6–12 s: repeat toward the other side and return.

**Animation details:**

- Distribute a modest turn through spine/chest; do not rotate the pelvis and feet together.

- The head follows the chest naturally; no extra neck crank at the end.

- Supported hands must remain physically reachable. Reduce the illustrated turn instead of stretching an arm to preserve contact.

**Seated: Seated torso turns** · `mobility60-twist-seated`

- **Setup:** “Sit upright with both feet down. Rest your hands lightly across your chest.”

- **Move:** “Turn your chest a little to one side. Come back to the middle, then try the other direction.”

- **Focus:** “Keep your hips facing ahead. Make the turn small.”

- **Finish:** “Face forward again and let your arms rest.”

**Supported: Supported torso turns** · `mobility60-twist-supported`

- **Setup:** “Stand beside a counter with one hand resting on it.”

- **Move:** “Keep that hand supported as you turn your chest a little. Return to the middle before turning the other way.”

- **Focus:** “Keep your hips facing ahead. Make the turn small.”

- **Finish:** “Face forward again and let your arms rest.”

- **Production note:** This is a proposed small-range adaptation and needs movement review; do not force matching amplitudes when the support limits one direction.

**Standing: Standing torso turns** · `mobility60-twist-standing`

- **Setup:** “Stand comfortably with support close by. Rest your hands across your chest.”

- **Move:** “Keep your feet still and turn your chest a little. Return to the middle, then change direction.”

- **Focus:** “Keep your hips facing ahead. Make the turn small.”

- **Finish:** “Face forward again and let your arms rest.”

### 10. Relaxed breathing — `breathing`

**Camera:** Quiet waist-up three-quarter. Show the chair/support in setup; keep the camera completely still during breathing.

**Repeatable pattern:** 8 seconds. These are demonstration timings only.

- Hold a comfortable ready posture.

- Show only a slight natural change through the chest/shoulders, then settle.

- There are no breath holds, maximal inhalations or dramatic chest expansion.

- The eight-second loop is an asset repeat boundary, not a breathing rate for the viewer.

**Animation details:**

- Do not balloon the torso, stretch the abdomen, bob the head, or animate a mechanical shrug.

- Use the existing spine/clavicle controls minimally; a mostly still model is preferable to exaggerated breathing.

- Do not synchronize an app circle to a required breath count. No lip-sync or eye-blink promises: this rig has no facial controls.

**Seated: Seated relaxed breathing** · `mobility60-breathing-seated`

- **Setup:** “Sit comfortably with your feet supported. Let your hands rest.”

- **Move:** “Let a gentle breath come in, then let it go. There is no need to breathe deeply or match a count.”

- **Focus:** “Let your breathing find its own comfortable rhythm.”

- **Finish:** “Stay here for a moment. Move on when you are ready.”

**Supported: Supported relaxed breathing** · `mobility60-breathing-supported`

- **Setup:** “Stand with your hands resting on a counter. Settle into a comfortable position.”

- **Move:** “Soften your shoulders and allow your breathing to stay easy. Let each breath come and go without forcing it.”

- **Focus:** “Let your breathing find its own comfortable rhythm.”

- **Finish:** “Stay here for a moment. Move on when you are ready.”

**Standing: Standing relaxed breathing** · `mobility60-breathing-standing`

- **Setup:** “Stand comfortably with a chair or counter close by.”

- **Move:** “Let your shoulders settle. Allow a gentle breath in and out, at your own pace. You may sit whenever you prefer.”

- **Focus:** “Let your breathing find its own comfortable rhythm.”

- **Finish:** “Stay here for a moment. Move on when you are ready.”

## Production order and acceptance

First validate seated marching, supported heel raises, and supported sit-to-stand. Together they expose hip/knee motion, forefoot contact, hand support and seat transitions. Then complete the ten seated variants; follow with supported variants and standing variants. Do not render the remaining library around a known contact or identity problem in the pilot.

Review each asset at its actual app size and across several repeats. Accept only when:

- The exact approved mascot is used and its shape/materials have not drifted between files.
- The narrated action and the visible movement agree, including support, direction and side change.
- Contact, joint deformation and physical return to rest look plausible throughout—not only in selected stills.
- The loop is seamless in position and velocity and contains no surprise jump or speed-up.
- The ease of the movement is communicated by a small range and readable pacing, without overpromising suitability for every viewer.
- Titles identify substitutions accurately. Any duplicated render is documented, not mislabeled as a new exercise.
- Text/TTS, Pause, Repeat, Skip, easier options, posters and Reduce Motion work with the asset.
- A qualified reviewer has approved the final demonstrated technique and the app's separate repetition/hold guidance before publication.

## Movement references and scope

These are references for technique, not an endorsement of all app adaptations or a substitute for reviewing the finished animations. Do not import clinical-condition-specific dosing into this general wellness library.

- [NHS sitting exercises](https://www.nhs.uk/live-well/exercise/sitting-exercises/): seated neck, marching, ankle and torso examples. The scripts here are original app copy, with proposed supported/standing adaptations.
- [NHS strength exercises](https://www.nhs.uk/live-well/exercise/strength-exercises/): chair rises, supported heel raises and sideways leg lifts. Support level and seated substitutions still need their own review.
- [NHS flexibility exercises](https://www.nhs.uk/live-well/exercise/flexibility-exercises/): standing calf-stretch setup.
- [Arthritis Foundation: standing or seated hamstring stretch](https://www.youtube.com/watch?v=pP2CojTFq3k): chair/standing setup and hip-hinge demonstration.
- [NHS breathing guidance](https://www.nhs.uk/mental-health/self-help/guides-tools-and-activities/breathing-exercises-for-stress/): comfortable breathing without forcing depth. This brief deliberately omits mandatory counting/holds.

The shoulder roll comes from the existing user-approved catalog. It is not being presented as a prescribed post-treatment protocol. All 30 entries remain production drafts pending the review described above.
