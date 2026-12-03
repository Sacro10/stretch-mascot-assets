# Existing Stretch model — exercise rig

The original Tripo reference reconstruction is preserved: same 999,020 vertices, 1,955,202 triangles, UVs, 4K texture images, materials, proportions and raised-arm bind pose. No retopology, remodeling, smoothing of the original mesh, or forced A-pose was used. A temporary closed proxy was used only to solve skin weights and then deleted.

Download the actual model and complete package from the [GitHub release: mascot-rig-v1](https://github.com/Sacro10/stretch-mascot-assets/releases/tag/mascot-rig-v1). Large binaries are stored as repository release assets.

## Open and animate

Open `stretch-reference-exercise-rig.blend` (inside `delivery` in the project folder), select `Stretch_Exercise_Rig`, and use Pose Mode. The saved first frame is the original appearance. Solid viewport shading is useful while posing this detailed mesh.

- `DEF_pelvis`, `DEF_spine`, `DEF_chest`: body position, leaning and torso turns.
- `DEF_neck`, `DEF_head`: turns, nods and head orientation.
- `DEF_clavicle.L/R`, `DEF_upper_arm.L/R`, `DEF_forearm.L/R`, `DEF_hand.L/R`: shoulder, elbow and wrist movement.
- `DEF_thigh.L/R`, `DEF_shin.L/R`, `DEF_foot.L/R`, `DEF_toe.L/R`: hip, knee, ankle and forefoot movement.
- `CTRL_root`: moves the whole character and its targets together.

### Pinned hands and feet

FK means rotating joints directly. IK means moving a target while Blender solves the elbow or knee.

The rig object's custom properties `arm_ik_L`, `arm_ik_R`, `leg_ik_L`, `leg_ik_R` blend from 0 (FK, the default) to 1 (IK). In IK mode, use `CTRL_hand_ik.L/R` and `CTRL_foot_ik.L/R`. `CTRL_arm_pole.L/R` and `CTRL_leg_pole.L/R` choose the direction of the bend. `CTRL_ball_roll.L/R` pivot foot targets around the forefoot for heel movement. Stretching is disabled; targets must remain within the limb's reach.

To pin a limb after it has already been posed in FK, run `rig_controls.py` in Blender's Text Editor and call `pin_current_pose('L', 'arm')` or `pin_current_pose('L', 'leg')` from the Python Console. `release_to_fk` transfers the current IK pose back to the joints. The helpers do not keyframe the change; an animator must key the desired transforms, IK/FK property and pole angle when needed. Both-arm/both-leg switch checks and forefoot-pivot checks passed without visible target drift.

## Motion and pose checks

The active four-second `Stretch | Fluid joint check` action uses 24 fps, quaternion joint rotations, Bezier easing with clamped handles, and cyclic curves. Frame 97 matches frame 1 exactly; playback renders frames 1–96. This is a technical motion check, not a completed exercise demonstration.

Two additional pose-check actions are included: arms lowered and seated joint range. Still renders also check a marching/neck pose. Hand and foot targets were numerically checked under a reachable body movement. Joint folds and sampled motion frames were visually reviewed. Quaternion continuity checks found no loop rotation mismatch and a maximum 0.937 degrees of joint rotation per frame. The source model is preserved by geometry/UV and packed-texture checksums, and the evaluated bind pose is checked for numerical drift.

This rig has 21 deforming joints and 11 controls (32 bones total). Hands move as units; individual fingers and facial expressions are outside this implementation. Skinning uses up to four normalized influences and Blender's volume-preserving armature deformation. Detailed exercise animations and chair/counter placement still need pose-by-pose review.

## Rebuild

```sh
blender -b --threads 4 --python-exit-code 1 -P measure_joints.py -- master.blend joint_landmarks.json joint-positions.json
blender -b --threads 4 --python-exit-code 1 -P rig_model.py -- master.blend joint-positions.json ./delivery
blender -b --threads 4 --python-exit-code 1 -P validate_and_preview.py -- ./delivery
blender -b --threads 1 --python-exit-code 1 -P validate_contact_controls.py -- ./delivery
blender -b --threads 4 --python-exit-code 1 -P validate_curves.py -- ./delivery
blender -b --threads 4 --python-exit-code 1 -P render_motion.py -- ./delivery 4
```

Large Blender files are kept in the downloadable delivery archive instead of Git history. Source scripts and validation results are tracked in this repository. Preview poses and the small motion video are included in the release ZIP. Delivery locations are recorded in `delivery-manifest.json` once complete.
