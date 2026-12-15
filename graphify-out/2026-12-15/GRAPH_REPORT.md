# Graph Report - reference-viewer  (2026-12-15)

## Corpus Check
- 231 files · ~684,775 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 7114 nodes · 16684 edges · 222 communities (216 shown, 6 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 892 edges (avg confidence: 0.59)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3d068c49`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- SettingsWindow
- test_preferences.py
- main_window.py
- Viewport
- SceneObject
- trace/scene.py
- MainWindow
- Stroke
- GifWriter
- core/camera.py
- RenderSettings
- autoskin.py
- OptixDenoiser
- plane_axes
- Armature
- Viewer tools
- ViewerState
- Skeleton
- symbol_button
- CameraPanel
- PosePanel
- ShaderProgram
- PoseTool
- test_planes_panel.py
- MeasurePanel
- Camera
- test_skin.py
- SectionPanel
- plane_volume.py
- ControlsWindow
- DenoiseService
- ShadingPanel
- .start
- SetAttributes
- test_plane_clusters.py
- WakeLock
- integrator.py
- lights.py
- Frame
- film_export.py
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
- core/__init__.py
- test_matcap_preview.py
- test_armature.py
- ArmaturePanel
- paths.py
- HotkeyMap
- FilmExport
- FormsPanel
- PlanesPanel
- pose_panel.py
- Progress
- auto_skin
- form_group
- test_forms.py
- application.py
- _wires
- Rig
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
- test_hotkeys.py
- HotkeyBinder
- test_forms_panel.py
- naming.py
- .mouseMoveEvent
- ViewportRenderPreview
- MatcapPanel
- _Export
- workspace.py
- test_session.py
- RenderWindow
- test_elements.py
- PlaneSettings
- RenderController
- ReflowLayout
- step
- windows
- FormStore
- clone.py
- jit.py
- Path
- test_body_regions.py
- .mouseReleaseEvent
- MeasurementStore
- test_spatial.py
- lumpy
- test_tasks.py
- materials.py
- DockTitle
- test_reflow.py
- .source_mesh
- Task
- AddItem
- BookmarkStore
- test_open_files.py
- sampler.py
- .paintGL
- neural.py
- ViewportOverlay
- test_camera.py
- ArmatureStore
- path_trace.py
- compute_vertex_normals
- test_trace_neural.py
- forms.py
- Cuda
- ._upload_sculpt
- ._sync_scene
- colour.py
- AnnotateTool
- ExportLook
- Panel
- preview
- BodyRegionSettings
- test_skeleton.py
- UpdateChecker
- RenderJob
- SurfacePicker
- VideoError
- abi.py
- vec.py
- MatcapPreview
- ._picker
- ._carrying_a_copy
- shader_files.py
- MarkerVisibility
- ._built
- viewport.py
- plane_solids.py
- test_trace_jit.py
- mesh_renderer.py
- state.py
- NeuralService
- Projection
- palette.py
- geometry.py
- .stage_images
- ._turn
- Workspace
- wakelock.py
- test_workspace_layout.py
- engine_dir
- Human Skin renderer
- icons.py
- test_navigation.py
- KeyBox
- ._place_armature_node
- Hit
- _clone_preview
- test_trace_integrator.py
- Path tracer
- spatial.py
- SkinEdit
- ._build
- raycast_mesh
- cube
- vertex_weights
- write_exr
- Reflow
- VideoSettings
- ._add_skeleton
- TriangleIndex
- .bone_at
- SculptCache
- ModelPanel
- PreferenceStore
- AnnotatePanel
- ThreadWakeLock
- test_render_panel.py
- .choose
- ._menu_action
- ui/hotkeys.py
- test_contour_shading.py
- .refresh_list
- test_the_disc_samples_where_the_shader_would
- GuideRun
- ._active_changed
- .film
- ViewportMenu
- FormRun
- plane_count
- _AxisBox
- test_typing_past_the_geometry_slider_buys_a_finer_lattice_and_nothing_else
- _WindowsBackend
- .plane_span_deg
- _MacBackend
- coarse_lattice
- .column_of
- gpu.py
- ._place_form_landmark
- .install
- HotkeyDialog
- sample_count
- .new_armature
- coarse_lattice
- .with_landmark_at
- quad
- _height_of
- app

## God Nodes (most connected - your core abstractions)
1. `Mesh` - 250 edges
2. `ViewerState` - 204 edges
3. `Viewport` - 167 edges
4. `Camera` - 115 edges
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

## Communities (222 total, 6 thin omitted)

### Community 0 - "SettingsWindow"
Cohesion: 0.14
Nodes (11): The preferences as they stand. Treat as read-only; use :meth:`set`., QWidget, Fill in the groups. A switch with nothing to put in the caption column is given…, Every command with its keys, each key a box that takes one keystroke. The list…, The one button that is not a preference, and what the window is for., Say what the view is really drawing with, beside what was asked for. A sample…, Put one field back into the store, which applies and saves it., Pull every control back into line with the store. Run when the window is built,… (+3 more)

### Community 1 - "test_preferences.py"
Cohesion: 0.10
Nodes (26): Preferences, Everything above, in one object, which is what gets saved and applied., Read preferences back, keeping whatever makes sense and no less. A field that…, What the artist prefers: kept apart from the document, and acted upon. Two…, An external drive that is not plugged in is not an empty gallery., Restore Defaults, or a copy of one of these controls in another panel., A store of its own, and the application put back the way it was found.…, The font size is a string; everything beside it still arrives. (+18 more)

### Community 2 - "main_window.py"
Cohesion: 0.08
Nodes (43): check_for_update(), fetch_latest_release(), is_newer(), _macos_root_certificates(), _padded(), parse_version(), RuntimeError, Ask GitHub whether a newer release exists. The check is deliberately small and… (+35 more)

### Community 3 - "Viewport"
Cohesion: 0.06
Nodes (15): QOpenGLWidget, Free every GL object while the owning context is still current., Arm one tool, disarming the rest. Only one gesture can own the left button, so…, Drop whatever gesture is half-finished, without disarming the tool., One of the renderer's :data:`~refview.render.mesh_renderer.ANTIALIASING_MODES`., Renders the scene and turns mouse gestures into camera and tool actions., Slide the view so a point sits at the centre, keeping the angle., The gesture a key press chooses, if the transform tool is armed to hear it. (+7 more)

### Community 4 - "SceneObject"
Cohesion: 0.06
Nodes (23): ObjectSettings, ObjectStore, ndarray, Snapshot, An angle in (-180, 180], with the floating-point dust brushed off., What a parent's state means for its children, and how the tools scale. Each is…, One model in the scene. Three meshes are kept, as the viewer kept them when…, Drop the derived meshes, after the rest mesh has been replaced. (+15 more)

### Community 5 - "trace/scene.py"
Cohesion: 0.06
Nodes (60): IntEnum, filter_table(), ndarray, The inverse cumulative distribution of a separable filter, as offsets in…, empty_geometry(), flatten(), Geometry, NamedTuple (+52 more)

### Community 6 - "MainWindow"
Cohesion: 0.04
Nodes (24): MainWindow, QMainWindow, The document this window edits., Keep the menu entry agreeing with the panel's own checkbox., Put every panel button and menu entry where the tools now stand. Only one tool…, Swap between the eraser and the drawing mode it was called from., Path-trace the view, at the Render panel's size, into the Render window., Open the preferences, on one group when the menu asked for one. (+16 more)

### Community 7 - "Stroke"
Cohesion: 0.05
Nodes (39): AnnotationStore, ndarray, Half-open index ranges of the contiguous ``True`` regions of ``mask``., An ordered collection of strokes, oldest first., The live list; the undo commands operate on it directly., Strokes with the points within ``radius`` of ``center`` rubbed out. Returns…, One painted polyline lying on the surface., Normals padded to match the points, so callers can zip them freely. (+31 more)

### Community 8 - "GifWriter"
Cohesion: 0.07
Nodes (32): _bayer(), _blocks(), GifWriter, _indices(), _lookup(), lzw(), palette_of(), ndarray (+24 more)

### Community 9 - "core/camera.py"
Cohesion: 0.06
Nodes (52): Quat, Quat4, Interactive camera model driving both perspective and orthographic views., compose(), euler_to_quat(), look_at(), matrix_to_quat(), normalize() (+44 more)

### Community 10 - "RenderSettings"
Cohesion: 0.04
Nodes (54): Everything the viewport needs in order to draw a frame., How solid the model is drawn, 1.0 unless it is being ghosted., RenderSettings, bind_default(), current_framebuffer(), The framebuffer object bound right now -- Qt's, in a widget., Restore a framebuffer captured with :func:`current_framebuffer`., light_view_projection() (+46 more)

### Community 11 - "autoskin.py"
Cohesion: 0.09
Nodes (29): _baked_rest(), _conjugate_gradients(), _CotLaplacian, _envelope_weights(), _Graph, _heat_weights(), _joint_distances(), _nearest_weights() (+21 more)

### Community 12 - "OptixDenoiser"
Cohesion: 0.10
Nodes (18): OptixDenoiser, ndarray, NVIDIA's OptiX AI denoiser, run on the GPU through the driver. The denoiser is…, ``(h, w, 3)`` linear light in, the same out; guides are ``(h, w, 3)`` too.…, NVIDIA OptiX, reached through the display driver: for now, its AI denoiser.…, load_library(), Optix, OptixError (+10 more)

### Community 13 - "plane_axes"
Cohesion: 0.11
Nodes (29): plane_axes(), Split the mesh's normals into planes, keeping every count on the way., cube(), ndarray, Fitting planes to a model's own normals. The properties that matter are not…, Sampling is strided, not random, so a session reopens looking the same., Asking a flat plate for eight planes gets its one, not eight copies., The renderer reads an empty set as "leave the normals alone". (+21 more)

### Community 14 - "Armature"
Cohesion: 0.04
Nodes (61): Armature, ArmatureNode, Bone, ndarray, The end that is not ``index``., A graph of nodes and the bones joining them. When it came from a preset the…, Every node position as ``(n, 3)``., The two points a bone runs between, or ``None`` if it dangles. (+53 more)

### Community 15 - "Viewer tools"
Cohesion: 0.05
Nodes (42): Annotating, Armature, Camera, Cross-section, Forms, Grid, Hotkeys, Matcap controls (+34 more)

### Community 16 - "ViewerState"
Cohesion: 0.04
Nodes (49): Qt user interface: the viewport widget, the panels and the main window., ObjectsEdit, ndarray, Snapshot, A copy of ``obj``'s mesh on top of it, made active, as one undo step., Scale ``objects`` so each is the size of the active one, as one undo step. The…, The largest of ``obj``'s three extents as it stands in the world., A parenting policy changed: what is shown and how solid may have too. (+41 more)

### Community 17 - "Skeleton"
Cohesion: 0.05
Nodes (34): Joint, _matrix16(), _pose_matrices(), ndarray, Whether the pose differs from the rest at all., A copy with the rest translation replaced and the frame kept., A tree -- or a forest -- of joints and the pose they stand in., Every joint, parents before children. A file may list a child before its… (+26 more)

### Community 18 - "symbol_button"
Cohesion: 0.09
Nodes (19): QTreeWidget, _NameOnlyDelegate, QPushButton, QStyledItemDelegate, QWidget, Allows in-place editing of the name column only., Add a group below the list rather than to the panel root., The points the preset was built from, and the means to move them. Its own list… (+11 more)

### Community 19 - "CameraPanel"
Cohesion: 0.11
Nodes (9): CameraPanel, QListWidgetItem, Take the planes in hand where the fit left them, or hand them back., Update the projection controls only. The camera changes on every frame of an…, Start editing the selected view's name in place., Jump to a stored view by index., Step to the next or previous stored view, wrapping around., Edits the projection and manages the saved camera positions. (+1 more)

### Community 20 - "PosePanel"
Cohesion: 0.07
Nodes (16): PosePanel, QTreeWidgetItem, The skeleton the panel is about: the selected row's, else the last., Highlight a row, in the tree and in the view., Highlight the row for a joint picked in the view., Run a row's edit once Qt has finished delivering the current signal., Arms the pose tool, lists the joints and poses the selected one., Adopt the viewport's tools: the pose tool, and the armature's for its selection. (+8 more)

### Community 21 - "ShaderProgram"
Cohesion: 0.14
Nodes (7): ndarray, RuntimeError, Raised when a shader fails to compile or link., Upload a row-major numpy 4x4, transposing for GL's column-major., Compiles a vertex/fragment pair and caches its uniform locations. Uniform…, ShaderError, ShaderProgram

### Community 22 - "PoseTool"
Cohesion: 0.09
Nodes (33): PoseTool, The pose shift that puts joint ``index`` at ``target``, children and all., Turns pulls on joints into pose edits, and clicks into new joints., Where a click at ``(x, y)`` would put a new joint., Where a pulled joint is being pulled to. Across the camera-facing plane through…, app(), _arm(), _event() (+25 more)

### Community 23 - "test_planes_panel.py"
Cohesion: 0.07
Nodes (25): app(), _names(), panel(), fixture, The Planes panel, where the clay is told which armature to build on. Most of…, It is a reordering of the making, not a structural edit, so an armature derived…, The question in front of this list is what one more step of Detail would buy,…, A session saved with two wires and reopened with one has to come back as… (+17 more)

### Community 24 - "MeasurePanel"
Cohesion: 0.10
Nodes (12): MeasurePanel, _NameOnlyDelegate, QStyledItemDelegate, QTreeWidgetItem, Reflect the tool state without re-emitting the toggle., Rebuild the tree from the store, preserving the selected row., Commit a renamed or re-checked row, if anything actually changed., Run a row's edit once Qt has finished delivering the current signal. Committing… (+4 more)

### Community 25 - "Camera"
Cohesion: 0.07
Nodes (23): Camera, ndarray, Near/far planes fitted to the scene bounding sphere., The near and far planes this frame: the fitted ones, unless set by hand. A…, Ray through a pixel, as ``(origin, unit direction)``. ``x``/``y`` are Qt widget…, Rays through a batch of pixels, as ``(origins, unit directions)``, ``(N, 3)``…, Project a world point to ``(x, y, ndc_depth)`` in widget pixels., Project ``(N, 3)`` world points to ``(xs, ys, ndc_depths)`` in widget pixels. (+15 more)

### Community 26 - "test_skin.py"
Cohesion: 0.05
Nodes (53): burley_marginal(), burley_profile(), cellular(), diffusion_lut(), _fade(), fbm(), ndarray, Procedural skin micro-relief and the pre-integrated diffusion table. Reference… (+45 more)

### Community 27 - "SectionPanel"
Cohesion: 0.16
Nodes (7): Cross-section tool (1.1.0), Turn the cut on or off, for the menu and the keyboard shortcut., Face the plane along the camera, so the cut squares up with the view., Only the settings this cut has a use for. A thickness is what a slab is; the…, Slices the model with a plane and shows the profile at the cut., Write one field; ``arms`` also switches the cut on. Moving the plane is a clear…, SectionPanel

### Community 28 - "plane_volume.py"
Cohesion: 0.04
Nodes (113): _axes(), _back_inside(), _balloon(), Bed, block_bounds(), block_field(), block_labels(), block_splits() (+105 more)

### Community 29 - "ControlsWindow"
Cohesion: 0.22
Nodes (6): ControlsWindow, QWidget, The window the controls reference is read in. It was a message box, which is…, A scrolled, searchable page of prose., Find the next occurrence, wrapping round the end., Open the controls reference. A message box was the wrong container for this: it…

### Community 30 - "DenoiseService"
Cohesion: 0.07
Nodes (36): DenoiserDevice, DenoiseSettings, Where Open Image Denoise runs., atrous(), ndarray, ``(h, w, 3)`` light in, smoothed light out. ``noise`` is the expected error of…, DenoiseRequest, DenoiserInfo (+28 more)

### Community 31 - "ShadingPanel"
Cohesion: 0.09
Nodes (13): Chooses the shading model and edits its light and surface parameters., Slot that writes one field of the light settings., Pick an HDRI from disk and light with it., List the bundled HDRIs, and the one in use if it is from elsewhere., Put the light's numbers back in line with the settings, after a drag or an undo., Slot that writes one field of the surface settings., Slot that writes one field of the high-quality settings., Slot that writes one field of the pedestal settings. (+5 more)

### Community 32 - ".start"
Cohesion: 0.10
Nodes (12): QThread, Film, QObject, The film being recorded, or the last one finished., The film already held for ``key``, if there is one., Stop any recording in flight and forget what it was making. The thread is asked…, Begin recording, abandoning whatever was being recorded before., Let every thread finish, for shutdown. The only place waiting is the right… (+4 more)

### Community 33 - "SetAttributes"
Cohesion: 0.14
Nodes (8): Any, Assign one or more attributes on an object, remembering the old values.…, SetAttributes, QTreeWidgetItem, Run a row's edit once Qt has finished delivering the current signal. Committing…, Record an edit the viewport's tool worked out., Join two nodes of one armature, if they are two and they are one armature., Commit a renamed or re-checked row, if anything actually changed.

### Community 34 - "test_plane_clusters.py"
Cohesion: 0.17
Nodes (20): parametrize, Fitting planes to a model's surface rather than only to its normals. What…, The reason for reading where the surface is and not only which way. Both faces…, Merging back from patches is a hierarchy, so the cuts of it nest. This is what…, Every plane of a level as a hashable whole: direction, place and offset., Nothing is seeded at random, so a session reopens looking the same., The renderer reads an empty set as "leave the normals alone"., The shader has to put a fragment into that frame before it can look up which… (+12 more)

### Community 35 - "WakeLock"
Cohesion: 0.17
Nodes (13): Holds sleep off while the window that owns it is the one in front. The class…, WakeLock, Broken, The wake lock: it must ask once, drop once, and never take the viewer down., A backend that writes down what it was asked to do., A platform that refuses, the way an old or locked-down one might., The viewer must open and close normally on a machine that says no., Recorder (+5 more)

### Community 36 - "integrator.py"
Cohesion: 0.10
Nodes (39): camera_ray(), filter_offset(), Primary rays: the pixel filter, the lens, and the two projections. The pixel…, The ray through film position ``(x, y)`` in pixels, top-left origin., cap_normal(), intersect(), offset_origin(), The nearest hit along a unit ray: ``(triangle, distance, u, v)``. ``triangle``… (+31 more)

### Community 37 - "lights.py"
Cohesion: 0.10
Nodes (34): disc_hit(), disc_sample(), env_background(), _env_frame(), env_pdf(), env_radiance(), env_sample(), _env_world() (+26 more)

### Community 38 - "Frame"
Cohesion: 0.07
Nodes (34): carried(), in_flight(), _push_frame(), The id of what a copy copies, or an empty string., Nothing: each row inside the copy is linked on its own., Read a drag's payload back, or ``None`` if it is not one of ours., Make every control under ``root`` that can be copied Alt-draggable. A group is…, source_of() (+26 more)

### Community 39 - "film_export.py"
Cohesion: 0.07
Nodes (21): Enum, str, Quality, Turning a sequence of rendered frames into a file someone can play. A film of a…, What an artist should know before picking this one., How hard the encoder is asked to work at keeping the picture., H.264's constant-rate factor, where lower keeps more., MPEG-4's quantiser, 1 (best) to 31. (+13 more)

### Community 40 - "convex.py"
Cohesion: 0.09
Nodes (28): convex_hull(), DegenerateHullError, flat_mesh(), merged(), _outward(), _patch_samples(), ndarray, ValueError (+20 more)

### Community 41 - "Mesh"
Cohesion: 0.05
Nodes (48): concatenated(), _corner_groups(), _face_cross(), _group_normals(), loose_parts(), Mesh, ndarray, Triangle-mesh containers shared by the loader, the renderer and picking. (+40 more)

### Community 42 - "frame.py"
Cohesion: 0.07
Nodes (14): FrameBar, QFormLayout, QPainter, QSize, QWidget, A titled frame that folds away behind its own bar. Every group of controls in…, The mark beside a group's name: filled when open, a ring when shut. It is the…, The rows inside the frame. ``layout()`` is the frame's own, which stacks the… (+6 more)

### Community 43 - "ValueSlider"
Cohesion: 0.07
Nodes (11): _pull_slider(), QSize, QWidget, Re-scale the bar, e.g. once a model's size is known., Put the bar at a value without telling anyone it moved., Grow the bar to take in a value from beyond its end., Set the value the way a hand on the control would., The value the track stands at ``x`` pixels across. (+3 more)

### Community 44 - "gltf_loader.py"
Cohesion: 0.08
Nodes (43): Shift-snapped orbiting (1.1.0), Model orientation (1.1.0), Pedestal (1.1.0), Every panel scrolls, Semantic versioning policy, Session format version 4, STL corner welding, STL and glTF import (1.1.0) (+35 more)

### Community 45 - "ExportVideoDialog"
Cohesion: 0.08
Nodes (16): Queue, even(), ExportVideoDialog, Film, Path, QDialog, QWidget, ``value`` rounded down to a multiple of four. Two would do for H.264, which… (+8 more)

### Community 46 - "trace/skin.py"
Cohesion: 0.13
Nodes (30): body_fetch(), bump(), dome(), _fract32(), hash4(), marks(), Human Skin, as the path tracer shades it: a port of ``render/glsl/skin.glsl``.…, Trilinear, wrapping read of the relief volume at tile coordinates ``q``. (+22 more)

### Community 47 - "landmarks.py"
Cohesion: 0.10
Nodes (29): _Build, _build_arm(), _build_leg(), _build_torso(), _humanoid_bones(), _humanoid_landmarks(), median_plane(), _mid() (+21 more)

### Community 48 - "Agent Graph-First Instructions"
Cohesion: 0.50
Nodes (3): Query the graph before reading source, Run graphify update after modifying code, Copilot: graph-first repo questions

### Community 49 - "body_regions.py"
Cohesion: 0.12
Nodes (22): band_weights(), BodyMap, bone_weights(), build_body_map(), looks_like_a_figure(), ndarray, Where on the body a point of the skin is, so that the skin can be marked as…, The bones a skeleton's humanoid roles describe, as ``(count, 7)`` rows. Each… (+14 more)

### Community 50 - "core/__init__.py"
Cohesion: 0.02
Nodes (118): High Quality shading mode (1.1.0), High Quality without ray tracing, The pedestal is ordinary geometry so it catches the shadow, build_grid(), GridLines, GridSettings, nice_step(), Reference grids on the three axis planes, fading with distance. A grid gives… (+110 more)

### Community 51 - "test_matcap_preview.py"
Cohesion: 0.11
Nodes (30): QPoint, _drag(), _listed(), _matcap_file(), The matcap as its own control, and whether it tells the truth. The disc is only…, Positive rotation moves a feature clockwise, which is the way a drag goes.…, The picture follows the hand, which is the whole reason for the disc., Dragging further than the range goes is not a negative gamma. (+22 more)

### Community 52 - "test_armature.py"
Cohesion: 0.07
Nodes (61): build_humanoid(), _kept_laying(), Turn placed landmarks into a figure's armature. Anything whose landmarks are…, Fresh bones, laid the way the armature was already laying them. The bone list…, The nodes and bones an armature's landmarks now imply. A node's name and…, rebuild(), _derived(), _figure() (+53 more)

### Community 53 - "ArmaturePanel"
Cohesion: 0.06
Nodes (22): ArmaturePanel, Arms the armature tool, lists its nodes and runs the guided presets., Adopt the viewport's tool, which is where the guided run lives., Reflect the tool state without re-emitting the toggle., Take back the landmark before this one and ask for it again., Write a structural change, detaching the armature from its preset., Remove the selected node, or the whole armature when its row is picked., Run a bone between the row selected now and the node held before it. (+14 more)

### Community 54 - "paths.py"
Cohesion: 0.08
Nodes (34): available_environments(), available_matcaps(), _bundled_root(), cache_dir(), environment_dir(), image_path(), matcap_dir(), model_dir() (+26 more)

### Community 55 - "HotkeyMap"
Cohesion: 0.07
Nodes (19): Command, HotkeyMap, Any, Which keys do what, as the artist has decided rather than as it ships. A hotkey…, Whether the artist has moved this command off what it ships with., Which command has these keys, if any., Every command with keys on it, declared or not, as id -> keys., Put ``keys`` on a command, taking them off whatever had them. Returns the id of… (+11 more)

### Community 56 - "FilmExport"
Cohesion: 0.10
Nodes (16): _Encoder, FilmExport, frame_bytes(), QImage, QObject, An image's pixels, packed tight, whatever padding Qt left on its rows. Qt pads…, The encoding itself, living on a thread of its own. It takes frames off a short…, Abandon the file. Called from the GUI thread; see :meth:`run`. (+8 more)

### Community 57 - "FormsPanel"
Cohesion: 0.04
Nodes (32): FormsPanel, QTreeWidgetItem, Arms the forms tool, runs the guided presets and lists what they built., Adopt the viewport's tool, which is where the guided run lives., Reflect the tool state without re-emitting the toggle., Begin a run against a fresh form: a preset's walk, or a freeform's., Take up the selected freeform again, so more landmarks can go on it. The same…, The freeform the highlighted row belongs to, when no run is on. (+24 more)

### Community 58 - "PlanesPanel"
Cohesion: 0.08
Nodes (20): PlanesPanel, QListWidgetItem, Lay one length of wire earlier or later, as one undoable step., Put the design matrix back the way it reads a figure., Hold the settings a recording is built from still while it runs. A film is a…, Size the scrub slider to the film as it is recorded. The stages arrive one at a…, The line under the scrub handle: which stage, and of how many., Show what this way of working needs, and put the rest away. A setting that does… (+12 more)

### Community 59 - "pose_panel.py"
Cohesion: 0.06
Nodes (46): BoneLabels, Buried, Enum, str, When the length of a bone is written beside it., What becomes of the part of the armature the model is standing in front of. An…, What to call the joint filling a humanoid slot: ``"knee.L"`` is ``"Knee L"``., role_name() (+38 more)

### Community 60 - "Progress"
Cohesion: 0.09
Nodes (18): Progress, What a long piece of work says about itself while it runs, and how it is…, Ask the work to stop at its next report., How far along, 0 to 1, or ``None`` when the work has not said., Whether the work has said how much there is to do., A window onto part of a parent's range; see :meth:`Progress.slice`., A progress nobody is watching, for work run without a window., How far a task has got, and whether it has been told to stop. ``on_change`` is… (+10 more)

### Community 61 - "auto_skin"
Cohesion: 0.14
Nodes (33): auto_skin(), bone_segments(), Skin ``mesh`` to ``skeleton``, both given in the same coordinates. The skeleton…, ``names`` with any repeat numbered, since the skin matches joints by name., Every bone as ``(start, end)`` points, and which joint each belongs to. A joint…, unique_names(), AutoSkinSettings, What the artist sets before auto-skinning, and rarely needs to. (+25 more)

### Community 62 - "form_group"
Cohesion: 0.07
Nodes (19): QComboBox, QSpinBox, framed(), A frame with a form layout in it, ready to be filled., QPushButton, QWidget, A strip of buttons that one form row can show or hide as a unit., _row() (+11 more)

### Community 63 - "test_forms.py"
Cohesion: 0.05
Nodes (74): One convex piece of a form: its hull vertices and outward-wound faces., The hull of the points with its faces bowed out; see :func:`rounded_hull`., The longest side of the box the solid sits in., Whether a point lies inside, or within ``slack`` of the surface., Solid, _across(), blend_rings(), build_head() (+66 more)

### Community 64 - "application.py"
Cohesion: 0.06
Nodes (38): ArgumentParser, QSplashScreen, Application, _apply_startup_arguments(), build_parser(), _create_splash(), _fitted_title_font(), main() (+30 more)

### Community 65 - "_wires"
Cohesion: 0.12
Nodes (31): The order the artist put the bones in is what the scrub walks through, which is…, The claim the whole film rests on, asked again with an armature under it: an…, test_a_film_of_clay_on_a_wire_lays_it_down_in_the_order_it_was_listed(), test_the_last_stage_of_a_film_on_a_wire_is_the_form_the_slider_gives(), _bar(), _bed_for(), _holds(), A long ellipsoid: one closed form with an obvious axis to lie along. (+23 more)

### Community 66 - "Rig"
Cohesion: 0.09
Nodes (21): AutoSkin, AutoSkinError, ValueError, Raised when there is nothing to skin, or nothing to skin it to., What :func:`auto_skin` hands back: the rig, and the joints to keep with it., load_rig(), Path, RuntimeError (+13 more)

### Community 67 - "PrimaryForm"
Cohesion: 0.04
Nodes (75): FormLandmarkRef, PlacedLandmark, One anatomical point the artist put on the model during a guided run., The landmark list with these points taken back off the model. More than one at…, build_form(), built_count(), form_mesh(), FormSettings (+67 more)

### Community 68 - "Preview"
Cohesion: 0.07
Nodes (28): API, ComPtr, DXGI_FORMAT, HRESULT, ID3D11Device, ID3D11DeviceContext, NVSDK_NGX_Handle, NVSDK_NGX_Parameter (+20 more)

### Community 69 - "test_objects.py"
Cohesion: 0.11
Nodes (31): Path, Where an object stands relative to its parent: an affine placement. Held as the…, Transform, Moving, turning and scaling an object by taking hold of it in the view. One…, app(), _key(), _mouse(), _overridden() (+23 more)

### Community 70 - "framebuffer.py"
Cohesion: 0.07
Nodes (16): AccumTarget, ColorTarget, DepthTarget, GeometryTarget, Offscreen render targets used by the high-quality, ghost and smoothing passes.…, A depth-only framebuffer, sampled afterwards as a texture., ``clamp_to_lit`` makes everything outside the map read as unshadowed., A single-channel colour framebuffer, used for the occlusion buffers. (+8 more)

### Community 71 - "test_plane_solids.py"
Cohesion: 0.04
Nodes (93): auto_smooth(), A copy of ``mesh`` shaded smooth across every edge gentler than ``degrees``.…, plane_regions(), Break the surface into patches and merge them back into planes., A stand-in for ``mesh`` blocked in out of ``planes``, worked from one side. The…, sculpt_mesh(), block(), box() (+85 more)

### Community 72 - "ObjectTool"
Cohesion: 0.12
Nodes (14): _axis_param(), Gizmo, _Grip, ObjectTool, ndarray, The three directions the arms run along, in world space. A move and a turn are…, Where the gizmo for an object at ``world`` falls on screen, or ``None`` if…, Which handle a screen point is over: ``"centre"``, ``"x"``, ``"y"``, ``"z"`` or… (+6 more)

### Community 73 - "PathTraceSettings"
Cohesion: 0.13
Nodes (19): PathTraceSettings, What of the settings a rendered picture shows, as a key. The viewport preview…, trace_settings_key(), Version 4 files predate the armature; they open with an empty one., test_a_session_from_before_the_armature_still_loads(), Hardware parity test for both full-image rendering schedules., test_missing_gpu_dependency_reports_recovery(), The path tracer's settings: their ranges, presets, and life in a session. (+11 more)

### Community 74 - "ArmatureTool"
Cohesion: 0.07
Nodes (37): LandmarkRef, ArmatureSettings, How the armature is drawn, and how new nodes are placed., ArmatureTool, Handle, The landmarks still to place, in order, the current one first., The landmark the artist is being asked for right now., How many landmarks are placed, out of how many will be asked for. (+29 more)

### Community 75 - "FrameTarget"
Cohesion: 0.09
Nodes (32): BodySource, What a body map is worked out from: the meshes, the bones over them, and how., FrameTarget, The whole frame, drawn offscreen so it can be smoothed on the way out. A colour…, Say what the skin's body map is to be worked out from; see :mod:`body_regions`.…, Draw one frame, then hand a neutral GL state back to the caller.…, gl_context(), fixture (+24 more)

### Community 76 - "load_matcap_pixels"
Cohesion: 0.14
Nodes (24): Color, Charcoal matcap, Terracotta clay matcap, Jade matcap, Steel matcap, Studio white matcap, Wax skin matcap, load_matcap_pixels() (+16 more)

### Community 77 - "test_custom_panels.py"
Cohesion: 0.07
Nodes (23): QMimeData, app(), custom(), _drop_on(), fixture, Panels the artist builds, and putting them back next time. A hand-built panel…, A panel reorganised between versions loads with a gap, not an error., A group is not a row, so it goes ahead of the group it was dropped on. (+15 more)

### Community 78 - "SectionSettings"
Cohesion: 0.08
Nodes (29): Enum, ndarray, str, Cutting the model open with planes. A section is described by one plane -- an…, Unit plane normal, honouring the flip toggle., The half-spaces the current mode cuts with; empty when disabled., Line segments where ``plane`` cuts ``mesh``, shape ``(n, 2, 3)``. Every…, The direction the section plane faces. (+21 more)

### Community 79 - "core/preferences.py"
Cohesion: 0.11
Nodes (20): _as_kind_of(), _clamp(), equal(), _fill(), FolderPreferences, InterfacePreferences, NavigationPreferences, Any (+12 more)

### Community 80 - "core/environment.py"
Cohesion: 0.07
Nodes (59): direction_to_uv(), dominant_light(), downsized(), EnvironmentLoadError, evaluate_sh(), _exr_rgb(), _halve(), irradiance_sh() (+51 more)

### Community 81 - "NavigationController"
Cohesion: 0.08
Nodes (18): DragMode, NavigationController, Enum, ndarray, Mouse-gesture to camera-motion mapping. Orbiting pivots on the point where the…, Orbit in whole increments of ``step`` degrees from the drag's start., Zoom by wheel notches, keeping the point under the cursor fixed. ``anchor`` is…, Degrees of yaw per pixel, signed by whether the drag is inverted. (+10 more)

### Community 82 - "test_hotkeys.py"
Cohesion: 0.11
Nodes (23): QKeySequence, app(), _map(), fixture, Hotkeys: the map, the store, the binder, and the gesture that assigns one., One offscreen Qt application for the run; see test_film_recorder., End to end: the filter is on the panel's buttons and the window hears it., A key given to something else comes off what had it, and the map says what that… (+15 more)

### Community 83 - "HotkeyBinder"
Cohesion: 0.14
Nodes (14): QShortcut, HotkeyBinder, normalize(), Command, QAction, QObject, Turns the map into the shortcuts of one window, and keeps them current., A menu entry. Its keys are heard anywhere in the window and shown in the menu. (+6 more)

### Community 84 - "test_forms_panel.py"
Cohesion: 0.11
Nodes (30): app(), _click(), panel(), _pending(), _pick(), _place_all(), fixture, The Forms panel: the guided run it drives, and the document it writes. The… (+22 more)

### Community 85 - "naming.py"
Cohesion: 0.14
Nodes (21): _clone_slider(), _asked(), caption_for(), forget(), _free(), _from_id(), name_tree(), _named_after() (+13 more)

### Community 86 - ".mouseMoveEvent"
Cohesion: 0.13
Nodes (6): Turn the lights by how far the drag has come: across about the vertical, up in…, Apply the drag live, so the artist sees the wire bend as they pull it., Apply the drag live, so the figure re-forms under the cursor., Orbit increment while Shift is held, or 0 for a free orbit., Apply the pull live, so the figure moves under the cursor., Apply the drag live, so the clay re-forms under the cursor.

### Community 87 - "ViewportRenderPreview"
Cohesion: 0.11
Nodes (12): quantize_region(), Display values to 8-bit RGBA, rounding to nearest., ndarray, QImage, QObject, Hold the preview still while a render runs, and pick it up again after., The picture to draw over a ``width`` by ``height`` view, or ``None`` for the GL…, The best picture there is: enhanced, denoised, or as it is. (+4 more)

### Community 88 - "MatcapPanel"
Cohesion: 0.09
Nodes (25): QScrollArea, added_matcaps(), forget_matcap(), MatcapPanel, Path, QIcon, Matcap selection and colour grading. The grading is done on the matcap itself:…, The matcaps added from outside the folder that are still on disk, newest first.… (+17 more)

### Community 89 - "_Export"
Cohesion: 0.29
Nodes (4): The engine's controls for one frame, as its ABI version 11 lays them out.…, RenderParameters, _Export, A function as a DLL exports it: callable, and taking ``argtypes`` and…

### Community 90 - "workspace.py"
Cohesion: 0.10
Nodes (22): QTabBar, can_take_key(), is_hotkey_click(), KeyGesture, QObject, QWidget, The gesture that puts a key on a control: Ctrl/Cmd, Alt and a click. It sits…, Whether a mouse press is the assignment gesture rather than a click. (+14 more)

### Community 91 - "test_session.py"
Cohesion: 0.09
Nodes (20): Session persistence, measurements and bookmarks., The slider is linear in how much of a turn one plane covers., A step of the slider is worth a fixed share more planes, not a fixed number of…, The ceiling went from 64 planes to 256 without moving the slider under anyone:…, The panel edits the settings; the fit has to be told what they are., Both modes answer in degrees of turn, so the panel can just ask., Version 1 files predate the annotation layer and the endpoint lock., Version 6 files predate panels being something a session could carry. (+12 more)

### Community 92 - "RenderWindow"
Cohesion: 0.07
Nodes (23): ndarray, to_rgba16(), to_rgba8(), A render, finished or under way, and everything needed to show and save it., RenderResult, _duration(), ndarray, Path (+15 more)

### Community 93 - "test_elements.py"
Cohesion: 0.07
Nodes (23): app(), fixture, Copies of controls: what they drive, and what keeps them honest. The contract a…, The original changed without saying so; the copy catches up anyway., A panel taken apart underneath a copy must not take the window with it., Controls that cannot be used take the room of controls that can., Folding is not a lock: switching it on again restores what was there., A matcap has no light to aim, so the Light group goes -- and its space. The… (+15 more)

### Community 94 - "PlaneSettings"
Cohesion: 0.04
Nodes (78): Film, film_key(), The stages a form passes through on its way from a block to a figure. The…, The stage at ``index``, clamped to what has actually been recorded., What a film depends on. Everything that changes the shape of any stage, and…, A stage as it is to be drawn, with its normals read at ``smooth``. Kept out of…, One moment in the making of a form. :attr:`solids` is how many blocks or lumps…, What to call this stage in the panel, under the scrub handle. (+70 more)

### Community 95 - "RenderController"
Cohesion: 0.09
Nodes (21): Film, ndarray, The picture and its guides, as a film holds them., request_from_film(), denoise_service(), enhance_key(), neural_service(), BaseException (+13 more)

### Community 96 - "ReflowLayout"
Cohesion: 0.14
Nodes (9): Orientations, QLayout, QLayoutItem, QRect, Put the items where the packing said, sharing out any room left. A panel is…, Whether an item asked to be given more height than it needs., Lays its items out in as many equal columns as the width allows., ReflowLayout (+1 more)

### Community 97 - "step"
Cohesion: 0.12
Nodes (16): angle_deg(), bent_plate(), ndarray, quad(), The limit the clustered fits exist to lift, stated as a fact., A flat with a scattering of bad normals is still shaded as that flat. Averaging…, A plate creased down the middle, and which column each vertex is in. Flat to…, Vertices on a turn are ambiguous about their plane, so they are quieted. The… (+8 more)

### Community 98 - "windows"
Cohesion: 0.13
Nodes (15): app(), model(), fixture, One triangle, which is a mesh as far as any of this is concerned., Windows that clean up after themselves, and a settings file that does., A session is not the only thing worth carrying on from., Otherwise the marks from one piece of work arrive on top of another., One offscreen Qt application for the run; see test_film_recorder. (+7 more)

### Community 99 - "FormStore"
Cohesion: 0.18
Nodes (4): FormStore, An ordered, named collection of forms, like the other stores., A name for a new form of this recipe, numbered past any it already has. A form…, test_a_form_store_names_forms_past_the_ones_it_has()

### Community 100 - "clone.py"
Cohesion: 0.03
Nodes (84): QAbstractButton, QLineEdit, QSlider, _begin(), can_clone(), clone(), _clone_button(), _clone_check() (+76 more)

### Community 101 - "jit.py"
Cohesion: 0.16
Nodes (13): _pass(), The built-in denoiser: an edge-avoiding a-trous wavelet filter (Dammertz et al.…, cast_rays(), The nearest hit of each of a batch of unit rays; for tests and the benchmark., available(), _install_frozen_locator(), kernel(), numba, and how the tracer's kernels are compiled. Every kernel in… (+5 more)

### Community 102 - "Path"
Cohesion: 0.10
Nodes (13): Path, Apply a matcap image, reporting unreadable files to the user., Pick up whatever was last being worked on, if that was asked for. A session…, Write down the session just saved or loaded, for the next start., Write down the model just opened, for when there is no session. This also…, Load a model, reporting failures without tearing down the window. In the…, Read a model file off the window, then hand it to ``adopt`` here., Add a model to the scene beside what is already there. (+5 more)

### Community 103 - "test_body_regions.py"
Cohesion: 0.29
Nodes (12): _column(), _figure_bones(), ndarray, Where on the body the skin is: bones, height bands, the map, and the settings., A thin column standing from the ground to ``height``., _region(), test_height_bands_follow_the_canon_and_are_soft_at_the_edges(), test_points_go_to_the_region_of_the_nearest_bone_and_blend_between() (+4 more)

### Community 104 - ".mouseReleaseEvent"
Cohesion: 0.08
Nodes (12): Record the finished drag as a single undo step., Record the turn as one undo step., Alt forces the camera gesture, whichever tool is armed., Record the finished gesture: a move, a resize, or a plain click. A press that…, Record the finished drag as one step, or read a press as a selection., Run a bone between two nodes of the same armature., A node moved by hand stops following its landmarks. Recorded as its own step…, Make the object under the cursor the active one. (+4 more)

### Community 105 - "MeasurementStore"
Cohesion: 0.16
Nodes (5): MeasurementStore, The live list; mutate through the methods below where possible., Append a measurement, auto-naming it when no name is supplied., An ordered, named collection of measurements. Deliberately plain: the Qt layer…, test_store_auto_names_new_measurements()

### Community 106 - "test_spatial.py"
Cohesion: 0.26
Nodes (11): _grid(), The picking accelerator: it must be fast without changing any answer., A bumpy height field, so rays hit different triangles at different depths., The pruned candidate set must never miss the true intersection., Every parent must enclose its children, or a ray could slip past a leaf., test_a_batch_of_rays_gets_the_same_candidates_as_one_at_a_time(), test_a_ray_that_misses_the_model_is_pruned_away(), test_every_triangle_lands_in_exactly_one_leaf() (+3 more)

### Community 107 - "lumpy"
Cohesion: 0.17
Nodes (12): lumpy(), A form with real planes in it, and more than one facing the same way., How many planes have another plane pointing very nearly where they do., The coefficients have to reach the fit, and reaching it has to show. Two planes…, The fit and the shader have to agree, or the boundaries drawn are not the…, Narrow it and only the flattest surface has a say; widen it and the rounded…, The planes moved out of a uniform array and into a texture so that the count…, same_facing() (+4 more)

### Community 108 - "test_tasks.py"
Cohesion: 0.16
Nodes (17): app(), fixture, Work run off the window, and the cards that show it running., Turn the event loop until ``until()`` says so, or give up., runner(), _spin(), test_a_card_paints_every_state_it_can_be_in(), test_a_result_arriving_after_the_cross_is_thrown_away() (+9 more)

### Community 109 - "materials.py"
Cohesion: 0.15
Nodes (25): ggx_d(), ggx_eval(), ggx_sample(), material_row(), principled_eval(), _principled_parts(), principled_sample(), ndarray (+17 more)

### Community 110 - "DockTitle"
Cohesion: 0.09
Nodes (14): QToolButton, DockTitle, make_switch(), QCheckBox, QSize, QWidget, One dock per panel, with a bar of its own across the top. Every panel is its…, Put a show/hide switch at the left of the bar and return it. (+6 more)

### Community 111 - "test_reflow.py"
Cohesion: 0.18
Nodes (17): _block(), _panel(), QLabel, The layout that decides how many columns a panel is. A panel does not know…, A tree or a gallery is worth as much of the dock as is going spare., What the columns are for: the same groups, in less height., The scroll area sizes the panel from this, so it has to be the truth., A column of plain groups sits at the top of a tall panel. (+9 more)

### Community 112 - ".source_mesh"
Cohesion: 0.25
Nodes (5): setter, The active object turned and centred but not posed or placed., The active object exactly as its file stored it., Set the active object's file mesh; its rest mesh is turned from it as at a load., The active object, made on the spot when a mesh is handed to an empty scene.

### Community 113 - "Task"
Cohesion: 0.06
Nodes (29): Exception, CancelledError, Raised inside the work when it has been told to stop., _outcome(), ProgressCard, Any, BaseException, QObject (+21 more)

### Community 114 - "AddItem"
Cohesion: 0.09
Nodes (20): Camera motion is deliberately not undoable, AddItem, Append an item to a document list., Command, History, One reversible change, named for the undo menu., A bounded undo/redo stack., Record ``command``, applying it first unless it already ran. Interactive… (+12 more)

### Community 115 - "BookmarkStore"
Cohesion: 0.10
Nodes (10): BookmarkStore, CameraBookmark, Named camera positions the artist can jump between while sculpting., A camera pose stored under a name., An ordered list of :class:`CameraBookmark` with cycling support., Index of the most recently recalled bookmark, or ``-1``., Mark a bookmark as the one cycling continues from., Return the pose at ``index`` and remember it as the current one. (+2 more)

### Community 116 - "test_open_files.py"
Cohesion: 0.18
Nodes (9): app(), opened(), fixture, Files arriving from outside: the command line, a drop, or the desktop's "Open…, One offscreen Qt application for the run; see test_film_recorder., What the window was asked to open, by kind, without loading anything., Finder sends the launching file as an event, which can land before the window., test_a_file_the_desktop_hands_over_early_waits_for_the_window() (+1 more)

### Community 117 - "sampler.py"
Cohesion: 0.15
Nodes (22): _direction_numbers(), hash32(), hash_combine(), hash_float(), _laine_karras(), nested_uniform_scramble(), pixel_seed(), ndarray (+14 more)

### Community 118 - ".paintGL"
Cohesion: 0.17
Nodes (5): Use the same cached visibility test for bones and all point markers., Which part wears the line this frame, and how solid it is, or ``None``. Also…, Hand the renderer the depth grid, or take it away, before a frame., Whether a gesture in the view is moving something right now. What holds the…, The render's size in pixels, as the Render panel sets it for this view.

### Community 119 - "neural.py"
Cohesion: 0.10
Nodes (27): _box_blur(), check_size(), composite(), data_dir(), feather(), masked(), NeuralError, NeuralPoisonedError (+19 more)

### Community 120 - "ViewportOverlay"
Cohesion: 0.08
Nodes (31): QPointF, project_visible(), Handle, ndarray, QColor, QFont, QPainter, QRectF (+23 more)

### Community 121 - "test_camera.py"
Cohesion: 0.14
Nodes (5): parametrize, Camera behaviour: framing, projection round trips and the navigation gestures., A drag applies many small steps, and the pivot barely moves on screen. It is…, test_orbit_keeps_the_pivot_under_the_cursor(), test_zoom_keeps_the_anchor_under_the_cursor()

### Community 122 - "ArmatureStore"
Cohesion: 0.16
Nodes (5): ArmatureStore, An ordered, named collection of armatures, usually holding one. Deliberately…, The live list; the undo commands operate on it directly., Append an empty armature, auto-naming it when no name is supplied., test_an_armature_survives_a_session_round_trip()

### Community 123 - "path_trace.py"
Cohesion: 0.03
Nodes (79): Rect, BucketOrder, ClaySettings, ColorSettings, _copy(), DenoiserBackend, DenoiserQuality, FilmSettings (+71 more)

### Community 124 - "compute_vertex_normals"
Cohesion: 0.05
Nodes (69): compute_vertex_normals(), load_mesh(), Path, One entry point for every mesh format the viewer reads. Callers ask for a path…, Load any supported mesh file, raising :class:`MeshLoadError` otherwise., Write a mesh out; only OBJ is written, whatever the suffix asked for., save_mesh(), MeshLoadError (+61 more)

### Community 125 - "test_trace_neural.py"
Cohesion: 0.09
Nodes (37): NeuralSettings, NVIDIA DLSS 5 Neural Rendering, run on the developed picture after denoising.…, NeuralBridge, The engine's controls for a still picture with ``settings``. A still has no…, The engine, loaded once, and the calls into it. ``library`` stands in for the…, Neuroframe Engine (model 1.4.0)", from what the engine calls itself., Look for the engine in ``folder`` (from the preferences), or only where it…, render_parameters() (+29 more)

### Community 126 - "forms.py"
Cohesion: 0.05
Nodes (48): A graph of named points under the form, and the wire it stands for. An armature…, build_freeform(), _centre(), form_landmark_title(), form_spec(), FormFill, FormPreset, FormStage (+40 more)

### Community 127 - "Cuda"
Cohesion: 0.16
Nodes (7): Cuda, CudaError, RuntimeError, The CUDA driver, as much of it as moving a picture to the GPU and back needs.…, The driver, and the primary context of one device., The OptiX denoiser holds the primary context first, with the driver's flags., test_the_cuda_context_is_made_one_the_engine_joins()

### Community 128 - "._upload_sculpt"
Cohesion: 0.12
Nodes (7): The armature the clay is to be built on, if one was chosen. Read here rather…, Rebuild the planar stand-in and hand it to the renderer. Cutting a form into…, Cut the stand-in on a thread; see :meth:`_upload_sculpt`., Show the recording as a task, its bar the stages landed so far., The cross on the recording's card: the film is dropped, the switch too., A stage landed: show it if it is the one being looked at., Draw whichever stage of ``film`` the scrub handle is on.

### Community 129 - "._sync_scene"
Cohesion: 0.09
Nodes (10): Cut the mesh with each section plane and expand the result to strokes., The wire changed: redraw it, and re-cut anything built on it. Not mid-drag,…, A skeleton changed: redraw it, and let the skin's body map follow its bones., What the renderer draws: each object as it stands, AutoSmoothed if asked., ``mesh`` shaded by the object's smoothing groups, found once and kept. The…, The whole scene as one mesh, as the planes and the skin tracer read it. The…, Tell the renderer what the skin's body map is made from now., Hand the renderer a re-posed model and nothing else. For the frames of a pose… (+2 more)

### Community 130 - "colour.py"
Cohesion: 0.12
Nodes (26): _aces(), develop(), develop_image(), develop_region(), _encode(), exposure_scale(), linear_to_display(), _neutral() (+18 more)

### Community 131 - "AnnotateTool"
Cohesion: 0.09
Nodes (18): AnnotateMode, AnnotationSettings, Enum, str, The annotate tool's brush, shared by every stroke it lays down., An empty stroke carrying the current brush., What the annotate tool does with a drag. The first three describe the shape a…, AnnotateTool (+10 more)

### Community 132 - "ExportLook"
Cohesion: 0.10
Nodes (13): ExportLook, What the frames are to look like, as against what they are of. Laid over the…, Which of the things drawn over the model belong in the frames., ``base`` with this export's choices laid over it., The line burned into the corner of the frame for ``stage``. Counted off the…, FakeViewport, QImage, Pump the event loop until ``done()`` or the clock runs out. (+5 more)

### Community 133 - "Panel"
Cohesion: 0.05
Nodes (45): Command, The handful of undoable edits the whole application is built from.…, Delete the item at ``index``, putting it back in place on undo., Swap the whole contents of a document list. Used for bulk edits -- clearing the…, RemoveItem, ReplaceItems, Undo/redo stack. Every document edit is expressed as a :class:`Command` that…, Surface annotation tool: brush, shape and eraser settings. (+37 more)

### Community 134 - "preview"
Cohesion: 0.29
Nodes (7): app(), gallery_settings(), preview(), fixture, The gallery's list on a settings file of the tests' own, empty to begin with., One offscreen Qt application for the run; see test_film_recorder., A disc the size the panel gives it, with settings of its own to write.

### Community 135 - "BodyRegionSettings"
Cohesion: 0.10
Nodes (14): BodyRegionSettings, _default_profiles(), Enum, str, How much of each skin effect one region gets, relative to its slider., Starting values for skin effects across a generic body., Where the regions come from, and what each does to the skin effects., One region's multiplier for ``effect`` after another, in :data:`REGIONS` order. (+6 more)

### Community 136 - "test_skeleton.py"
Cohesion: 0.10
Nodes (34): The model as ``skeleton`` poses it, or ``rest`` itself when it cannot. Linear…, skinned_mesh(), _arm(), ndarray, parametrize, Skeletons: the joint tree, posing, skinning, and where skeletons come from., The strip as a GLB with a two-joint skin, optionally saved mid-bend., Three joints in a line along +X: shoulder, elbow, wrist. (+26 more)

### Community 137 - "UpdateChecker"
Cohesion: 0.22
Nodes (7): QRunnable, _CheckTask, QObject, Runs :func:`check_for_update` off the UI thread and reports back., Begin a check, unless one is already in flight., Announce the outcome. Always called on the checker's own thread., UpdateChecker

### Community 138 - "RenderJob"
Cohesion: 0.06
Nodes (29): Film, ndarray, Linear radiance and coverage per pixel, ``(h, w, 4)`` float32, premultiplied., How much of each pixel the model covers, 0 to 1: the alpha without the…, World-space normals of the first surface, unit length where there is one., Distance of the first surface along the view, 0 where there is none., CudaRenderer, Reuse the scene cache's unchanged mesh and environment on camera moves. (+21 more)

### Community 139 - "SurfacePicker"
Cohesion: 0.06
Nodes (43): BoneRef, _project(), The thickness a resize drag is asking for: the cursor's reach, in world units., The nearest bone under the cursor, for showing its length., A world point in widget pixels, or ``None`` when it is behind the camera., Where a click at ``(x, y)`` would put a landmark: on the surface, or nowhere.…, A view of the scene from one camera, sized to the widget., Pixels between a world point and the cursor, or ``None`` if behind. (+35 more)

### Community 140 - "VideoError"
Cohesion: 0.09
Nodes (19): _encode_arguments(), _encoders(), _FFmpegWriter, _no_window(), ndarray, RuntimeError, An export that could not be written, said in words for the artist., Which encoders this ffmpeg was built with. Asked once, because a build without… (+11 more)

### Community 141 - "abi.py"
Cohesion: 0.18
Nodes (9): FunctionTable, OptixDenoiserGuideLayer, OptixDenoiserLayer, OptixDenoiserOptions, OptixDenoiserParams, OptixDenoiserSizes, OptixDeviceContextOptions, OptixImage2D (+1 more)

### Community 142 - "vec.py"
Cohesion: 0.15
Nodes (5): linear3(), Three-vectors as tuples of floats, for the kernels. numba keeps a tuple of…, ``v`` mirrored about ``n``, both pointing away from the surface., reflect(), srgb_to_linear()

### Community 143 - "MatcapPreview"
Cohesion: 0.09
Nodes (15): MatcapPreview, _push_preview(), Path, QMenu, QSize, QWidget, A matcap on a sphere, which is also how the matcap is graded., Offer the picture back as a file: as graded here, or as it came. A grading… (+7 more)

### Community 144 - "._picker"
Cohesion: 0.10
Nodes (12): ndarray, Rub out the stroke points under the eraser, live., Take hold of a node, to move it, resize it, or just to select it. This works…, Take hold of a landmark, to move it or just to say which one it is., Object centre, which anchors the plane the orbit pivot lies on., Track whatever the cursor is over, so the overlay can respond., Track the node and bone under the cursor; True when anything changed., Where the active object's gizmo falls on screen, or ``None``. (+4 more)

### Community 145 - "._carrying_a_copy"
Cohesion: 0.16
Nodes (7): opens_as(), Whether the drag is a copy being moved out of a hand-built panel., Whether this drag is a copied control being let go over the model. Dragging a…, Whether a point in the window's own coordinates is on the model., What a file opens as, by its suffix: a model, a session, a matcap or an HDRI., parametrize, test_a_file_is_known_by_its_suffix()

### Community 146 - "shader_files.py"
Cohesion: 0.19
Nodes (9): _expand(), load_glsl(), Reading the GLSL out of :file:`render/glsl`. Each program's source lives in a…, The source of ``name`` with its includes, constants and defines worked in., _read(), GLSL sources for the viewport, read from :file:`render/glsl`. A handful of…, Skin BRDF and bounded-depth light transport, shared by preview and refinement.…, The GLSL on disk: its includes and constants, and that every program is whole. (+1 more)

### Community 147 - "MarkerVisibility"
Cohesion: 0.18
Nodes (5): MarkerVisibility, Cache surface occlusion by view and position for every kind of marker. The…, Whether the last pass is recent enough to be read instead of repeated., Mark these points as standing in front of the surface, untested. For frames…, Answer for a batch of points at once, ahead of being asked one by one. Every…

### Community 148 - "._built"
Cohesion: 0.33
Nodes (4): QImage, QRect, Where the sphere goes: square, centred, above the legend., The graded disc at ``side`` pixels, rebuilt only when it has to be. A drag…

### Community 149 - "viewport.py"
Cohesion: 0.04
Nodes (49): Freehand annotations painted onto the model surface. A stroke is a polyline of…, Measurement, MeasurementSettings, ndarray, Named point-to-point measurements and their presentation options., A straight distance between two points on the model surface., Distance in scene units., One end of the measurement, ``0`` for the start and ``1`` for the end. (+41 more)

### Community 150 - "plane_solids.py"
Cohesion: 0.09
Nodes (31): planes_for(), How many solids each stage of a film is made of. Every count from the coarsest…, The detail setting that asks for ``solids``, or ``None`` if none does. The…, Work the form stage by stage, handing each one back as it is finished. A…, record(), stage_counts(), block_count(), piece_count() (+23 more)

### Community 151 - "test_trace_jit.py"
Cohesion: 0.20
Nodes (8): available(), The CPU and CUDA path tracer: numpy and numba, never Qt and never OpenGL.…, Whether the path tracer can run here (numba loads)., Why the path tracer cannot run, or ``None`` when it can., unavailable_reason(), The path tracer's plumbing: numba, its cache, and what restarts a preview., test_a_frozen_builds_cache_locator_can_be_installed(), test_numba_is_here_and_caches_in_a_folder_of_ours()

### Community 152 - "mesh_renderer.py"
Cohesion: 0.05
Nodes (43): EnvironmentMap, An HDRI read and made ready for the renderer. Built off the thread., What the radiance is multiplied by so that :attr:`peak` comes out at one. One…, A turn about the vertical axis, as a 3x3 matrix., rotation_y(), environment_matrix(), light_rig(), LightRig (+35 more)

### Community 153 - "state.py"
Cohesion: 0.04
Nodes (66): OrientationSettings, Enum, str, Putting an imported model the right way up. Formats disagree about which axis…, Which axis of the file points up., A rigid turn from the file's axes to the viewer's Y-up world., Whether the model is used exactly as the file stored it., UpAxis (+58 more)

### Community 154 - "NeuralService"
Cohesion: 0.17
Nodes (9): NeuralInfo, NeuralService, Future, Whether Neural Rendering can run here, and on what., The one thread Neural Rendering runs on, and the engine it has loaded. One…, Find out, on the service thread, whether the engine is here. The future holds a…, What the last probe found, or ``None`` before one has finished., Enhance ``display``, ``(h, w, 4)`` display values, off the calling thread.… (+1 more)

### Community 155 - "Projection"
Cohesion: 0.18
Nodes (8): _distance_or_none(), Projection, Enum, str, Projection used by :class:`Camera`., A clipping distance as a file wrote it, or ``None`` for one left to the fit., test_clip_planes_set_by_hand_override_the_fit_within_reason(), test_serialisation_round_trip()

### Community 156 - "palette.py"
Cohesion: 0.13
Nodes (15): css(), outline(), QColor, The colours the hand-drawn elements paint with. Kept apart from…, Draw the hairline that separates a control from the panel. One line, the same…, A colour as a style sheet function, for the parts Qt draws., Change the one colour that is not grey, everywhere at once. The hand-painted…, set_accent() (+7 more)

### Community 157 - "geometry.py"
Cohesion: 0.12
Nodes (22): _area(), build_bvh(), ndarray, A bounding-volume hierarchy over triangle boxes, built by the surface-area…, Half the surface area of boxes; nought for an empty (inverted) one., Build the tree over triangle boxes. Returns the triangle order, and per node…, _accept(), any_rays() (+14 more)

### Community 158 - ".stage_images"
Cohesion: 0.22
Nodes (6): QOpenGLFramebufferObject, QImage, Lay the overlay -- and the caption, if it was asked for -- on a frame. Painted…, One stage, rendered as it would be exported. For the preview., Render each of ``stages`` offscreen, at the size and look asked for. A…, An offscreen target the frames are drawn into, made once per export.…

### Community 159 - "._turn"
Cohesion: 0.13
Nodes (9): _angle(), Redraw from the settings, which something else has changed., Put the grading back, which is the one thing a disc cannot show., Turn the matcap by the angle the cursor swept about the centre. By angle and…, Two grades on one drag: one along each axis of the movement. Both move together…, Keep the angle in -180 to 180, the range the setting is stored in., The angle of ``point`` about ``centre``, anticlockwise with y upwards., An angle difference brought back into -pi to pi. (+1 more)

### Community 160 - "Workspace"
Cohesion: 0.06
Nodes (24): QDockWidget, PanelDock, A dock that can go anywhere, with :class:`DockTitle` across the top., QMainWindow, QObject, QSettings, QWidget, Keep every switch agreeing with the panel it speaks for. (+16 more)

### Community 161 - "wakelock.py"
Cohesion: 0.16
Nodes (9): _Backend, _platform_backend(), Keeping the machine awake while the viewer is the window in front. An artist…, The freedesktop screensaver service, which hands back a cookie., The backend for this machine, or a do-nothing one if it cannot be had., A way of asking one platform to stay awake., Ask for sleep to be held off., Withdraw the request. (+1 more)

### Community 162 - "test_workspace_layout.py"
Cohesion: 0.24
Nodes (7): app(), _Plain, fixture, QMainWindow, A layout saved before a panel existed still tabs that panel in with the rest., test_a_new_panel_joins_the_tab_strip_of_an_old_layout(), _window()

### Community 163 - "engine_dir"
Cohesion: 0.22
Nodes (9): _complete(), engine_dir(), missing_reason(), Path, Why no engine was found, in words that say what to do., Load the engine and check it speaks this module's ABI; binds no GPU yet., The folder holding all three engine files, or ``None`` when there is none. The…, test_a_bundled_engine_is_used_when_no_folder_is_set() (+1 more)

### Community 164 - "Human Skin renderer"
Cohesion: 0.17
Nodes (11): Assigning body regions, Human Skin renderer, Keeping the preview responsive, Marks and body regions, Material and transport, Placing a spot, Scheduling, precision and compatibility, Surface (+3 more)

### Community 165 - "icons.py"
Cohesion: 0.27
Nodes (10): _draw_glyph(), glyph(), lock_icon(), QColor, QIcon, QPixmap, Small painted icons. Drawing the padlock rather than shipping an image file…, One of the small line drawings above, as an icon. A button whose whole job is… (+2 more)

### Community 166 - "test_navigation.py"
Cohesion: 0.36
Nodes (10): _azimuth(), Mouse gestures driving the camera, including Shift-snapped orbiting., Compass angle of the camera around the object, in degrees., Snapped angles are measured from the press, so the two modes agree., _start(), test_a_free_orbit_follows_the_mouse_exactly(), test_releasing_shift_resumes_the_free_orbit_from_there(), test_snapping_holds_still_until_the_next_step() (+2 more)

### Community 167 - "KeyBox"
Cohesion: 0.22
Nodes (5): QKeySequenceEdit, KeyBox, A box that takes one keystroke and says when it has one, or has none. Qt's box…, Show ``keys`` without that counting as the artist entering them., One box was typed into: assign, asking first if the key is taken.

### Community 168 - "._place_armature_node"
Cohesion: 0.33
Nodes (3): Which armature an edit lands in, counting a guided run as binding., Drop a node, or record the landmark a guided run is asking for., A click on a length of wire lengthens the chain rather than branching off it.…

### Community 169 - "Hit"
Cohesion: 0.16
Nodes (11): Hit, Snap a hit onto the nearest corner of its triangle, when close enough.…, A point where a ray met the mesh surface., snap_to_vertex(), ndarray, Closest surface intersection under the cursor, or ``None``., Surface point under the cursor, optionally snapped to a vertex., Point on the camera-facing plane through ``anchor``. This is where free-… (+3 more)

### Community 170 - "_clone_preview"
Cohesion: 0.27
Nodes (6): _clone_preview(), _pull_preview(), ndarray, Point the preview at the settings it edits. The object itself, not a copy: this…, The matcap image, in the orientation the renderer uploads it. ``None`` for the…, The matcap image this is drawing, for a copy of it to draw too.

### Community 171 - "test_trace_integrator.py"
Cohesion: 0.10
Nodes (39): _cast(), _geometry(), The path tracer's tree and rays, against brute force., _rays(), _soup(), _sphere_geometry(), test_a_ghost_is_hit_as_often_as_it_is_solid(), test_nearest_hit_matches_brute_force_on_a_soup() (+31 more)

### Community 172 - "Path tracer"
Cohesion: 0.08
Nodes (22): 1. Before you start, 2. Render on the GPU (CUDA), 3. DLSS Super Resolution (smoother preview), 4. DLSS 5 Neural Rendering, GPU rendering, DLSS and Neural Rendering on Windows, Running from source, Troubleshooting, Colour (+14 more)

### Community 173 - "spatial.py"
Cohesion: 0.19
Nodes (11): _morton_order(), ndarray, Spatial index that keeps picking fast on large meshes. Every click, every hover…, Box the leaves up, coarsest level first and the leaves themselves last., Indices that sort ``points`` along a Morton (Z-order) curve. Neighbours on the…, Interleave each 10-bit value with two zero bits, ready to be shifted., Build the index from expanded triangle corners, shape ``(T, 3, 3)``., Triangle indices worth intersecting for this ray, possibly empty. (+3 more)

### Community 174 - "SkinEdit"
Cohesion: 0.08
Nodes (12): BakeEdit, Command, Write ``obj``'s turn and scale into its mesh, leaving it standing as it is.…, Dressing an object in a skin made for a skeleton, or taking it off. One step…, An object's rest mesh as a file stores it, so that reading it back comes to…, Writing an object's turn and scale into its mesh -- Reset XForm -- or undoing…, Emit the change signal a command's channel maps onto., Run an edit through the history so it can be undone. ``apply=False`` records a… (+4 more)

### Community 175 - "._build"
Cohesion: 0.28
Nodes (4): _NameOnlyDelegate, QStyledItemDelegate, QWidget, _row()

### Community 176 - "raycast_mesh"
Cohesion: 0.17
Nodes (18): _cross(), intersects_bounds(), ndarray, Ray/mesh intersection used by the measuring and annotating tools. The test…, Row-wise cross product, without :func:`numpy.cross`'s axis shuffling., Slab test against an axis-aligned box; tolerant of axis-parallel rays., Return the closest front- or back-facing hit along the ray, or ``None``., The closest hit along each of a batch of rays, ``None`` where one misses. One… (+10 more)

### Community 177 - "cube"
Cohesion: 0.22
Nodes (10): cube(), How far the least well served of ``wanted`` is from anything offered., The one form whose planes are not a matter of opinion., The sample limit is a speed measure, so it must not move the planes. Asked of a…, A cube with hard edges, each face cut into a grid of triangles., A mode with no fitter behind it would shade as an unbroken surface., test_a_cube_breaks_into_its_own_six_faces(), test_every_mode_the_panel_offers_can_be_fitted() (+2 more)

### Community 178 - "vertex_weights"
Cohesion: 0.22
Nodes (8): ndarray, A level with no place in it: nearest direction wins, as before., How much surface each vertex stands for: a third of each triangle on it.…, The plane direction of a group, its spread, and its total weight., Cut a group across its first principal component, or refuse to., _split(), _summarise(), vertex_weights()

### Community 179 - "write_exr"
Cohesion: 0.31
Nodes (8): ndarray, Path, Writing a render as OpenEXR: the light as it is, and its passes as layers. An…, Write ``layers`` -- ``"RGBA"`` first, then passes by name -- to ``path``.…, Every channel of an EXR by name, as the file groups them; for tests., read_exr_channels(), write_exr(), test_exr_layers_round_trip()

### Community 180 - "Reflow"
Cohesion: 0.30
Nodes (4): QWidget, A widget laid out by :class:`ReflowLayout`, sized to fit its columns. A scroll…, Add a widget at a position, rather than only at the end., Reflow

### Community 181 - "VideoSettings"
Cohesion: 0.09
Nodes (23): ffmpeg_path(), open_writer(), Path, How long the film runs and what it is written as. Everything here is about time…, One stage's hold, in whole milliseconds. The encoders are driven off this…, How many input frames the stage at ``index`` of ``count`` takes. One, except…, How long the stage at ``index`` of ``count`` is held for., How long the whole film runs, in seconds. (+15 more)

### Community 182 - "._add_skeleton"
Cohesion: 0.22
Nodes (4): Add an empty skeleton, for a chain to be clicked into., Stand a proportioned humanoid skeleton in the model's box., Grow a skeleton out of the armature chosen in the box., Record a structural edit the viewport's tool worked out.

### Community 183 - "TriangleIndex"
Cohesion: 0.29
Nodes (6): Picking about a hundred times faster, Morton-curve leaf boxes for picking, Picking accelerator, built on first use and kept for the mesh's life., Leaf bounding boxes over a Morton-sorted triangle list., TriangleIndex, test_an_empty_index_returns_no_candidates()

### Community 184 - ".bone_at"
Cohesion: 0.29
Nodes (6): JointRef, _project_many(), The nearest unlocked joint of a visible skeleton under the cursor., The bone under the cursor, named by the joint at its far end. Taking hold of a…, Every point in widget pixels, ``None`` where one is behind the camera., _segment_distance()

### Community 185 - "SculptCache"
Cohesion: 0.33
Nodes (5): Holds the working state between one turn of the sliders and the next.…, The fit these settings ask for, refitting only if it has gone stale. The fit is…, The stand-in these settings ask for, or ``None`` for the model itself., SculptCache, test_the_cache_re_cuts_the_form_when_the_wire_moves()

### Community 186 - "ModelPanel"
Cohesion: 0.06
Nodes (14): ModelPanel, QTreeWidgetItem, Bind the panel to the viewport's transform tool., Reflect the tool state without re-emitting the toggle., Choose the gesture, from the menu or a key., Rebuild the tree from the store, with the active object current., Offer every object the active one could hang from., The objects whose rows are selected, in list order. (+6 more)

### Community 187 - "PreferenceStore"
Cohesion: 0.14
Nodes (12): PreferenceStore, QObject, QSettings, _qcolor(), Push the preferences that something in the process holds a copy of.…, A core colour triple as the Qt colour the palette wants., The preferences, and one signal saying they have changed. A single instance,…, Adopt ``value``, push what has to be pushed, and say so. Always announces, even… (+4 more)

### Community 188 - "AnnotatePanel"
Cohesion: 0.19
Nodes (3): AnnotatePanel, Arms the annotate tool and edits the brush it paints with., Reflect the tool state without re-emitting the toggle.

### Community 189 - "ThreadWakeLock"
Cohesion: 0.22
Nodes (4): Hold sleep off, or stop holding it, whichever is not already true., Drop the request, if one is out. Safe to call more than once., Holds sleep off from a thread of its own, for as long as some work runs. For a…, ThreadWakeLock

### Community 190 - "test_render_panel.py"
Cohesion: 0.14
Nodes (6): app(), panel(), fixture, The Render panel and the Render window, offscreen., test_dlss_restores_normal_preview_on_failure(), test_neural_rendering_controls_write_their_settings()

### Community 192 - "._menu_action"
Cohesion: 0.40
Nodes (4): _plain(), QAction, A menu entry's text as a name: no accelerator ampersand, no trailing dots., Add a menu entry, optionally with a window-wide shortcut. Given a ``command``…

### Community 193 - "ui/hotkeys.py"
Cohesion: 0.08
Nodes (35): ask_for(), assign(), command_for(), control_of(), decorate(), describe(), forget(), group_of() (+27 more)

### Community 194 - "test_contour_shading.py"
Cohesion: 0.29
Nodes (5): parametrize, The contour shading mode: slices across the form, read off it like a map., test_a_custom_direction_is_normalised_and_an_empty_one_falls_back(), test_the_density_floor_keeps_the_spacing_finite(), test_the_slices_face_the_way_that_was_asked()

### Community 195 - ".refresh_list"
Cohesion: 0.29
Nodes (3): The landmarks in the preset's own order, top of the figure down. Placement…, Rebuild the tree from the store, keeping the tool's selection shown. A node…, Rebuild the landmark list, keeping the row the panel is editing.

### Community 196 - "test_the_disc_samples_where_the_shader_would"
Cohesion: 0.33
Nodes (6): parametrize, ``sampleMatcap``, transcribed from the GLSL, for a camera down +z. Deliberately…, The mapping :func:`sample` uses, for one normal rather than a grid., _shader_uv(), test_the_disc_samples_where_the_shader_would(), _widget_uv()

### Community 197 - "GuideRun"
Cohesion: 0.40
Nodes (3): GuideRun, Begin a preset run against an armature already in the store., A guided preset part-way through. The index walks the preset's own list rather…

### Community 200 - "ViewportMenu"
Cohesion: 0.21
Nodes (6): MenuEditor, QDialog, QMenu, The viewport's ordered selection of existing menu actions., ViewportMenu, test_viewport_menu_and_render_device()

### Community 201 - "FormRun"
Cohesion: 0.40
Nodes (3): FormRun, Begin a run against a form already in the store., A guided form part-way through.

### Community 202 - "plane_count"
Cohesion: 0.33
Nodes (5): _along(), plane_count(), Where a detail setting sits on its slider, 0 to 1., How many planes a detail setting asks for. See :attr:`PlaneSettings.axis_count`., How much of a turn in the surface one plane covers, in degrees. Linear in…

### Community 203 - "_AxisBox"
Cohesion: 0.36
Nodes (4): _AxisBox, QDoubleSpinBox, QWidget, A spin box with its axis letter written faintly down its left.

### Community 204 - "test_typing_past_the_geometry_slider_buys_a_finer_lattice_and_nothing_else"
Cohesion: 0.33
Nodes (5): lattice_fineness(), How much finer than usual a detail setting asks the lattice to be. One at the…, How much finer than usual the geometry's lattice is worked on., The slider's own end already asks for every plane a fit will give, so what a…, test_typing_past_the_geometry_slider_buys_a_finer_lattice_and_nothing_else()

### Community 205 - "_WindowsBackend"
Cohesion: 0.25
Nodes (5): ``SetThreadExecutionState``: a flag on this thread, not a handle. The flags…, _WindowsBackend, skipif, The flag the viewer sets is the one Windows reports back afterwards., test_windows_really_sets_the_execution_state()

### Community 206 - ".plane_span_deg"
Cohesion: 0.33
Nodes (3): Roughly how much of a turn one of those planes covers, in degrees., The plane size of whichever mode is running., Roughly how much of a turn one of those planes covers, in degrees.

### Community 207 - "_MacBackend"
Cohesion: 0.33
Nodes (3): c_void_p, _MacBackend, An IOKit power assertion, held by id until it is released.

### Community 208 - "coarse_lattice"
Cohesion: 0.33
Nodes (6): app(), coarse_lattice(), fixture, MonkeyPatch, One Qt application for the whole run; offscreen, so CI needs no display.…, Read every model on a small lattice, so the suite stays quick.

### Community 209 - ".column_of"
Cohesion: 0.25
Nodes (3): How many columns this layout would break into at ``width``., Which column a widget currently sits in, or -1 if it is not laid out., How many columns the widget is currently broken into.

### Community 210 - "gpu.py"
Cohesion: 0.50
Nodes (4): jit, CUDA path tracing with the same integrator and film sums as the CPU. Keep the…, _trace(), accumulate()

### Community 212 - ".install"
Cohesion: 0.29
Nodes (6): QApplication, Put the rule in place for every switch in the application., The theme makes a check box a button; Qt still thinks it is a tick box. Left…, Alt and a drag copies a control; that gesture must reach its own filter., test_a_switch_answers_a_press_anywhere_on_its_face(), test_alt_is_left_alone_so_a_switch_can_still_be_copied()

### Community 213 - "HotkeyDialog"
Cohesion: 0.50
Nodes (3): HotkeyDialog, QDialog, One keystroke for one command, and the question if it is already taken.

### Community 214 - "sample_count"
Cohesion: 0.50
Nodes (3): How many samples the framebuffer bound right now is drawing with. One where…, sample_count(), How many samples this view is really drawing with, or ``None``. Asked of GL…

### Community 216 - "coarse_lattice"
Cohesion: 0.50
Nodes (4): coarse_lattice(), fixture, MonkeyPatch, Read every model on a small lattice, so the suite stays quick.

### Community 218 - "quad"
Cohesion: 0.67
Nodes (3): fixture, quad(), Two triangles covering the unit square on the z = 0 plane.

### Community 219 - "_height_of"
Cohesion: 0.40
Nodes (3): _height_of(), QSize, How tall an item needs to be once it has been given ``width``.

### Community 230 - "app"
Cohesion: 0.67
Nodes (3): app(), fixture, One offscreen Qt application for the run; see test_film_recorder.

## Knowledge Gaps
- **71 isolated node(s):** `refview`, `FunctionTable`, `OptixDenoiserOptions`, `OptixDenoiserGuideLayer`, `OptixDenoiserLayer` (+66 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Mesh` connect `Mesh` to `main_window.py`, `SceneObject`, `trace/scene.py`, `ExportLook`, `BodyRegionSettings`, `test_skeleton.py`, `RenderSettings`, `autoskin.py`, `SurfacePicker`, `plane_axes`, `ViewerState`, `Skeleton`, `viewport.py`, `plane_solids.py`, `PoseTool`, `mesh_renderer.py`, `state.py`, `test_skin.py`, `plane_volume.py`, `.start`, `test_plane_clusters.py`, `convex.py`, `Hit`, `test_trace_integrator.py`, `gltf_loader.py`, `ExportVideoDialog`, `SkinEdit`, `raycast_mesh`, `body_regions.py`, `core/__init__.py`, `vertex_weights`, `cube`, `TriangleIndex`, `FilmExport`, `SculptCache`, `pose_panel.py`, `auto_skin`, `test_forms.py`, `_wires`, `Rig`, `PrimaryForm`, `test_objects.py`, `test_plane_solids.py`, `FrameTarget`, `SectionSettings`, `quad`, `PlaneSettings`, `step`, `FormStore`, `Path`, `test_body_regions.py`, `test_spatial.py`, `lumpy`, `.source_mesh`, `compute_vertex_normals`, `forms.py`?**
  _High betweenness centrality (0.139) - this node is a cross-community bridge._
- **Why does `ViewerState` connect `ViewerState` to `test_preferences.py`, `main_window.py`, `Viewport`, `SceneObject`, `Panel`, `MainWindow`, `BodyRegionSettings`, `SurfacePicker`, `Armature`, `Viewer tools`, `CameraPanel`, `viewport.py`, `PoseTool`, `test_planes_panel.py`, `MeasurePanel`, `state.py`, `test_skin.py`, `test_workspace_layout.py`, `SkinEdit`, `body_regions.py`, `test_matcap_preview.py`, `auto_skin`, `test_render_panel.py`, `test_objects.py`, `test_custom_panels.py`, `test_forms_panel.py`, `RenderWindow`, `test_elements.py`, `RenderController`, `test_body_regions.py`, `.source_mesh`, `Task`, `ViewportOverlay`, `test_trace_neural.py`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Why does `Viewport` connect `Viewport` to `._upload_sculpt`, `._sync_scene`, `main_window.py`, `AnnotateTool`, `ExportLook`, `trace/scene.py`, `MainWindow`, `test_preferences.py`, `RenderSettings`, `SurfacePicker`, `ViewerState`, `._picker`, `viewport.py`, `PoseTool`, `.stage_images`, `film_export.py`, `._place_armature_node`, `ExportVideoDialog`, `FilmExport`, `PrimaryForm`, `test_objects.py`, `._active_changed`, `.film`, `ObjectTool`, `ArmatureTool`, `NavigationController`, `._place_form_landmark`, `.mouseMoveEvent`, `ViewportRenderPreview`, `sample_count`, `PlaneSettings`, `.mouseReleaseEvent`, `.paintGL`, `ViewportOverlay`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Are the 60 inferred relationships involving `Mesh` (e.g. with `AutoSkin` and `AutoSkinError`) actually correct?**
  _`Mesh` has 60 INFERRED edges - model-reasoned connections that need verification._
- **Are the 14 inferred relationships involving `ViewerState` (e.g. with `MainWindow` and `OverlayParts`) actually correct?**
  _`ViewerState` has 14 INFERRED edges - model-reasoned connections that need verification._
- **Are the 21 inferred relationships involving `Viewport` (e.g. with `_Encoder` and `ExportLook`) actually correct?**
  _`Viewport` has 21 INFERRED edges - model-reasoned connections that need verification._
- **Are the 4 inferred relationships involving `Camera` (e.g. with `BookmarkStore` and `CameraBookmark`) actually correct?**
  _`Camera` has 4 INFERRED edges - model-reasoned connections that need verification._