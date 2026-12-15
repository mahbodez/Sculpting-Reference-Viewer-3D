# Graph Report - reference-viewer  (2026-12-14)

## Corpus Check
- 229 files · ~591,403 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 7075 nodes · 16638 edges · 219 communities (214 shown, 5 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 895 edges (avg confidence: 0.59)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `db45a5c6`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- SettingsWindow
- test_preferences.py
- update_check.py
- Viewport
- SceneObject
- trace/scene.py
- MainWindow
- Stroke
- GifWriter
- linalg.py
- RenderSettings
- Rig
- OptixDenoiser
- plane_clusters.py
- Armature
- environment.yml
- ViewerState
- Skeleton
- Side
- CameraPanel
- PosePanel
- mesh_renderer.py
- PoseTool
- test_planes_panel.py
- Measurement
- Camera
- test_skin.py
- SectionPanel
- clay_lumps
- ControlsWindow
- DenoiseService
- ShadingPanel
- Wires
- ._selected
- test_plane_clusters.py
- WakeLock
- integrator.py
- lights.py
- Frame
- VideoFormat
- convex.py
- Mesh
- frame.py
- ValueSlider
- gltf_loader.py
- ExportVideoDialog
- trace/skin.py
- landmarks.py
- Agent Graph-First Instructions
- body_regions.py
- settings.py
- test_matcap_preview.py
- test_armature.py
- ArmaturePanel
- paths.py
- test_hotkeys.py
- FilmExport
- FormsPanel
- PlanesPanel
- pose_panel.py
- Progress
- auto_skin
- RenderPanel
- test_forms.py
- application.py
- render_frame.py
- _derived
- PrimaryForm
- Preview
- test_objects.py
- framebuffer.py
- test_plane_solids.py
- ObjectTool
- PathTraceSettings
- ArmatureTool
- FrameTarget
- load_matcap_pixels
- test_custom_panels.py
- SectionSettings
- core/preferences.py
- core/environment.py
- NavigationController
- ._apply
- ._commit_objects
- test_forms_panel.py
- ArmatureNode
- .mouseMoveEvent
- ViewportRenderPreview
- MatcapPanel
- _Export
- elements/__init__.py
- state.py
- RenderWindow
- test_elements.py
- PlaneSettings
- RenderController
- ReflowLayout
- OrientationSettings
- raycast.py
- FormStore
- clone.py
- jit.py
- Path
- test_body_regions.py
- .mouseReleaseEvent
- ProgressCard
- test_spatial.py
- skin_detail.py
- test_tasks.py
- materials.py
- DockTitle
- test_reflow.py
- Path
- Task
- AddItem
- BookmarkStore
- refview/__init__.py
- sampler.py
- .paintGL
- .process
- ViewportOverlay
- test_camera.py
- ArmatureStore
- path_trace.py
- compute_vertex_normals
- FakeEngine
- Landmark
- Cuda
- ._upload_sculpt
- ._sync_scene
- colour.py
- SurfacePicker
- ExportLook
- Panel
- preview
- RegionSource
- test_skeleton.py
- Release
- RenderJob
- test_viewport_markers.py
- VideoError
- abi.py
- vec.py
- MatcapPreview
- ._picker
- ._carrying_a_copy
- shader_files.py
- MarkerVisibility
- sample
- MeasureTool
- plane_solids.py
- plane_volume.py
- DataTexture
- Session
- neural.py
- .from_dict
- theme.py
- geometry.py
- .stage_images
- ._turn
- Workspace
- wakelock.py
- test_workspace_layout.py
- .split_point
- Human Skin renderer
- BodyRegionSettings
- ndarray
- .refresh_bookmarks
- ._place_armature_node
- .point
- surface_of
- test_trace_bvh.py
- Path tracer
- spatial.py
- .__init__
- form_group
- raycast_mesh
- record
- .slice
- write_exr
- Reflow
- VideoSettings
- ndarray
- matcap_panel.py
- .save_menu
- lzw
- ModelPanel
- ui/preferences.py
- AnnotatePanel
- ThreadWakeLock
- test_render_panel.py
- release.yml
- .__init__
- ui/hotkeys.py
- test_contour_shading.py
- GPU rendering and DLSS on Windows
- test_the_disc_samples_where_the_shader_would
- GuideRun
- ._active_changed
- .film
- ViewportMenu
- FormTool
- _shifts
- ColorButton
- stone_field
- _WindowsBackend
- _MacBackend
- .column_of
- ._place_form_landmark
- .install
- sample_count
- .cancel
- MeshBuffers
- TaskBanner
- _height_of
- _back_inside
- kept_off
- _wire_frame
- app

## God Nodes (most connected - your core abstractions)
1. `Mesh` - 250 edges
2. `ViewerState` - 204 edges
3. `Viewport` - 167 edges
4. `Camera` - 116 edges
5. `Skeleton` - 114 edges
6. `MainWindow` - 104 edges
7. `RenderSettings` - 98 edges
8. `SceneObject` - 83 edges
9. `Armature` - 81 edges
10. `PrimaryForm` - 79 edges

## Surprising Connections (you probably didn't know these)
- `Orthographic extent derived from FOV and distance` --rationale_for--> `Camera`  [EXTRACTED]
  README.md → src/refview/core/camera.py
- `Pedestal (1.1.0)` --rationale_for--> `PedestalSettings`  [EXTRACTED]
  CHANGELOG.md → src/refview/core/pedestal.py
- `REFVIEW_RESOURCES resource override` --rationale_for--> `available_matcaps()`  [EXTRACTED]
  README.md → src/refview/paths.py
- `Terracotta clay matcap` --shares_data_with--> `available_matcaps()`  [INFERRED]
  resources/matcaps/clay_terracotta.png → src/refview/paths.py
- `The cut interior is flooded flat` --rationale_for--> `SceneRenderer`  [INFERRED]
  README.md → src/refview/render/mesh_renderer.py

## Import Cycles
- 3-file cycle: `src/refview/ui/elements/__init__.py -> src/refview/ui/elements/clone.py -> src/refview/ui/elements/slider.py -> src/refview/ui/elements/__init__.py`
- 4-file cycle: `src/refview/ui/elements/__init__.py -> src/refview/ui/elements/custom.py -> src/refview/ui/elements/clone.py -> src/refview/ui/elements/slider.py -> src/refview/ui/elements/__init__.py`

## Hyperedges (group relationships)
- **The bundled matcap set** — resources_matcaps_clay_terracotta_matcap, resources_matcaps_charcoal_matcap, resources_matcaps_jade_matcap, resources_matcaps_steel_matcap, resources_matcaps_studio_white_matcap, resources_matcaps_wax_skin_matcap, tools_generate_matcaps_matcappreset, tools_generate_matcaps_render [INFERRED 0.85]
- **The four generic undo commands** — src_refview_core_commands_setattributes, src_refview_core_commands_additem, src_refview_core_commands_removeitem, src_refview_core_commands_replaceitems, src_refview_core_history_command, readme_every_edit_is_a_command [EXTRACTED 1.00]
- **Windows binary-compatibility decisions** — readme_pyside6_pinned_below_68, environment_pip_installed_binaries, environment_python_311, github_workflows_release_pyinstaller_build [INFERRED 0.75]

## Communities (219 total, 5 thin omitted)

### Community 0 - "SettingsWindow"
Cohesion: 0.12
Nodes (13): The preferences as they stand. Treat as read-only; use :meth:`set`., QWidget, Fill in the groups. A switch with nothing to put in the caption column is given…, Every command with its keys, each key a box that takes one keystroke. The list…, Rebuild the table from the store. Rebuilt rather than patched, because the set…, One box was typed into: assign, asking first if the key is taken., The one button that is not a preference, and what the window is for., Say what the view is really drawing with, beside what was asked for. A sample… (+5 more)

### Community 1 - "test_preferences.py"
Cohesion: 0.07
Nodes (42): Preferences, Everything above, in one object, which is what gets saved and applied., Read preferences back, keeping whatever makes sense and no less. A field that…, app(), model(), fixture, What the artist prefers: kept apart from the document, and acted upon. Two…, An external drive that is not plugged in is not an empty gallery. (+34 more)

### Community 2 - "update_check.py"
Cohesion: 0.10
Nodes (31): check_for_update(), fetch_latest_release(), is_newer(), _macos_root_certificates(), _padded(), parse_version(), RuntimeError, Ask GitHub whether a newer release exists. The check is deliberately small and… (+23 more)

### Community 3 - "Viewport"
Cohesion: 0.06
Nodes (15): QOpenGLWidget, Free every GL object while the owning context is still current., Arm one tool, disarming the rest. Only one gesture can own the left button, so…, Drop whatever gesture is half-finished, without disarming the tool., One of the renderer's :data:`~refview.render.mesh_renderer.ANTIALIASING_MODES`., Renders the scene and turns mouse gestures into camera and tool actions., Slide the view so a point sits at the centre, keeping the angle., The gesture a key press chooses, if the transform tool is armed to hear it. (+7 more)

### Community 4 - "SceneObject"
Cohesion: 0.06
Nodes (21): ObjectStore, ndarray, Snapshot, An angle in (-180, 180], with the floating-point dust brushed off., One model in the scene. Three meshes are kept, as the viewer kept them when…, The centred mesh carried by ``matrix`` -- the mesh itself for the identity., Drop the derived meshes, after the rest mesh has been replaced., The objects of the scene, in the order the panel lists their roots. Exactly one… (+13 more)

### Community 5 - "trace/scene.py"
Cohesion: 0.05
Nodes (75): IntEnum, filter_table(), ndarray, The inverse cumulative distribution of a separable filter, as offsets in…, empty_geometry(), flatten(), Geometry, NamedTuple (+67 more)

### Community 6 - "MainWindow"
Cohesion: 0.05
Nodes (16): MainWindow, QMainWindow, The document this window edits., Keep the menu entry agreeing with the panel's own checkbox., Put every panel button and menu entry where the tools now stand. Only one tool…, Swap between the eraser and the drawing mode it was called from., Path-trace the view, at the Render panel's size, into the Render window., Open an empty panel of the artist's own and bring it to the front. (+8 more)

### Community 7 - "Stroke"
Cohesion: 0.06
Nodes (36): AnnotationStore, ndarray, Half-open index ranges of the contiguous ``True`` regions of ``mask``., An empty stroke carrying the current brush., An ordered collection of strokes, oldest first., The live list; the undo commands operate on it directly., Strokes with the points within ``radius`` of ``center`` rubbed out. Returns…, One painted polyline lying on the surface. (+28 more)

### Community 8 - "GifWriter"
Cohesion: 0.08
Nodes (27): _bayer(), _blocks(), GifWriter, _indices(), _lookup(), palette_of(), ndarray, Path (+19 more)

### Community 9 - "linalg.py"
Cohesion: 0.06
Nodes (54): Quat, Quat4, compose(), euler_to_quat(), look_at(), matrix_to_quat(), normalize(), orthographic() (+46 more)

### Community 10 - "RenderSettings"
Cohesion: 0.04
Nodes (52): EnvironmentMap, An HDRI read and made ready for the renderer. Built off the thread., What the radiance is multiplied by so that :attr:`peak` comes out at one. One…, environment_matrix(), light_rig(), LightRig, ndarray, Which lights are on for a frame and where they point. :func:`light_rig`… (+44 more)

### Community 11 - "Rig"
Cohesion: 0.05
Nodes (53): Buried, What becomes of the part of the armature the model is standing in front of. An…, AutoSkinError, _baked_rest(), _conjugate_gradients(), _CotLaplacian, _envelope_weights(), _Graph (+45 more)

### Community 12 - "OptixDenoiser"
Cohesion: 0.10
Nodes (17): OptixDenoiser, ndarray, ``(h, w, 3)`` linear light in, the same out; guides are ``(h, w, 3)`` too.…, NVIDIA OptiX, reached through the display driver: for now, its AI denoiser.…, load_library(), Optix, OptixError, RuntimeError (+9 more)

### Community 13 - "plane_clusters.py"
Cohesion: 0.04
Nodes (78): _empty(), plane_axes(), PlaneAxes, ndarray, Reading the planes of a form out of the model's own normals. The grid quantiser…, A level with no place in it: nearest direction wins, as before., The planes a model falls into, at every count. Built once per mesh and per…, The best ``count`` planes, or as many as the model supports. A model whose… (+70 more)

### Community 14 - "Armature"
Cohesion: 0.05
Nodes (40): Armature, Bone, Point3, The end that is not ``index``., A graph of nodes and the bones joining them. When it came from a preset the…, The two points a bone runs between, or ``None`` if it dangles., The longest bone, falling back to the span of the nodes themselves., A plausible thickness for a node placed by hand. (+32 more)

### Community 15 - "environment.yml"
Cohesion: 0.40
Nodes (5): numpy, PySide6 and PyOpenGL installed with pip, Python 3.11 from conda-forge, refview conda environment, refview, PySide6 pinned below 6.8

### Community 16 - "ViewerState"
Cohesion: 0.06
Nodes (27): A parenting policy changed: what is shown and how solid may have too., Turn every object the same way; see :meth:`set_object_orientation`. For files…, Turn one object, bringing the marks made on it along. Measurements,…, Carry the measurements, annotations, armature and forms through ``carry``., Take the display unit from the file when the format declares one. Only glTF…, Set the active matcap, or fall back to the built-in one., Have the HDRI at ``path`` read off the thread, and light with it when it lands.…, Light with a map already read -- or with none. (+19 more)

### Community 17 - "Skeleton"
Cohesion: 0.04
Nodes (39): Joint, make_joint(), _matrix16(), _pose_matrices(), ndarray, Whether the pose differs from the rest at all., A copy with the rest translation replaced and the frame kept., A joint at a position in its parent's frame, with no turn of its own. (+31 more)

### Community 18 - "Side"
Cohesion: 0.15
Nodes (16): freeform_landmark(), landmark_key(), paired_landmarks(), The side a landmark key ends in., The key of the landmark across the midline from this one; empty on the midline., A key for a freshly named landmark, and the name it will go by. The key is the…, A landmark the artist has just named, keyed so it does not collide., A freeform's landmarks with each side's twin worked in. A point placed on the… (+8 more)

### Community 19 - "CameraPanel"
Cohesion: 0.15
Nodes (6): CameraPanel, Start editing the selected view's name in place., Jump to a stored view by index., Step to the next or previous stored view, wrapping around., Edits the projection and manages the saved camera positions., test_the_camera_panel_takes_the_clip_planes_in_hand_where_the_fit_left_them()

### Community 20 - "PosePanel"
Cohesion: 0.06
Nodes (22): Assign one or more attributes on an object, remembering the old values.…, SetAttributes, PosePanel, QTreeWidgetItem, The skeleton the panel is about: the selected row's, else the last., Highlight a row, in the tree and in the view., Highlight the row for a joint picked in the view., Run a row's edit once Qt has finished delivering the current signal. (+14 more)

### Community 21 - "mesh_renderer.py"
Cohesion: 0.06
Nodes (25): BodySource, What a body map is worked out from: the meshes, the bones over them, and how., OpenGL rendering layer: shader programs, textures and the scene renderer., OpenGL scene renderer: background, shaded mesh, wireframe, section and paint.…, Say what the skin's body map is to be worked out from; see :mod:`body_regions`.…, ndarray, RuntimeError, Thin wrapper around an OpenGL shader program. (+17 more)

### Community 22 - "PoseTool"
Cohesion: 0.11
Nodes (30): PoseTool, The pose shift that puts joint ``index`` at ``target``, children and all., Turns pulls on joints into pose edits, and clicks into new joints., Where a pulled joint is being pulled to. Across the camera-facing plane through…, app(), _arm(), _event(), _front_camera() (+22 more)

### Community 23 - "test_planes_panel.py"
Cohesion: 0.07
Nodes (25): app(), _names(), panel(), fixture, The Planes panel, where the clay is told which armature to build on. Most of…, It is a reordering of the making, not a structural edit, so an armature derived…, The question in front of this list is what one more step of Detail would buy,…, A session saved with two wires and reopened with one has to come back as… (+17 more)

### Community 24 - "Measurement"
Cohesion: 0.06
Nodes (19): Measurement, MeasurementStore, ndarray, The live list; mutate through the methods below where possible., Append a measurement, auto-naming it when no name is supplied., A straight distance between two points on the model surface., Distance in scene units., One end of the measurement, ``0`` for the start and ``1`` for the end. (+11 more)

### Community 25 - "Camera"
Cohesion: 0.07
Nodes (27): Camera, ndarray, Near/far planes fitted to the scene bounding sphere., The near and far planes this frame: the fitted ones, unless set by hand. A…, Ray through a pixel, as ``(origin, unit direction)``. ``x``/``y`` are Qt widget…, Rays through a batch of pixels, as ``(origins, unit directions)``, ``(N, 3)``…, Project a world point to ``(x, y, ndc_depth)`` in widget pixels., Project ``(N, 3)`` world points to ``(xs, ys, ndc_depths)`` in widget pixels. (+19 more)

### Community 26 - "test_skin.py"
Cohesion: 0.06
Nodes (36): _area(), build_bvh(), ndarray, A bounding-volume hierarchy over triangle boxes, built by the surface-area…, Half the surface area of boxes; nought for an empty (inverted) one., Build the tree over triangle boxes. Returns the triangle order, and per node…, What of the settings a refined skin image can show, as a key. The refinement…, traced_settings_key() (+28 more)

### Community 27 - "SectionPanel"
Cohesion: 0.18
Nodes (6): Turn the cut on or off, for the menu and the keyboard shortcut., Face the plane along the camera, so the cut squares up with the view., Only the settings this cut has a use for. A thickness is what a slab is; the…, Slices the model with a plane and shows the profile at the cut., Write one field; ``arms`` also switches the cut on. Moving the plane is a clear…, SectionPanel

### Community 28 - "clay_lumps"
Cohesion: 0.14
Nodes (20): _box_facings(), clay_lumps(), clay_pieces(), fit_piece(), _frame(), grow_piece(), join_pieces(), piece_bounds() (+12 more)

### Community 29 - "ControlsWindow"
Cohesion: 0.22
Nodes (6): ControlsWindow, QWidget, The window the controls reference is read in. It was a message box, which is…, A scrolled, searchable page of prose., Find the next occurrence, wrapping round the end., Open the controls reference. A message box was the wrong container for this: it…

### Community 30 - "DenoiseService"
Cohesion: 0.08
Nodes (28): DenoiseSettings, atrous(), ndarray, ``(h, w, 3)`` light in, smoothed light out. ``noise`` is the expected error of…, DenoiseRequest, DenoiserInfo, DenoiseService, OidnDenoiser (+20 more)

### Community 31 - "ShadingPanel"
Cohesion: 0.10
Nodes (11): Chooses the shading model and edits its light and surface parameters., Where on the body skin effects appear, and their relative strength., Pick an HDRI from disk and light with it., List the bundled HDRIs, and the one in use if it is from elsewhere., Put the light's numbers back in line with the settings, after a drag or an undo., Freeze the slices the way the camera faces now. The view direction is the one…, Show what this mode is actually lit and shaded by, and hide the rest. A matcap…, ShadingPanel (+3 more)

### Community 32 - "Wires"
Cohesion: 0.08
Nodes (19): QThread, An armature, as the clay reads it: where each length of wire runs. The order…, How many lumps the wire itself asks for., What a cache has to compare to know the wire has not moved., Wires, FilmRecorder, Film, QObject (+11 more)

### Community 33 - "._selected"
Cohesion: 0.09
Nodes (12): QTreeWidgetItem, Run a row's edit once Qt has finished delivering the current signal. Committing…, Write a structural change, detaching the armature from its preset., Remove the selected node, or the whole armature when its row is picked., Run a bone between the row selected now and the node held before it., Join two nodes of one armature, if they are two and they are one armature., The landmarks in the preset's own order, top of the figure down. Placement…, Rebuild the tree from the store, keeping the tool's selection shown. A node… (+4 more)

### Community 34 - "test_plane_clusters.py"
Cohesion: 0.06
Nodes (58): angle_deg(), bent_plate(), cube(), lumpy(), ndarray, parametrize, quad(), Fitting planes to a model's surface rather than only to its normals. What… (+50 more)

### Community 35 - "WakeLock"
Cohesion: 0.17
Nodes (13): Holds sleep off while the window that owns it is the one in front. The class…, WakeLock, Broken, The wake lock: it must ask once, drop once, and never take the viewer down., A backend that writes down what it was asked to do., A platform that refuses, the way an old or locked-down one might., The viewer must open and close normally on a machine that says no., Recorder (+5 more)

### Community 36 - "integrator.py"
Cohesion: 0.12
Nodes (26): jit, camera_ray(), filter_offset(), Primary rays: the pixel filter, the lens, and the two projections. The pixel…, The ray through film position ``(x, y)`` in pixels, top-left origin., cap_normal(), The cut face's normal where a ray met it: the plane it entered through, toward…, CUDA path tracing with the same integrator and film sums as the CPU. Keep the… (+18 more)

### Community 37 - "lights.py"
Cohesion: 0.10
Nodes (33): disc_hit(), env_background(), _env_frame(), env_pdf(), env_radiance(), env_sample(), _env_world(), light_row() (+25 more)

### Community 38 - "Frame"
Cohesion: 0.07
Nodes (26): carried(), _pull_frame(), _push_frame(), Nothing: each row inside the copy is linked on its own., Read a drag's payload back, or ``None`` if it is not one of ours., CustomPanel, _detach(), QFormLayout (+18 more)

### Community 39 - "VideoFormat"
Cohesion: 0.08
Nodes (16): Enum, str, Quality, Turning a sequence of rendered frames into a file someone can play. A film of a…, What an artist should know before picking this one., How hard the encoder is asked to work at keeping the picture., H.264's constant-rate factor, where lower keeps more., MPEG-4's quantiser, 1 (best) to 31. (+8 more)

### Community 40 - "convex.py"
Cohesion: 0.12
Nodes (24): convex_hull(), DegenerateHullError, flat_mesh(), _outward(), _patch_samples(), ndarray, ValueError, Convex solids from points: the hull, a cut through it, and its mesh. A primary… (+16 more)

### Community 41 - "Mesh"
Cohesion: 0.03
Nodes (75): Picking about a hundred times faster, Morton-curve leaf boxes for picking, Move the camera so ``bounds`` fills the view, keeping the direction., Point the camera along ``direction``, measured object-to-eye., build_grid(), GridLines, nice_step(), Reference grids on the three axis planes, fading with distance. A grid gives… (+67 more)

### Community 42 - "frame.py"
Cohesion: 0.08
Nodes (16): FrameBar, framed(), QFormLayout, QPainter, QSize, QWidget, A titled frame that folds away behind its own bar. Every group of controls in…, The mark beside a group's name: filled when open, a ring when shut. It is the… (+8 more)

### Community 43 - "ValueSlider"
Cohesion: 0.07
Nodes (11): _pull_slider(), QSize, QWidget, Re-scale the bar, e.g. once a model's size is known., Put the bar at a value without telling anyone it moved., Grow the bar to take in a value from beyond its end., Set the value the way a hand on the control would., The value the track stands at ``x`` pixels across. (+3 more)

### Community 44 - "gltf_loader.py"
Cohesion: 0.08
Nodes (41): Shift-snapped orbiting (1.1.0), Cross-section tool (1.1.0), Model orientation (1.1.0), Pedestal (1.1.0), Every panel scrolls, Semantic versioning policy, Session format version 4, STL and glTF import (1.1.0) (+33 more)

### Community 45 - "ExportVideoDialog"
Cohesion: 0.09
Nodes (14): even(), ExportVideoDialog, Film, Path, QDialog, QWidget, ``value`` rounded down to a multiple of four. Two would do for H.264, which…, Where an artist says how the film should be written out. Everything on the… (+6 more)

### Community 46 - "trace/skin.py"
Cohesion: 0.13
Nodes (30): body_fetch(), bump(), dome(), _fract32(), hash4(), marks(), Human Skin, as the path tracer shades it: a port of ``render/glsl/skin.glsl``.…, Trilinear, wrapping read of the relief volume at tile coordinates ``q``. (+22 more)

### Community 47 - "landmarks.py"
Cohesion: 0.09
Nodes (28): _Build, _build_arm(), _build_leg(), _build_torso(), _humanoid_bones(), _humanoid_landmarks(), _mid(), mirror_landmarks() (+20 more)

### Community 48 - "Agent Graph-First Instructions"
Cohesion: 0.50
Nodes (3): Query the graph before reading source, Run graphify update after modifying code, Copilot: graph-first repo questions

### Community 49 - "body_regions.py"
Cohesion: 0.14
Nodes (20): band_weights(), bone_weights(), build_body_map(), looks_like_a_figure(), ndarray, Where on the body a point of the skin is, so that the skin can be marked as…, The bones a skeleton's humanoid roles describe, as ``(count, 7)`` rows. Each…, Whether the bones say enough about a body to place its skin by. (+12 more)

### Community 50 - "settings.py"
Cohesion: 0.04
Nodes (63): High Quality shading mode (1.1.0), High Quality without ray tracing, The pedestal is ordinary geometry so it catches the shadow, GridSettings, Which planes carry a grid, how fine it is, and how it fades., Coefficients, What each block of the design matrix counts for, against the normals. A fit…, Whether anything but the normals is being read at all. (+55 more)

### Community 51 - "test_matcap_preview.py"
Cohesion: 0.10
Nodes (31): QPoint, _drag(), _listed(), _matcap_file(), The matcap as its own control, and whether it tells the truth. The disc is only…, Positive rotation moves a feature clockwise, which is the way a drag goes.…, The picture follows the hand, which is the whole reason for the disc., Dragging further than the range goes is not a negative gamma. (+23 more)

### Community 52 - "test_armature.py"
Cohesion: 0.12
Nodes (36): build_humanoid(), Turn placed landmarks into a figure's armature. Anything whose landmarks are…, _figure(), ndarray, The armature graph, the humanoid landmarks and the joints they infer., Every plane through a straight line is as good as every other., The femoral head is in from the ASIS, below it and behind it, by shares of the…, A wire in two halves is not an armature anybody could bend. (+28 more)

### Community 53 - "ArmaturePanel"
Cohesion: 0.05
Nodes (26): ArmaturePanel, QPushButton, QWidget, Arms the armature tool, lists its nodes and runs the guided presets., Add a group below the list rather than to the panel root., The points the preset was built from, and the means to move them. Its own list…, Adopt the viewport's tool, which is where the guided run lives., Reflect the tool state without re-emitting the toggle. (+18 more)

### Community 54 - "paths.py"
Cohesion: 0.08
Nodes (34): available_environments(), available_matcaps(), _bundled_root(), cache_dir(), environment_dir(), image_path(), matcap_dir(), model_dir() (+26 more)

### Community 55 - "test_hotkeys.py"
Cohesion: 0.04
Nodes (45): QKeySequence, Command, HotkeyMap, Any, Which keys do what, as the artist has decided rather than as it ships. A hotkey…, Whether the artist has moved this command off what it ships with., Which command has these keys, if any., Every command with keys on it, declared or not, as id -> keys. (+37 more)

### Community 56 - "FilmExport"
Cohesion: 0.09
Nodes (16): Queue, _Encoder, FilmExport, frame_bytes(), QImage, QObject, An image's pixels, packed tight, whatever padding Qt left on its rows. Qt pads…, The encoding itself, living on a thread of its own. It takes frames off a short… (+8 more)

### Community 57 - "FormsPanel"
Cohesion: 0.05
Nodes (31): FormsPanel, QTreeWidgetItem, Arms the forms tool, runs the guided presets and lists what they built., Adopt the viewport's tool, which is where the guided run lives., Reflect the tool state without re-emitting the toggle., Begin a run against a fresh form: a preset's walk, or a freeform's., Take up the selected freeform again, so more landmarks can go on it. The same…, The freeform the highlighted row belongs to, when no run is on. (+23 more)

### Community 58 - "PlanesPanel"
Cohesion: 0.08
Nodes (22): PlanesPanel, QListWidgetItem, Lay one length of wire earlier or later, as one undoable step., Put the design matrix back the way it reads a figure., Hold the settings a recording is built from still while it runs. A film is a…, Size the scrub slider to the film as it is recorded. The stages arrive one at a…, The line under the scrub handle: which stage, and of how many., Show what this way of working needs, and put the rest away. A setting that does… (+14 more)

### Community 59 - "pose_panel.py"
Cohesion: 0.08
Nodes (34): What to call the joint filling a humanoid slot: ``"knee.L"`` is ``"Knee L"``., role_name(), armature_from_skeleton(), build_humanoid_skeleton(), detail_joints(), humanoid_positions(), humanoid_roles(), looks_humanoid() (+26 more)

### Community 60 - "Progress"
Cohesion: 0.08
Nodes (21): Exception, CancelledError, Progress, What a long piece of work says about itself while it runs, and how it is…, Ask the work to stop at its next report., How far along, 0 to 1, or ``None`` when the work has not said., Whether the work has said how much there is to do., A window onto part of a parent's range; see :meth:`Progress.slice`. (+13 more)

### Community 61 - "auto_skin"
Cohesion: 0.14
Nodes (34): auto_skin(), AutoSkin, bone_segments(), Skin ``mesh`` to ``skeleton``, both given in the same coordinates. The skeleton…, ``names`` with any repeat numbered, since the skin matches joints by name., Every bone as ``(start, end)`` points, and which joint each belongs to. A joint…, What :func:`auto_skin` hands back: the rig, and the joints to keep with it., unique_names() (+26 more)

### Community 62 - "RenderPanel"
Cohesion: 0.12
Nodes (7): _format_bytes(), Sets up and starts path-traced renders., What follows from the settings: the size in pixels, the memory, the notes., Look for the Neural Rendering engine again, as when its folder has changed., RenderPanel, collapsible_group(), A group that starts folded away, shaped like :func:`form_group`. Every group…

### Community 63 - "test_forms.py"
Cohesion: 0.06
Nodes (69): _across(), blend_rings(), build_head(), build_pelvis(), build_ribcage(), fit_plane(), _head_frame(), _HeadFrame (+61 more)

### Community 64 - "application.py"
Cohesion: 0.08
Nodes (25): ArgumentParser, QSplashScreen, Application, _apply_startup_arguments(), build_parser(), _create_splash(), _fitted_title_font(), main() (+17 more)

### Community 65 - "render_frame.py"
Cohesion: 0.11
Nodes (28): Rect, OutputSettings, How large the picture is and how it is saved., clamp_size(), frame_rect(), framed_camera(), memory_estimate(), output_size() (+20 more)

### Community 66 - "_derived"
Cohesion: 0.09
Nodes (25): _kept_laying(), Fresh bones, laid the way the armature was already laying them. The bone list…, The nodes and bones an armature's landmarks now imply. A node's name and…, rebuild(), _derived(), A guess the artist corrects is theirs, and the mirror leaves it alone., The new list is the edit; the old one has to survive to be undone to., Hips, then the ribcage, then the head, then the limbs largest first. This order… (+17 more)

### Community 67 - "PrimaryForm"
Cohesion: 0.06
Nodes (66): PlacedLandmark, One anatomical point the artist put on the model during a guided run., merged(), Several flat meshes as one, or ``None`` when there is nothing to draw., build_form(), built_count(), form_landmark_title(), form_mesh() (+58 more)

### Community 68 - "Preview"
Cohesion: 0.07
Nodes (28): API, ComPtr, DXGI_FORMAT, HRESULT, ID3D11Device, ID3D11DeviceContext, NVSDK_NGX_Handle, NVSDK_NGX_Parameter (+20 more)

### Community 69 - "test_objects.py"
Cohesion: 0.12
Nodes (35): ObjectSettings, What a parent's state means for its children, and how the tools scale. Each is…, Where an object stands relative to its parent: an affine placement. Held as the…, Transform, app(), _key(), _mouse(), _overridden() (+27 more)

### Community 70 - "framebuffer.py"
Cohesion: 0.07
Nodes (16): AccumTarget, ColorTarget, DepthTarget, GeometryTarget, Offscreen render targets used by the high-quality, ghost and smoothing passes.…, A depth-only framebuffer, sampled afterwards as a texture., ``clamp_to_lit`` makes everything outside the map read as unshadowed., A single-channel colour framebuffer, used for the occlusion buffers. (+8 more)

### Community 71 - "test_plane_solids.py"
Cohesion: 0.04
Nodes (113): plane_regions(), Break the surface into patches and merge them back into planes., How finely the model has to be sampled for the lattice it will be read on., A stand-in for ``mesh`` blocked in out of ``planes``, worked from one side. The…, sculpt_mesh(), seed_spacing(), The claim the whole film rests on, asked again with an armature under it: an…, test_the_last_stage_of_a_film_on_a_wire_is_the_form_the_slider_gives() (+105 more)

### Community 72 - "ObjectTool"
Cohesion: 0.12
Nodes (14): _axis_param(), Gizmo, _Grip, ObjectTool, ndarray, The three directions the arms run along, in world space. A move and a turn are…, Where the gizmo for an object at ``world`` falls on screen, or ``None`` if…, Which handle a screen point is over: ``"centre"``, ``"x"``, ``"y"``, ``"z"`` or… (+6 more)

### Community 73 - "PathTraceSettings"
Cohesion: 0.05
Nodes (40): _copy(), PathTracePreset, PathTraceSettings, Keep loaded settings finite and inside what the panel and the tracer allow., A deep copy of nested dataclasses, cheap enough for every render., What a preset sets: how much work a render does, never its size or look., _resolve(), Film (+32 more)

### Community 74 - "ArmatureTool"
Cohesion: 0.06
Nodes (40): LandmarkRef, ArmatureSettings, How the armature is drawn, and how new nodes are placed., ArmatureTool, Handle, ndarray, The landmarks still to place, in order, the current one first., The landmark the artist is being asked for right now. (+32 more)

### Community 75 - "FrameTarget"
Cohesion: 0.10
Nodes (31): FrameTarget, The whole frame, drawn offscreen so it can be smoothed on the way out. A colour…, Draw one frame, then hand a neutral GL state back to the caller.…, gl_context(), fixture, Real GL: several objects drawn at their own solidity, and the grid under them., A square facing the camera, standing a little in front of the grid's wall., _square() (+23 more)

### Community 76 - "load_matcap_pixels"
Cohesion: 0.17
Nodes (21): Color, Charcoal matcap, Terracotta clay matcap, Jade matcap, Steel matcap, Studio white matcap, Wax skin matcap, load_matcap_pixels() (+13 more)

### Community 77 - "test_custom_panels.py"
Cohesion: 0.05
Nodes (30): QMimeData, outline(), QColor, The colours the hand-drawn elements paint with. Kept apart from…, Draw the hairline that separates a control from the panel. One line, the same…, Change the one colour that is not grey, everywhere at once. The hand-painted…, set_accent(), The slider the whole application is set with. One flat bar: the name of the… (+22 more)

### Community 78 - "SectionSettings"
Cohesion: 0.08
Nodes (31): Enum, ndarray, str, Cutting the model open with planes. A section is described by one plane -- an…, Unit plane normal, honouring the flip toggle., The half-spaces the current mode cuts with; empty when disabled., Line segments where ``plane`` cuts ``mesh``, shape ``(n, 2, 3)``. Every…, The direction the section plane faces. (+23 more)

### Community 79 - "core/preferences.py"
Cohesion: 0.11
Nodes (20): _as_kind_of(), _clamp(), equal(), _fill(), FolderPreferences, InterfacePreferences, NavigationPreferences, Any (+12 more)

### Community 80 - "core/environment.py"
Cohesion: 0.06
Nodes (66): direction_to_uv(), dominant_light(), downsized(), EnvironmentLoadError, evaluate_sh(), _exr_rgb(), _halve(), irradiance_sh() (+58 more)

### Community 81 - "NavigationController"
Cohesion: 0.08
Nodes (18): DragMode, NavigationController, Enum, ndarray, Mouse-gesture to camera-motion mapping. Orbiting pivots on the point where the…, Orbit in whole increments of ``step`` degrees from the drag's start., Zoom by wheel notches, keeping the point under the cursor fixed. ``anchor`` is…, Degrees of yaw per pixel, signed by whether the drag is inverted. (+10 more)

### Community 82 - "._apply"
Cohesion: 0.21
Nodes (6): Slot that writes one field of the light settings., Slot that writes one field of the surface settings., Slot that writes one field of the high-quality settings., Slot that writes one field of the pedestal settings., Slot that writes one field of the contour shading settings., Slot that writes one field of the grid settings.

### Community 83 - "._commit_objects"
Cohesion: 0.07
Nodes (19): ObjectsEdit, Snapshot, A copy of ``obj``'s mesh on top of it, made active, as one undo step., Scale ``objects`` so each is the size of the active one, as one undo step. The…, The largest of ``obj``'s three extents as it stands in the world., Re-read how solid each part is drawn, without touching the geometry., An edit to the objects -- a move, a parenting, a removal -- as two snapshots.…, Where everything stands now; the start of a gesture keeps one. (+11 more)

### Community 84 - "test_forms_panel.py"
Cohesion: 0.11
Nodes (30): app(), _click(), panel(), _pending(), _pick(), _place_all(), fixture, The Forms panel: the guided run it drives, and the document it writes. The… (+22 more)

### Community 85 - "ArmatureNode"
Cohesion: 0.10
Nodes (22): ArmatureNode, One joint of the wire: where it is, and how thick the form is there., The thickness a resize drag is asking for: the cursor's reach, in world units., Drop a new node into the middle of a bone, taking its thickness from the ends., The same question in three dimensions, for interpolating along a bone., _share_between(), _chain(), A straight run of nodes one unit apart along +X. (+14 more)

### Community 86 - ".mouseMoveEvent"
Cohesion: 0.13
Nodes (6): Turn the lights by how far the drag has come: across about the vertical, up in…, Apply the drag live, so the artist sees the wire bend as they pull it., Apply the drag live, so the figure re-forms under the cursor., Orbit increment while Shift is held, or 0 for a free orbit., Apply the pull live, so the figure moves under the cursor., Apply the drag live, so the clay re-forms under the cursor.

### Community 87 - "ViewportRenderPreview"
Cohesion: 0.05
Nodes (47): RenderDevice, develop_image(), develop_region(), exposure_scale(), ndarray, quantize_region(), Develop a rectangle of the film into ``out``, ``(h, w, 4)`` float32 display…, Display values to 8-bit RGBA, rounding to nearest. (+39 more)

### Community 88 - "MatcapPanel"
Cohesion: 0.13
Nodes (11): MatcapPanel, Picks the matcap image and tunes how it is sampled., A draggable split: thumbnails above, adjustments below. The gallery is the one…, Rebuild the thumbnail list: the built-in, the ones added, then the folder., Put the matcap on the model into the gallery, if it came from somewhere else.…, The disc was dragged: show the renderer and the numbers what it did., A different matcap: the disc draws whichever one is on the model., Put the numbers back in line with the settings, and redraw the disc. Separate… (+3 more)

### Community 89 - "_Export"
Cohesion: 0.15
Nodes (9): NeuralMask, Where DLSS 5 Neural Rendering may change the picture., The engine's controls for one frame, as its ABI version 6 lays them out. Each…, The engine's controls for a still picture with ``settings``. A still has no…, render_parameters(), RenderParameters, _Export, A function as a DLL exports it: callable, and taking ``argtypes`` and… (+1 more)

### Community 90 - "elements/__init__.py"
Cohesion: 0.07
Nodes (29): QScrollArea, make_switch(), QCheckBox, One dock per panel, with a bar of its own across the top. Every panel is its…, Put a show/hide switch at the left of the bar and return it., A square that is on or off, and is clickable all over. A check box decides…, The square that shows or hides what a panel draws. One is kept on each dock's…, Switch (+21 more)

### Community 91 - "state.py"
Cohesion: 0.04
Nodes (66): AnnotateMode, Enum, str, Freehand annotations painted onto the model surface. A stroke is a polyline of…, What the annotate tool does with a drag. The first three describe the shape a…, BoneLabels, Enum, str (+58 more)

### Community 92 - "RenderWindow"
Cohesion: 0.06
Nodes (25): _push_point(), _push_slider(), _push_swatch(), enhance_key(), What an enhanced picture depends on besides the render: colour and engine…, A render, finished or under way, and everything needed to show and save it., RenderResult, _duration() (+17 more)

### Community 93 - "test_elements.py"
Cohesion: 0.07
Nodes (23): app(), fixture, Copies of controls: what they drive, and what keeps them honest. The contract a…, The original changed without saying so; the copy catches up anyway., A panel taken apart underneath a copy must not take the window with it., Controls that cannot be used take the room of controls that can., Folding is not a lock: switching it on again restores what was there., A matcap has no light to aim, so the Light group goes -- and its space. The… (+15 more)

### Community 94 - "PlaneSettings"
Cohesion: 0.04
Nodes (88): film_key(), What a film depends on. Everything that changes the shape of any stage, and…, Holds the working state between one turn of the sliders and the next.…, The fit these settings ask for, refitting only if it has gone stale. The fit is…, The stand-in these settings ask for, or ``None`` for the model itself., SculptCache, PlaneSettings, Discretisation of the shading normals into the planes of the form. A sculptor… (+80 more)

### Community 95 - "RenderController"
Cohesion: 0.14
Nodes (8): BaseException, QObject, Starts, watches and finishes renders for the Render panel and window., Render ``inputs`` (a :class:`~refview.trace.scene.TraceInputs`), stopping any…, Denoise a render's film now, with the settings as they are., Run DLSS 5 Neural Rendering on a render as it is developed now., Enhance again once the colour or Neural Rendering sliders stop moving., RenderController

### Community 96 - "ReflowLayout"
Cohesion: 0.14
Nodes (9): Orientations, QLayout, QLayoutItem, QRect, Put the items where the packing said, sharing out any room left. A panel is…, Whether an item asked to be given more height than it needs., Lays its items out in as many equal columns as the width allows., ReflowLayout (+1 more)

### Community 97 - "OrientationSettings"
Cohesion: 0.12
Nodes (22): OrientationSettings, A rigid turn from the file's axes to the viewer's Y-up world., Whether the model is used exactly as the file stored it., Path, Turning an imported model the right way up., A Z-up scan and a Y-up sculpt stand in one scene, each read its own way., A tall, thin shape lying along +Z, as a Z-up export would store it., A negative determinant would turn the model inside out. (+14 more)

### Community 98 - "raycast.py"
Cohesion: 0.22
Nodes (12): _cross(), Hit, intersects_bounds(), ndarray, Ray/mesh intersection used by the measuring and annotating tools. The test…, Row-wise cross product, without :func:`numpy.cross`'s axis shuffling., Snap a hit onto the nearest corner of its triangle, when close enough.…, A point where a ray met the mesh surface. (+4 more)

### Community 99 - "FormStore"
Cohesion: 0.18
Nodes (4): FormStore, An ordered, named collection of forms, like the other stores., A name for a new form of this recipe, numbered past any it already has. A form…, test_a_form_store_names_forms_past_the_ones_it_has()

### Community 100 - "clone.py"
Cohesion: 0.06
Nodes (62): QAbstractButton, QLineEdit, QSlider, _begin(), can_clone(), clone(), _clone_button(), _clone_check() (+54 more)

### Community 101 - "jit.py"
Cohesion: 0.19
Nodes (11): _pass(), The built-in denoiser: an edge-avoiding a-trous wavelet filter (Dammertz et al.…, available(), _install_frozen_locator(), kernel(), numba, and how the tracer's kernels are compiled. Every kernel in…, Whether the path tracer can run here., Why it cannot, in words for the Render panel, or ``None`` when it can. (+3 more)

### Community 102 - "Path"
Cohesion: 0.14
Nodes (10): Path, Pick up whatever was last being worked on, if that was asked for. A session…, Write down the session just saved or loaded, for the next start., Write down the model just opened, for when there is no session. This also…, Load a model, reporting failures without tearing down the window. In the…, Read a model file off the window, then hand it to ``adopt`` here., Add a model to the scene beside what is already there., Load a session; in the ``background``, its models are read on a thread first. (+2 more)

### Community 103 - "test_body_regions.py"
Cohesion: 0.29
Nodes (12): _column(), _figure_bones(), ndarray, Where on the body the skin is: bones, height bands, the map, and the settings., A thin column standing from the ground to ``height``., _region(), test_height_bands_follow_the_canon_and_are_soft_at_the_edges(), test_points_go_to_the_region_of_the_nearest_bone_and_blend_between() (+4 more)

### Community 104 - ".mouseReleaseEvent"
Cohesion: 0.08
Nodes (12): Record the finished drag as a single undo step., Record the turn as one undo step., Alt forces the camera gesture, whichever tool is armed., Record the finished gesture: a move, a resize, or a plain click. A press that…, Record the finished drag as one step, or read a press as a selection., Run a bone between two nodes of the same armature., A node moved by hand stops following its landmarks. Recorded as its own step…, Make the object under the cursor the active one. (+4 more)

### Community 105 - "ProgressCard"
Cohesion: 0.19
Nodes (6): _outcome(), ProgressCard, QPainter, One task: its name, its message, its bar, and a cross to stop it. Painted by…, The word a finished card ends on., test_a_card_paints_every_state_it_can_be_in()

### Community 106 - "test_spatial.py"
Cohesion: 0.23
Nodes (12): _grid(), The picking accelerator: it must be fast without changing any answer., A bumpy height field, so rays hit different triangles at different depths., The pruned candidate set must never miss the true intersection., Every parent must enclose its children, or a ray could slip past a leaf., test_a_batch_of_rays_gets_the_same_candidates_as_one_at_a_time(), test_a_ray_that_misses_the_model_is_pruned_away(), test_an_empty_index_returns_no_candidates() (+4 more)

### Community 107 - "skin_detail.py"
Cohesion: 0.16
Nodes (21): burley_marginal(), burley_profile(), cellular(), diffusion_lut(), _fade(), fbm(), ndarray, Procedural skin micro-relief and the pre-integrated diffusion table. Reference… (+13 more)

### Community 108 - "test_tasks.py"
Cohesion: 0.15
Nodes (18): BodyMap, Region weights over the scene, as two RGBA volumes the shader samples by…, app(), fixture, Work run off the window, and the cards that show it running., Turn the event loop until ``until()`` says so, or give up., runner(), _spin() (+10 more)

### Community 109 - "materials.py"
Cohesion: 0.14
Nodes (25): ggx_d(), ggx_eval(), ggx_sample(), material_alpha(), principled_eval(), _principled_parts(), principled_sample(), Surface scattering: the GGX microfacet lobe, Lambert, and the principled blend… (+17 more)

### Community 110 - "DockTitle"
Cohesion: 0.13
Nodes (7): QToolButton, DockTitle, QSize, QWidget, The bar across the top of a dock: a switch, a name and two buttons., As tall as the bar really is. A dock puts the panel directly below its title…, StandardPixmap

### Community 111 - "test_reflow.py"
Cohesion: 0.18
Nodes (17): _block(), _panel(), QLabel, The layout that decides how many columns a panel is. A panel does not know…, A tree or a gallery is worth as much of the dock as is going spare., What the columns are for: the same groups, in less height., The scroll area sizes the panel from this, so it has to be the truth., A column of plain groups sits at the top of a tall panel. (+9 more)

### Community 112 - "Path"
Cohesion: 0.09
Nodes (16): setter, Path, Write the document, and whatever the window says its layout is. The layout…, Write every skin made here beside the session; see :mod:`rig_file`., A file for ``obj`` next to the session, named for both., Lay a session's object records over the objects already open. For the sidecar…, Give ``obj`` what its record says, ``fallback`` standing in for a missing…, Dress ``obj`` in the skin a session says it wore, if it can be read. (+8 more)

### Community 113 - "Task"
Cohesion: 0.10
Nodes (16): Any, BaseException, QObject, QWidget, T, Mark the task over. The runner does this; a begun task's driver does., The function itself, living on the worker thread., Runs work off the GUI thread and keeps the window told. :attr:`started` and… (+8 more)

### Community 114 - "AddItem"
Cohesion: 0.06
Nodes (29): Camera motion is deliberately not undoable, AddItem, Any, Command, Append an item to a document list., Delete the item at ``index``, putting it back in place on undo., Swap the whole contents of a document list. Used for bulk edits -- clearing the…, RemoveItem (+21 more)

### Community 115 - "BookmarkStore"
Cohesion: 0.13
Nodes (7): BookmarkStore, CameraBookmark, A camera pose stored under a name., An ordered list of :class:`CameraBookmark` with cycling support., Index of the most recently recalled bookmark, or ``-1``., Mark a bookmark as the one cycling continues from., test_bookmarks_cycle_and_wrap()

### Community 116 - "refview/__init__.py"
Cohesion: 0.13
Nodes (12): Reference Viewer 3D -- a matcap-shaded OBJ, STL and glTF viewer for sculpting., Read the version from ``pyproject.toml``, bundled or in the source checkout., _read_version(), app(), opened(), fixture, Files arriving from outside: the command line, a drop, or the desktop's "Open…, One offscreen Qt application for the run; see test_film_recorder. (+4 more)

### Community 117 - "sampler.py"
Cohesion: 0.14
Nodes (23): bounce_set(), _direction_numbers(), hash32(), hash_combine(), hash_float(), _laine_karras(), nested_uniform_scramble(), pixel_seed() (+15 more)

### Community 118 - ".paintGL"
Cohesion: 0.17
Nodes (5): Use the same cached visibility test for bones and all point markers., Which part wears the line this frame, and how solid it is, or ``None``. Also…, Hand the renderer the depth grid, or take it away, before a frame., Whether a gesture in the view is moving something right now. What holds the…, The render's size in pixels, as the Render panel sets it for this view.

### Community 119 - ".process"
Cohesion: 0.14
Nodes (14): check_size(), NeuralError, NeuralPoisonedError, RuntimeError, Raise if the engine cannot take a ``width`` by ``height`` picture., Neural Rendering could not be done, and says why., The engine hung or faulted; it is not called again until the application…, Load the engine and check it speaks this module's ABI; binds no GPU yet. (+6 more)

### Community 120 - "ViewportOverlay"
Cohesion: 0.08
Nodes (33): QPointF, project_visible(), project_visible_many(), Handle, ndarray, QColor, QFont, QPainter (+25 more)

### Community 121 - "test_camera.py"
Cohesion: 0.12
Nodes (7): camera(), fixture, parametrize, Camera behaviour: framing, projection round trips and the navigation gestures., A drag applies many small steps, and the pivot barely moves on screen. It is…, test_orbit_keeps_the_pivot_under_the_cursor(), test_zoom_keeps_the_anchor_under_the_cursor()

### Community 122 - "ArmatureStore"
Cohesion: 0.16
Nodes (5): ArmatureStore, An ordered, named collection of armatures, usually holding one. Deliberately…, The live list; the undo commands operate on it directly., Append an empty armature, auto-naming it when no name is supplied., test_an_armature_survives_a_session_round_trip()

### Community 123 - "path_trace.py"
Cohesion: 0.04
Nodes (45): BucketOrder, ClaySettings, ColorSettings, DenoiserBackend, DenoiserDevice, DenoiserQuality, FilmSettings, LensSettings (+37 more)

### Community 124 - "compute_vertex_normals"
Cohesion: 0.04
Nodes (79): STL corner welding, Annotations drawn as widened geometry, core never imports Qt, The cut interior is flooded flat, Every document edit is a command, Three-layer separation: core, render, ui, Measurements drawn in screen space with QPainter, Orthographic extent derived from FOV and distance (+71 more)

### Community 125 - "FakeEngine"
Cohesion: 0.11
Nodes (30): NeuralSettings, NVIDIA DLSS 5 Neural Rendering, run on the developed picture after denoising.…, NeuralBridge, The engine, loaded once, and the calls into it. ``library`` stands in for the…, Look for the engine in ``folder`` (from the preferences), or only where it…, set_engine_dir(), test_the_controller_enhances_after_denoising(), test_the_rendered_viewport_shows_the_enhanced_picture() (+22 more)

### Community 126 - "Landmark"
Cohesion: 0.06
Nodes (28): One convex piece of a form: its hull vertices and outward-wound faces., The hull of the points with its faces bowed out; see :func:`rounded_hull`., The longest side of the box the solid sits in., Whether a point lies inside, or within ``slack`` of the surface., A flat-shaded mesh, every triangle with its own three corners. Corners are not…, Solid, build_freeform(), _centre() (+20 more)

### Community 127 - "Cuda"
Cohesion: 0.13
Nodes (10): Make the CUDA primary context of device ``ordinal`` one the engine accepts. The…, share_cuda_context(), Cuda, CudaError, RuntimeError, The CUDA driver, as much of it as moving a picture to the GPU and back needs.…, The driver, and the primary context of one device., NVIDIA's OptiX AI denoiser, run on the GPU through the driver. The denoiser is… (+2 more)

### Community 128 - "._upload_sculpt"
Cohesion: 0.12
Nodes (7): The armature the clay is to be built on, if one was chosen. Read here rather…, Rebuild the planar stand-in and hand it to the renderer. Cutting a form into…, Cut the stand-in on a thread; see :meth:`_upload_sculpt`., Show the recording as a task, its bar the stages landed so far., The cross on the recording's card: the film is dropped, the switch too., A stage landed: show it if it is the one being looked at., Draw whichever stage of ``film`` the scrub handle is on.

### Community 129 - "._sync_scene"
Cohesion: 0.09
Nodes (10): Cut the mesh with each section plane and expand the result to strokes., The wire changed: redraw it, and re-cut anything built on it. Not mid-drag,…, A skeleton changed: redraw it, and let the skin's body map follow its bones., What the renderer draws: each object as it stands, AutoSmoothed if asked., ``mesh`` shaded by the object's smoothing groups, found once and kept. The…, The whole scene as one mesh, as the planes and the skin tracer read it. The…, Tell the renderer what the skin's body map is made from now., Hand the renderer a re-posed model and nothing else. For the frames of a pose… (+2 more)

### Community 130 - "colour.py"
Cohesion: 0.18
Nodes (18): _aces(), develop(), _encode(), linear_to_display(), _neutral(), From scene light to pixel values: exposure, the view transform, and the…, The sRGB encoding of one linear value, for tests and the panel., Scene-linear rgb to display values in [0, 1]. (+10 more)

### Community 131 - "SurfacePicker"
Cohesion: 0.07
Nodes (27): JointRef, AnnotationSettings, The annotate tool's brush, shared by every stroke it lays down., AnnotateTool, ndarray, Centre and world radius of the eraser, or ``None`` when off the model., Add one freehand point, unless the cursor has barely moved., Project screen-space samples onto the surface, breaking at the misses. (+19 more)

### Community 132 - "ExportLook"
Cohesion: 0.10
Nodes (13): ExportLook, What the frames are to look like, as against what they are of. Laid over the…, Which of the things drawn over the model belong in the frames., ``base`` with this export's choices laid over it., The line burned into the corner of the frame for ``stage``. Counted off the…, FakeViewport, QImage, Pump the event loop until ``done()`` or the clock runs out. (+5 more)

### Community 133 - "Panel"
Cohesion: 0.04
Nodes (52): _draw_glyph(), glyph(), lock_icon(), QColor, QIcon, QPixmap, Small painted icons. Drawing the padlock rather than shipping an image file…, One of the small line drawings above, as an icon. A button whose whole job is… (+44 more)

### Community 134 - "preview"
Cohesion: 0.29
Nodes (7): app(), gallery_settings(), preview(), fixture, The gallery's list on a settings file of the tests' own, empty to begin with., One offscreen Qt application for the run; see test_film_recorder., A disc the size the panel gives it, with settings of its own to write.

### Community 135 - "RegionSource"
Cohesion: 0.18
Nodes (8): _default_profiles(), Enum, str, How much of each skin effect one region gets, relative to its slider., Starting values for skin effects across a generic body., Where the region map comes from., RegionProfile, RegionSource

### Community 136 - "test_skeleton.py"
Cohesion: 0.12
Nodes (30): The model as ``skeleton`` poses it, or ``rest`` itself when it cannot. Linear…, skinned_mesh(), _arm(), ndarray, Skeletons: the joint tree, posing, skinning, and where skeletons come from., The strip as a GLB with a two-joint skin, optionally saved mid-bend., Three joints in a line along +X: shoulder, elbow, wrist., A ribbon of quads along +X from 0 to 2, two vertices per station. (+22 more)

### Community 137 - "Release"
Cohesion: 0.11
Nodes (19): QRunnable, The newest published release, as GitHub describes it., Release, Ask GitHub for the newest release in the background. The startup check is…, _CheckTask, is_skipped(), QObject, QWidget (+11 more)

### Community 138 - "RenderJob"
Cohesion: 0.06
Nodes (29): Film, ndarray, Linear radiance and coverage per pixel, ``(h, w, 4)`` float32, premultiplied., How much of each pixel the model covers, 0 to 1: the alpha without the…, World-space normals of the first surface, unit length where there is one., Distance of the first surface along the view, 0 where there is none., CudaRenderer, Reuse the scene cache's unchanged mesh and environment on camera moves. (+21 more)

### Community 139 - "test_viewport_markers.py"
Cohesion: 0.06
Nodes (39): DepthDrag, draw_rail(), draw_text(), Shared marker appearance, visibility, and constrained depth gestures., A grid across the depth axis, at the depth the point has reached. Returns…, One marker object for endpoints, nodes, landmarks and tool previews., Draw text as a filled outline rather than as glyphs. Qt's OpenGL paint engine…, The screen-space cue for one degree of freedom. A vertical rail that fades out… (+31 more)

### Community 140 - "VideoError"
Cohesion: 0.09
Nodes (19): _encode_arguments(), _encoders(), _FFmpegWriter, _no_window(), ndarray, RuntimeError, An export that could not be written, said in words for the artist., Which encoders this ffmpeg was built with. Asked once, because a build without… (+11 more)

### Community 141 - "abi.py"
Cohesion: 0.18
Nodes (9): FunctionTable, OptixDenoiserGuideLayer, OptixDenoiserLayer, OptixDenoiserOptions, OptixDenoiserParams, OptixDenoiserSizes, OptixDeviceContextOptions, OptixImage2D (+1 more)

### Community 142 - "vec.py"
Cohesion: 0.14
Nodes (6): linear3(), Three-vectors as tuples of floats, for the kernels. numba keeps a tuple of…, ``v`` mirrored about ``n``, both pointing away from the surface., reflect(), srgb_to_linear(), to_local()

### Community 143 - "MatcapPreview"
Cohesion: 0.09
Nodes (16): _clone_preview(), MatcapPreview, _pull_preview(), _push_preview(), QSize, QWidget, A matcap on a sphere, which is also how the matcap is graded., Point the preview at the settings it edits. The object itself, not a copy: this… (+8 more)

### Community 144 - "._picker"
Cohesion: 0.10
Nodes (12): ndarray, Rub out the stroke points under the eraser, live., Take hold of a node, to move it, resize it, or just to select it. This works…, Take hold of a landmark, to move it or just to say which one it is., Object centre, which anchors the plane the orbit pivot lies on., Track whatever the cursor is over, so the overlay can respond., Track the node and bone under the cursor; True when anything changed., Where the active object's gizmo falls on screen, or ``None``. (+4 more)

### Community 145 - "._carrying_a_copy"
Cohesion: 0.11
Nodes (10): opens_as(), Apply a matcap image, reporting unreadable files to the user., Whether the drag is a copy being moved out of a hand-built panel., Whether this drag is a copied control being let go over the model. Dragging a…, Whether a point in the window's own coordinates is on the model., Take a copied control out of whichever hand-built panel holds it., Open a file by what it is: a model, a session, a matcap or an HDRI. The one…, What a file opens as, by its suffix: a model, a session, a matcap or an HDRI. (+2 more)

### Community 146 - "shader_files.py"
Cohesion: 0.21
Nodes (8): _expand(), load_glsl(), Reading the GLSL out of :file:`render/glsl`. Each program's source lives in a…, The source of ``name`` with its includes, constants and defines worked in., _read(), Skin BRDF and bounded-depth light transport, shared by preview and refinement.…, The GLSL on disk: its includes and constants, and that every program is whole., test_includes_constants_and_defines()

### Community 147 - "MarkerVisibility"
Cohesion: 0.18
Nodes (5): MarkerVisibility, Cache surface occlusion by view and position for every kind of marker. The…, Whether the last pass is recent enough to be read instead of repeated., Mark these points as standing in front of the surface, untested. For frames…, Answer for a batch of points at once, ahead of being asked one by one. Every…

### Community 148 - "sample"
Cohesion: 0.16
Nodes (12): grade(), ndarray, QImage, Draw the matcap onto a sphere of ``size`` pixels, graded. Returns ``(size,…, The matcap as a picture, at its own resolution. Square and opaque, with the…, The graded disc at ``side`` pixels, rebuilt only when it has to be. A drag…, Apply the matcap grading to float RGB in 0-1, as the shader does. A…, sample() (+4 more)

### Community 149 - "MeasureTool"
Cohesion: 0.10
Nodes (15): MeasurementSettings, How measurements are drawn and how their lengths are written out., Render a scene-unit length as a labelled display string., MeasureTool, Handle, ndarray, The nearest grabbable endpoint under the cursor, if any. Only unlocked, visible…, Consume a picked point; returns a measurement on the second click. (+7 more)

### Community 150 - "plane_solids.py"
Cohesion: 0.06
Nodes (42): auto_smooth(), A copy of ``mesh`` shaded smooth across every edge gentler than ``degrees``.…, PlaneSet, One level of a fit: the planes the shader is to quantise against. A plane is a…, Film, planes_for(), The stages a form passes through on its way from a block to a figure. The…, The stage at ``index``, clamped to what has actually been recorded. (+34 more)

### Community 151 - "plane_volume.py"
Cohesion: 0.18
Nodes (15): _axes(), encloses(), lattice(), lay_bed(), nearest_surface(), _passes(), Blocking a form in out of its own planes, from the outside or from a core. A…, Read the model onto a lattice, ready for solids to be laid on it. (+7 more)

### Community 152 - "DataTexture"
Cohesion: 0.09
Nodes (12): EnvironmentTextures, The map, the sampling tables, and the uniforms that describe them., Put a map on the card, or take it off; cheap when it is the one already there., Point ``program`` at the map, scaled by ``scale_factor`` on top of the rig's…, DataTexture, ndarray, An RGBA16F 2D texture with clamped edges and mipmapped minification. ``wrap``…, Store a ``(depth, height, width, 4)`` float array. (+4 more)

### Community 153 - "Session"
Cohesion: 0.11
Nodes (21): ObjectRecord, What a session writes down about an object; the mesh itself stays in its file., _coerce(), decode(), encode(), Any, T, Tolerant conversion between dataclasses and plain JSON structures. Sessions… (+13 more)

### Community 154 - "neural.py"
Cohesion: 0.09
Nodes (26): _box_blur(), _complete(), composite(), engine_dir(), feather(), masked(), missing_reason(), NeuralInfo (+18 more)

### Community 155 - ".from_dict"
Cohesion: 0.20
Nodes (6): Return the pose at ``index`` and remember it as the current one., Step forwards or backwards through the list, wrapping around., _distance_or_none(), A clipping distance as a file wrote it, or ``None`` for one left to the fit., test_clip_planes_set_by_hand_override_the_fit_within_reason(), test_serialisation_round_trip()

### Community 156 - "theme.py"
Cohesion: 0.13
Nodes (14): css(), A colour as a style sheet function, for the parts Qt draws., QObject, Making the whole of a switch the part you can press. The theme turns every…, Turns a press anywhere on a switch into a click on it., WholeFaceToggles, apply_dark_theme(), QApplication (+6 more)

### Community 157 - "geometry.py"
Cohesion: 0.10
Nodes (32): _accept(), any_rays(), cast_rays(), clipped(), intersect(), new_stacks(), occluded(), offset_origin() (+24 more)

### Community 158 - ".stage_images"
Cohesion: 0.22
Nodes (6): QOpenGLFramebufferObject, QImage, Lay the overlay -- and the caption, if it was asked for -- on a frame. Painted…, One stage, rendered as it would be exported. For the preview., Render each of ``stages`` offscreen, at the size and look asked for. A…, An offscreen target the frames are drawn into, made once per export.…

### Community 159 - "._turn"
Cohesion: 0.22
Nodes (7): _angle(), QRect, Turn the matcap by the angle the cursor swept about the centre. By angle and…, Where the sphere goes: square, centred, above the legend., The angle of ``point`` about ``centre``, anticlockwise with y upwards., An angle difference brought back into -pi to pi., _wrapped()

### Community 160 - "Workspace"
Cohesion: 0.05
Nodes (30): QDockWidget, QTabBar, PanelDock, A dock that can go anywhere, with :class:`DockTitle` across the top., forget(), Drop every id under a prefix; for a panel that has been thrown away., _number_in(), QMainWindow (+22 more)

### Community 161 - "wakelock.py"
Cohesion: 0.16
Nodes (9): _Backend, _platform_backend(), Keeping the machine awake while the viewer is the window in front. An artist…, The freedesktop screensaver service, which hands back a cookie., The backend for this machine, or a do-nothing one if it cannot be had., A way of asking one platform to stay awake., Ask for sleep to be held off., Withdraw the request. (+1 more)

### Community 162 - "test_workspace_layout.py"
Cohesion: 0.24
Nodes (7): app(), _Plain, fixture, QMainWindow, A layout saved before a panel existed still tabs that panel in with the rest., test_a_new_panel_joins_the_tab_strip_of_an_old_layout(), _window()

### Community 163 - ".split_point"
Cohesion: 0.22
Nodes (7): BoneRef, The nearest bone under the cursor, for showing its length., Where on a bone a click at ``(x, y)`` landed. The share along the bone is read…, How far along a screen-space segment the cursor's nearest point lies., Pixels from the cursor to the segment, or ``None`` if either end is behind., _segment_distance(), _segment_share()

### Community 164 - "Human Skin renderer"
Cohesion: 0.25
Nodes (7): Human Skin renderer, Marks and body regions, Material and transport, Scheduling, precision and compatibility, Surface, The HDRI, Where to change it

### Community 165 - "BodyRegionSettings"
Cohesion: 0.25
Nodes (5): BodyRegionSettings, Where the regions come from, and what each does to the skin effects., One region's multiplier for ``effect`` after another, in :data:`REGIONS` order., Keep loaded settings finite and inside the supported shader domain., test_marks_and_body_regions_write_to_the_material_and_presets_leave_them_alone()

### Community 166 - "ndarray"
Cohesion: 0.18
Nodes (14): block_labels(), block_splits(), blocks(), _cuts(), _hull_air(), ndarray, Which lengths of wire take a lump, in the order they take one., The corners a hull round ``points`` holds that ``points`` do not fill. The hull… (+6 more)

### Community 167 - ".refresh_bookmarks"
Cohesion: 0.25
Nodes (3): QListWidgetItem, Take the planes in hand where the fit left them, or hand them back., Update the projection controls only. The camera changes on every frame of an…

### Community 168 - "._place_armature_node"
Cohesion: 0.33
Nodes (3): Which armature an edit lands in, counting a guided run as binding., Drop a node, or record the landmark a guided run is asking for., A click on a length of wire lengthens the chain rather than branching off it.…

### Community 169 - ".point"
Cohesion: 0.22
Nodes (5): ndarray, Closest surface intersection under the cursor, or ``None``., Surface point under the cursor, optionally snapped to a vertex., Point on the camera-facing plane through ``anchor``. This is where free-…, Screen-to-world scale at a given depth along the view direction.

### Community 170 - "surface_of"
Cohesion: 0.16
Nodes (13): Bed, _flat_mesh(), The gradient of a lattice field, by central differences. Which is the direction…, Drop the loose pieces, keeping the form and anything of its size. A block is a…, Settle the surface into itself, without letting it out of the model. What a…, A mesh that shades every facet flat and every crease as an edge. A vertex on a…, The lattice a form is worked on, and the model read onto it. Everything here…, Which way the model's own surface faces, at every corner. (+5 more)

### Community 171 - "test_trace_bvh.py"
Cohesion: 0.33
Nodes (12): _cast(), _geometry(), The path tracer's tree and rays, against brute force., _rays(), _soup(), _sphere_geometry(), test_a_ghost_is_hit_as_often_as_it_is_solid(), test_nearest_hit_matches_brute_force_on_a_soup() (+4 more)

### Community 172 - "Path tracer"
Cohesion: 0.12
Nodes (15): Colour, Compilation, Denoisers, DLSS 5 Neural Rendering, DLSS Super Resolution, Human Skin, Integrator, Jobs (+7 more)

### Community 173 - "spatial.py"
Cohesion: 0.19
Nodes (11): _morton_order(), ndarray, Spatial index that keeps picking fast on large meshes. Every click, every hover…, Box the leaves up, coarsest level first and the leaves themselves last., Indices that sort ``points`` along a Morton (Z-order) curve. Neighbours on the…, Interleave each 10-bit value with two zero bits, ready to be shifted., Build the index from expanded triangle corners, shape ``(T, 3, 3)``., Triangle indices worth intersecting for this ray, possibly empty. (+3 more)

### Community 174 - ".__init__"
Cohesion: 0.07
Nodes (16): BakeEdit, Command, ndarray, QObject, Write ``obj``'s turn and scale into its mesh, leaving it standing as it is.…, Dressing an object in a skin made for a skeleton, or taking it off. One step…, The 4x4 that takes a point on the old rest mesh onto the new one. A point sits…, An object's rest mesh as a file stores it, so that reading it back comes to… (+8 more)

### Community 175 - "form_group"
Cohesion: 0.11
Nodes (17): QComboBox, QSpinBox, QTreeWidget, _push_combo(), QPushButton, QWidget, A strip of buttons that one form row can show or hide as a unit., _row() (+9 more)

### Community 176 - "raycast_mesh"
Cohesion: 0.18
Nodes (15): Return the closest front- or back-facing hit along the ray, or ``None``., The closest hit along each of a batch of rays, ``None`` where one misses. One…, raycast_many(), raycast_mesh(), fixture, quad(), Ray/mesh intersection and vertex snapping., Two triangles covering the unit square on the z = 0 plane. (+7 more)

### Community 177 - "record"
Cohesion: 0.23
Nodes (12): Work the form stage by stage, handing each one back as it is finished. A…, record(), carve(), _corner_facings(), facings(), fitted_facings(), The form ``directions`` leave of the model, worked one way or the other.…, Twenty-six directions round a cube, for judging how much air a block holds.… (+4 more)

### Community 178 - ".slice"
Cohesion: 0.17
Nodes (11): block_field(), dual_contour(), The surface where ``value`` changes sign, one vertex per lattice cell. Each…, One row of coordinates per axis over ``box``, shaped so they broadcast., The union of the blocks, as a field whose zero is its surface. Each block is…, How far to move, along the directions the planes actually pin down., _rows(), _truncated_solve() (+3 more)

### Community 179 - "write_exr"
Cohesion: 0.31
Nodes (8): ndarray, Path, Writing a render as OpenEXR: the light as it is, and its passes as layers. An…, Write ``layers`` -- ``"RGBA"`` first, then passes by name -- to ``path``.…, Every channel of an EXR by name, as the file groups them; for tests., read_exr_channels(), write_exr(), test_exr_layers_round_trip()

### Community 180 - "Reflow"
Cohesion: 0.30
Nodes (4): QWidget, A widget laid out by :class:`ReflowLayout`, sized to fit its columns. A scroll…, Add a widget at a position, rather than only at the end., Reflow

### Community 181 - "VideoSettings"
Cohesion: 0.09
Nodes (23): ffmpeg_path(), open_writer(), Path, How long the film runs and what it is written as. Everything here is about time…, One stage's hold, in whole milliseconds. The encoders are driven off this…, How many input frames the stage at ``index`` of ``count`` takes. One, except…, How long the stage at ``index`` of ``count`` is held for., How long the whole film runs, in seconds. (+15 more)

### Community 182 - "ndarray"
Cohesion: 0.29
Nodes (3): ndarray, Every node position as ``(n, 3)``., The landmarks as a mapping a preset builder can read.

### Community 183 - "matcap_panel.py"
Cohesion: 0.21
Nodes (14): added_matcaps(), forget_matcap(), Path, QIcon, Matcap selection and colour grading. The grading is done on the matcap itself:…, The matcaps added from outside the folder that are still on disk, newest first.…, Keep ``path`` in the gallery from now on., Take ``path`` out of the gallery; the file itself is left alone. (+6 more)

### Community 184 - ".save_menu"
Cohesion: 0.29
Nodes (3): Path, QMenu, Offer the picture back as a file: as graded here, or as it came. A grading…

### Community 185 - "lzw"
Cohesion: 0.36
Nodes (5): lzw(), The GIF flavour of LZW: variable-width codes, packed low bit first. Straight…, A plain GIF LZW decoder, for testing the encoder against. Deliberately written…, TestLzw, unlzw()

### Community 186 - "ModelPanel"
Cohesion: 0.06
Nodes (18): ModelPanel, QPushButton, QTreeWidgetItem, QWidget, Bind the panel to the viewport's transform tool., Reflect the tool state without re-emitting the toggle., Choose the gesture, from the menu or a key., Rebuild the tree from the store, with the active object current. (+10 more)

### Community 187 - "ui/preferences.py"
Cohesion: 0.11
Nodes (17): current(), forget(), PreferenceStore, QObject, QSettings, _qcolor(), Where the preferences are kept, and what happens when one changes.…, Push the preferences that something in the process holds a copy of.… (+9 more)

### Community 188 - "AnnotatePanel"
Cohesion: 0.21
Nodes (3): AnnotatePanel, Arms the annotate tool and edits the brush it paints with., Reflect the tool state without re-emitting the toggle.

### Community 189 - "ThreadWakeLock"
Cohesion: 0.22
Nodes (4): Hold sleep off, or stop holding it, whichever is not already true., Drop the request, if one is out. Safe to call more than once., Holds sleep off from a thread of its own, for as long as some work runs. For a…, ThreadWakeLock

### Community 190 - "test_render_panel.py"
Cohesion: 0.14
Nodes (7): app(), _grey_result(), panel(), fixture, The Render panel and the Render window, offscreen., test_dlss_restores_normal_preview_on_failure(), test_the_render_window_shows_and_saves_the_neural_pass()

### Community 191 - "release.yml"
Cohesion: 0.47
Nodes (5): Publish job creates the GitHub release, PyInstaller build from packaging/refview.spec, Release triggered by a v* tag, Windows, Intel macOS and Apple Silicon matrix, Tag-driven desktop releases

### Community 192 - ".__init__"
Cohesion: 0.09
Nodes (11): _plain(), QAction, Open the preferences, on one group when the menu asked for one., Push the preferences that this window's own parts hold a copy of. The store has…, Put the docks and the hand-built panels back where they were. Unless the artist…, A menu entry's text as a name: no accelerator ampersand, no trailing dots., Give each panel a dock of its own, tabbed together on the right. Each panel can…, Which panels are open, and the panels the artist builds. Rebuilt every time it… (+3 more)

### Community 193 - "ui/hotkeys.py"
Cohesion: 0.04
Nodes (75): QKeySequenceEdit, QShortcut, _asked(), caption_for(), element_id(), _from_id(), lookup(), _named_after() (+67 more)

### Community 194 - "test_contour_shading.py"
Cohesion: 0.29
Nodes (5): parametrize, The contour shading mode: slices across the form, read off it like a map., test_a_custom_direction_is_normalised_and_an_empty_one_falls_back(), test_the_density_floor_keeps_the_spacing_finite(), test_the_slices_face_the_way_that_was_asked()

### Community 195 - "GPU rendering and DLSS on Windows"
Cohesion: 0.33
Nodes (5): 1. Set up the viewer and CUDA, 2. Build DLSS Super Resolution (optional), 3. Launch and verify, GPU rendering and DLSS on Windows, Troubleshooting

### Community 196 - "test_the_disc_samples_where_the_shader_would"
Cohesion: 0.33
Nodes (6): parametrize, ``sampleMatcap``, transcribed from the GLSL, for a camera down +z. Deliberately…, The mapping :func:`sample` uses, for one normal rather than a grid., _shader_uv(), test_the_disc_samples_where_the_shader_would(), _widget_uv()

### Community 197 - "GuideRun"
Cohesion: 0.40
Nodes (3): GuideRun, Begin a preset run against an armature already in the store., A guided preset part-way through. The index walks the preset's own list rather…

### Community 200 - "ViewportMenu"
Cohesion: 0.23
Nodes (5): MenuEditor, QDialog, QMenu, The viewport's ordered selection of existing menu actions., ViewportMenu

### Community 201 - "FormTool"
Cohesion: 0.07
Nodes (27): FormLandmarkRef, FormSettings, How the forms are drawn, and how their landmarks are placed., FormRun, FormTool, ndarray, Begin a run against a form already in the store., The landmarks still to place, in order, the current one first. (+19 more)

### Community 202 - "_shifts"
Cohesion: 0.25
Nodes (8): _balloon(), close_gaps(), outside_points(), Fill the slots the lumps leave between them, without taking clay away. The…, Grow or shrink a solid by ``reach`` cells, one axis at a time. A separable…, Where the model stops: the corners just outside ``room``. ``(n, 3)``. Only the…, The pair of slices that read a lattice ``span`` cells over along ``axis``., _shifts()

### Community 203 - "ColorButton"
Cohesion: 0.05
Nodes (26): _clone_point(), _clone_swatch(), CloneGesture, Link, _pull_point(), _pull_swatch(), _Pulse, QObject (+18 more)

### Community 204 - "stone_field"
Cohesion: 0.25
Nodes (8): block_bounds(), coarse_bounds(), point_support(), The union of the blocks a labelling cuts the model into, and its facings. Stone…, The index range each block covers. ``(count, 3)`` lows and highs, inclusive. A…, Those ranges, read on the fine lattice the coarse one stands for., The same, read off the model's own surface rather than off the lattice. Which…, stone_field()

### Community 205 - "_WindowsBackend"
Cohesion: 0.25
Nodes (5): ``SetThreadExecutionState``: a flag on this thread, not a handle. The flags…, _WindowsBackend, skipif, The flag the viewer sets is the one Windows reports back afterwards., test_windows_really_sets_the_execution_state()

### Community 207 - "_MacBackend"
Cohesion: 0.33
Nodes (3): c_void_p, _MacBackend, An IOKit power assertion, held by id until it is released.

### Community 209 - ".column_of"
Cohesion: 0.25
Nodes (3): How many columns this layout would break into at ``width``., Which column a widget currently sits in, or -1 if it is not laid out., How many columns the widget is currently broken into.

### Community 212 - ".install"
Cohesion: 0.29
Nodes (6): QApplication, Put the rule in place for every switch in the application., The theme makes a check box a button; Qt still thinks it is a tick box. Left…, Alt and a drag copies a control; that gesture must reach its own filter., test_a_switch_answers_a_press_anywhere_on_its_face(), test_alt_is_left_alone_so_a_switch_can_still_be_copied()

### Community 214 - "sample_count"
Cohesion: 0.50
Nodes (3): How many samples the framebuffer bound right now is drawing with. One where…, sample_count(), How many samples this view is really drawing with, or ``None``. Asked of GL…

### Community 216 - "MeshBuffers"
Cohesion: 0.06
Nodes (18): bind_default(), current_framebuffer(), The framebuffer object bound right now -- Qt's, in a widget., Restore a framebuffer captured with :func:`current_framebuffer`., _ghost_depth_range(), MeshBuffers, Vertex/index buffers for one mesh, bound through a single VAO., Forget the contents without releasing the buffer objects. (+10 more)

### Community 219 - "_height_of"
Cohesion: 0.40
Nodes (3): _height_of(), QSize, How tall an item needs to be once it has been given ``width``.

### Community 222 - "_back_inside"
Cohesion: 0.50
Nodes (4): _back_inside(), Read lattice fields at places between their corners, straight-line. Nearest-…, Put anything that has drifted out of the model back onto its surface. One…, _read_at()

### Community 223 - "kept_off"
Cohesion: 0.50
Nodes (4): kept_off(), Which points lie in the sleeve a length of wire declares round itself. The wire…, Which material lies under a length of wire that is to take no clay. Turning a…, within_sleeve()

### Community 224 - "_wire_frame"
Cohesion: 0.50
Nodes (4): _perpendicular(), Two unit directions across ``along``, neither of them near it., Which three ways a lump laid along a wire runs. Columns, thinnest first. The…, _wire_frame()

### Community 230 - "app"
Cohesion: 0.67
Nodes (3): app(), fixture, One offscreen Qt application for the run; see test_film_recorder.

## Knowledge Gaps
- **46 isolated node(s):** `refview`, `FunctionTable`, `OptixDenoiserOptions`, `OptixDenoiserGuideLayer`, `OptixDenoiserLayer` (+41 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Mesh` connect `Mesh` to `SceneObject`, `trace/scene.py`, `ExportLook`, `RegionSource`, `test_skeleton.py`, `RenderSettings`, `Rig`, `test_viewport_markers.py`, `plane_clusters.py`, `ViewerState`, `Skeleton`, `mesh_renderer.py`, `plane_solids.py`, `plane_volume.py`, `PoseTool`, `Session`, `test_skin.py`, `Wires`, `test_plane_clusters.py`, `BodyRegionSettings`, `convex.py`, `surface_of`, `test_trace_bvh.py`, `gltf_loader.py`, `.__init__`, `raycast_mesh`, `body_regions.py`, `settings.py`, `record`, `auto_skin`, `PrimaryForm`, `test_objects.py`, `test_plane_solids.py`, `FormTool`, `FrameTarget`, `SectionSettings`, `ViewportRenderPreview`, `MeshBuffers`, `state.py`, `PlaneSettings`, `OrientationSettings`, `raycast.py`, `FormStore`, `Path`, `test_body_regions.py`, `test_spatial.py`, `test_tasks.py`, `Path`, `compute_vertex_normals`, `Landmark`?**
  _High betweenness centrality (0.166) - this node is a cross-community bridge._
- **Why does `Viewport` connect `Viewport` to `._upload_sculpt`, `._sync_scene`, `test_preferences.py`, `SurfacePicker`, `ExportLook`, `trace/scene.py`, `MainWindow`, `test_viewport_markers.py`, `ViewerState`, `._picker`, `MeasureTool`, `plane_solids.py`, `PoseTool`, `.stage_images`, `Wires`, `._place_armature_node`, `ExportVideoDialog`, `FilmExport`, `.__init__`, `PrimaryForm`, `test_objects.py`, `._active_changed`, `.film`, `ObjectTool`, `FormTool`, `ArmatureTool`, `NavigationController`, `._place_form_landmark`, `.mouseMoveEvent`, `ViewportRenderPreview`, `MeshBuffers`, `sample_count`, `state.py`, `.mouseReleaseEvent`, `.paintGL`, `ViewportOverlay`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Why does `ViewerState` connect `ViewerState` to `test_preferences.py`, `SurfacePicker`, `SceneObject`, `Panel`, `MainWindow`, `Viewport`, `test_viewport_markers.py`, `Armature`, `Skeleton`, `CameraPanel`, `PoseTool`, `test_planes_panel.py`, `Measurement`, `Session`, `ShadingPanel`, `Wires`, `test_workspace_layout.py`, `BodyRegionSettings`, `.__init__`, `body_regions.py`, `test_matcap_preview.py`, `pose_panel.py`, `auto_skin`, `test_render_panel.py`, `.__init__`, `PrimaryForm`, `test_objects.py`, `test_custom_panels.py`, `._commit_objects`, `test_forms_panel.py`, `ViewportRenderPreview`, `MatcapPanel`, `state.py`, `RenderWindow`, `test_elements.py`, `RenderController`, `OrientationSettings`, `test_body_regions.py`, `Path`, `Task`, `ViewportOverlay`, `compute_vertex_normals`, `FakeEngine`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Are the 60 inferred relationships involving `Mesh` (e.g. with `AutoSkin` and `AutoSkinError`) actually correct?**
  _`Mesh` has 60 INFERRED edges - model-reasoned connections that need verification._
- **Are the 14 inferred relationships involving `ViewerState` (e.g. with `MainWindow` and `OverlayParts`) actually correct?**
  _`ViewerState` has 14 INFERRED edges - model-reasoned connections that need verification._
- **Are the 21 inferred relationships involving `Viewport` (e.g. with `_Encoder` and `ExportLook`) actually correct?**
  _`Viewport` has 21 INFERRED edges - model-reasoned connections that need verification._
- **Are the 5 inferred relationships involving `Camera` (e.g. with `BookmarkStore` and `CameraBookmark`) actually correct?**
  _`Camera` has 5 INFERRED edges - model-reasoned connections that need verification._