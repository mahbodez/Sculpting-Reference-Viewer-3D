# Graph Report - reference-viewer  (2026-12-14)

## Corpus Check
- 228 files · ~590,776 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 7069 nodes · 16633 edges · 232 communities (222 shown, 10 thin omitted)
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
- core/camera.py
- SceneRenderer
- autoskin.py
- OptixDenoiser
- plane_clusters.py
- Armature
- environment.yml
- ViewerState
- Skeleton
- build_form
- CameraPanel
- PosePanel
- ShaderProgram
- PoseTool
- test_planes_panel.py
- MeasurePanel
- Camera
- test_skin.py
- SectionPanel
- clay_lumps
- ControlsWindow
- DenoiseService
- ShadingPanel
- FilmRecorder
- symbol_button
- test_plane_clusters.py
- WakeLock
- integrator.py
- lights.py
- Frame
- film_export.py
- test_trace_integrator.py
- ndarray
- FrameBar
- ValueSlider
- Rig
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
- test_skeleton.py
- tasks.py
- auto_skin
- form_group
- test_forms.py
- application.py
- render_frame.py
- pose_panel.py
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
- test_session.py
- Measurement
- ViewportRenderPreview
- MatcapPanel
- ReplaceItems
- elements/__init__.py
- state.py
- RenderWindow
- test_elements.py
- Mesh
- RenderController
- ReflowLayout
- OrientationSettings
- _wires
- FormStore
- clone.py
- armature_panel.py
- Path
- plane_axes
- SetAttributes
- ProgressCard
- plane_count
- skin_detail.py
- test_tasks.py
- materials.py
- DockTitle
- test_reflow.py
- Path
- Task
- AddItem
- .__init__
- test_open_files.py
- sampler.py
- session.py
- neural.py
- ViewportOverlay
- test_camera.py
- ArmatureStore
- RenderSettings
- compute_vertex_normals
- test_trace_neural.py
- forms.py
- Cuda
- ._upload_sculpt
- ._sync_scene
- render_window.py
- AnnotateTool
- ExportLook
- Panel
- preview
- widgets.py
- load_mesh
- Release
- RenderJob
- test_viewport_markers.py
- VideoError
- core/__init__.py
- vec.py
- MatcapPreview
- ._picker
- in_flight
- shader_files.py
- MarkerVisibility
- MatcapSettings
- SurfacePicker
- solid_count
- plane_volume.py
- mesh_renderer.py
- Session
- NeuralService
- RenderView
- theme.py
- geometry.py
- ._export_surface
- render_controller.py
- Workspace
- wakelock.py
- mesh_io.py
- FakeEngine
- Human Skin renderer
- test_navigation.py
- ndarray
- test_plane_film.py
- ._place_armature_node
- TaskRunner
- surface_of
- test_trace_bvh.py
- Path tracer
- TriangleIndex
- SkinEdit
- ._build
- picking.py
- record
- .slice
- write_exr
- Reflow
- VideoSettings
- OpenRequests
- matcap_panel.py
- SectionGizmo
- lzw
- ModelPanel
- ui/preferences.py
- AnnotatePanel
- ThreadWakeLock
- test_render_panel.py
- release.yml
- ._build_menus
- ui/hotkeys.py
- Film
- .update_enabled
- test_trace_jit.py
- test_trace_lights.py
- save_display
- .source_mesh
- ViewportMenu
- FormRun
- _shifts
- ColorButton
- stone_field
- _WindowsBackend
- ._place_joint
- _MacBackend
- section
- .column_of
- ._build
- ._place_form_landmark
- .install
- .pan
- sample_count
- .cancel
- MeshBuffers
- ._on_bone_toggled
- TaskBanner
- _height_of
- ._place_banner
- UpAxis
- _back_inside
- kept_off
- _wire_frame
- share_cuda_context
- .film_changed
- box
- panel
- ._scene_center
- app
- test_an_attribute_beats_a_group_title_to_a_name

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
- `Terracotta clay matcap` --shares_data_with--> `available_matcaps()`  [INFERRED]
  resources/matcaps/clay_terracotta.png → src/refview/paths.py
- `The cut interior is flooded flat` --rationale_for--> `SceneRenderer`  [INFERRED]
  README.md → src/refview/render/mesh_renderer.py
- `Every document edit is a command` --rationale_for--> `SetAttributes`  [EXTRACTED]
  README.md → src/refview/core/commands.py

## Import Cycles
- 3-file cycle: `src/refview/ui/elements/__init__.py -> src/refview/ui/elements/clone.py -> src/refview/ui/elements/slider.py -> src/refview/ui/elements/__init__.py`
- 4-file cycle: `src/refview/ui/elements/__init__.py -> src/refview/ui/elements/custom.py -> src/refview/ui/elements/clone.py -> src/refview/ui/elements/slider.py -> src/refview/ui/elements/__init__.py`

## Hyperedges (group relationships)
- **The bundled matcap set** — resources_matcaps_clay_terracotta_matcap, resources_matcaps_charcoal_matcap, resources_matcaps_jade_matcap, resources_matcaps_steel_matcap, resources_matcaps_studio_white_matcap, resources_matcaps_wax_skin_matcap, tools_generate_matcaps_matcappreset, tools_generate_matcaps_render [INFERRED 0.85]
- **The four generic undo commands** — src_refview_core_commands_setattributes, src_refview_core_commands_additem, src_refview_core_commands_removeitem, src_refview_core_commands_replaceitems, src_refview_core_history_command, readme_every_edit_is_a_command [EXTRACTED 1.00]
- **Windows binary-compatibility decisions** — readme_pyside6_pinned_below_68, environment_pip_installed_binaries, environment_python_311, github_workflows_release_pyinstaller_build [INFERRED 0.75]

## Communities (232 total, 10 thin omitted)

### Community 0 - "SettingsWindow"
Cohesion: 0.14
Nodes (11): The preferences as they stand. Treat as read-only; use :meth:`set`., QWidget, Fill in the groups. A switch with nothing to put in the caption column is given…, Every command with its keys, each key a box that takes one keystroke. The list…, The one button that is not a preference, and what the window is for., Say what the view is really drawing with, beside what was asked for. A sample…, Put one field back into the store, which applies and saves it., Pull every control back into line with the store. Run when the window is built,… (+3 more)

### Community 1 - "test_preferences.py"
Cohesion: 0.07
Nodes (44): _clamp(), Preferences, Everything above, in one object, which is what gets saved and applied., Read preferences back, keeping whatever makes sense and no less. A field that…, Pull anything out of range back into it. The window cannot produce these…, Read the preferences off the machine. Never raises., app(), model() (+36 more)

### Community 2 - "update_check.py"
Cohesion: 0.10
Nodes (31): check_for_update(), fetch_latest_release(), is_newer(), _macos_root_certificates(), _padded(), parse_version(), RuntimeError, Ask GitHub whether a newer release exists. The check is deliberately small and… (+23 more)

### Community 3 - "Viewport"
Cohesion: 0.04
Nodes (24): QOpenGLWidget, Film, Free every GL object while the owning context is still current., Arm one tool, disarming the rest. Only one gesture can own the left button, so…, Drop whatever gesture is half-finished, without disarming the tool., One of the renderer's :data:`~refview.render.mesh_renderer.ANTIALIASING_MODES`., Renders the scene and turns mouse gestures into camera and tool actions., Use the same cached visibility test for bones and all point markers. (+16 more)

### Community 4 - "SceneObject"
Cohesion: 0.06
Nodes (27): _bare(), duplicate_object(), merge_objects(), ObjectSettings, ObjectStore, ndarray, Snapshot, What a parent's state means for its children, and how the tools scale. Each is… (+19 more)

### Community 5 - "trace/scene.py"
Cohesion: 0.07
Nodes (57): IntEnum, filter_table(), ndarray, The inverse cumulative distribution of a separable filter, as offsets in…, quantize_region(), Display values to 8-bit RGBA, rounding to nearest., empty_geometry(), flatten() (+49 more)

### Community 6 - "MainWindow"
Cohesion: 0.05
Nodes (19): MainWindow, QMainWindow, The document this window edits., Open the window that writes the film of a form's making to a file. Nothing is…, Keep the menu entry agreeing with the panel's own checkbox., Put every panel button and menu entry where the tools now stand. Only one tool…, Swap between the eraser and the drawing mode it was called from., Path-trace the view, at the Render panel's size, into the Render window. (+11 more)

### Community 7 - "Stroke"
Cohesion: 0.06
Nodes (35): AnnotationStore, ndarray, Half-open index ranges of the contiguous ``True`` regions of ``mask``., An ordered collection of strokes, oldest first., The live list; the undo commands operate on it directly., Strokes with the points within ``radius`` of ``center`` rubbed out. Returns…, One painted polyline lying on the surface., Normals padded to match the points, so callers can zip them freely. (+27 more)

### Community 8 - "GifWriter"
Cohesion: 0.08
Nodes (27): _bayer(), _blocks(), GifWriter, _indices(), _lookup(), palette_of(), ndarray, Path (+19 more)

### Community 9 - "core/camera.py"
Cohesion: 0.05
Nodes (60): Quat, Projection, Enum, str, Interactive camera model driving both perspective and orthographic views., Projection used by :class:`Camera`., compose(), euler_to_quat() (+52 more)

### Community 10 - "SceneRenderer"
Cohesion: 0.04
Nodes (52): EnvironmentMap, An HDRI read and made ready for the renderer. Built off the thread., What the radiance is multiplied by so that :attr:`peak` comes out at one. One…, A turn about the vertical axis, as a 3x3 matrix., rotation_y(), environment_matrix(), light_rig(), LightRig (+44 more)

### Community 11 - "autoskin.py"
Cohesion: 0.05
Nodes (45): _baked_rest(), _conjugate_gradients(), _CotLaplacian, _envelope_weights(), _Graph, _heat_weights(), _joint_distances(), _nearest_weights() (+37 more)

### Community 12 - "OptixDenoiser"
Cohesion: 0.07
Nodes (27): FunctionTable, OptixDenoiserGuideLayer, OptixDenoiserLayer, OptixDenoiserOptions, OptixDenoiserParams, OptixDenoiserSizes, OptixDeviceContextOptions, OptixImage2D (+19 more)

### Community 13 - "plane_clusters.py"
Cohesion: 0.07
Nodes (37): _compact(), _consensus(), _cut(), _first_planes(), _fit(), _leaves(), neighbour_agreement(), Patches (+29 more)

### Community 14 - "Armature"
Cohesion: 0.04
Nodes (54): Armature, ArmatureNode, Bone, ndarray, Point3, The end that is not ``index``., A graph of nodes and the bones joining them. When it came from a preset the…, Every node position as ``(n, 3)``. (+46 more)

### Community 15 - "environment.yml"
Cohesion: 0.40
Nodes (5): numpy, PySide6 and PyOpenGL installed with pip, Python 3.11 from conda-forge, refview conda environment, refview, PySide6 pinned below 6.8

### Community 16 - "ViewerState"
Cohesion: 0.05
Nodes (29): Command, ndarray, Write ``obj``'s turn and scale into its mesh, leaving it standing as it is.…, A parenting policy changed: what is shown and how solid may have too., Turn every object the same way; see :meth:`set_object_orientation`. For files…, Turn one object, bringing the marks made on it along. Measurements,…, The 4x4 that takes a point on the old rest mesh onto the new one. A point sits…, Carry the measurements, annotations, armature and forms through ``carry``. (+21 more)

### Community 17 - "Skeleton"
Cohesion: 0.04
Nodes (38): Joint, _matrix16(), _pose_matrices(), ndarray, Whether the pose differs from the rest at all., A copy with the rest translation replaced and the frame kept., A tree -- or a forest -- of joints and the pose they stand in., Every joint, parents before children. A file may list a child before its… (+30 more)

### Community 18 - "build_form"
Cohesion: 0.10
Nodes (33): merged(), Several flat meshes as one, or ``None`` when there is nothing to draw., build_form(), built_count(), form_mesh(), freeform_landmark(), landmark_signature(), ndarray (+25 more)

### Community 19 - "CameraPanel"
Cohesion: 0.11
Nodes (9): CameraPanel, QListWidgetItem, Take the planes in hand where the fit left them, or hand them back., Update the projection controls only. The camera changes on every frame of an…, Start editing the selected view's name in place., Jump to a stored view by index., Step to the next or previous stored view, wrapping around., Edits the projection and manages the saved camera positions. (+1 more)

### Community 20 - "PosePanel"
Cohesion: 0.08
Nodes (13): PosePanel, QTreeWidgetItem, The skeleton the panel is about: the selected row's, else the last., Highlight a row, in the tree and in the view., Highlight the row for a joint picked in the view., Run a row's edit once Qt has finished delivering the current signal., Arms the pose tool, lists the joints and poses the selected one., Adopt the viewport's tools: the pose tool, and the armature's for its selection. (+5 more)

### Community 21 - "ShaderProgram"
Cohesion: 0.14
Nodes (7): ndarray, RuntimeError, Raised when a shader fails to compile or link., Upload a row-major numpy 4x4, transposing for GL's column-major., Compiles a vertex/fragment pair and caches its uniform locations. Uniform…, ShaderError, ShaderProgram

### Community 22 - "PoseTool"
Cohesion: 0.10
Nodes (32): PoseTool, The pose shift that puts joint ``index`` at ``target``, children and all., Turns pulls on joints into pose edits, and clicks into new joints., Where a pulled joint is being pulled to. Across the camera-facing plane through…, app(), _arm(), _event(), _front_camera() (+24 more)

### Community 23 - "test_planes_panel.py"
Cohesion: 0.08
Nodes (21): _names(), The Planes panel, where the clay is told which armature to build on. Most of…, It is a reordering of the making, not a structural edit, so an armature derived…, The question in front of this list is what one more step of Detail would buy,…, A session saved with two wires and reopened with one has to come back as…, Or there would be no way to turn one back on., A limb is four bones, and deciding not to block the arms in is one decision.…, It is rebuilt on every change, and ticking one row of a selected limb would be… (+13 more)

### Community 24 - "MeasurePanel"
Cohesion: 0.13
Nodes (8): MeasurePanel, QTreeWidgetItem, Reflect the tool state without re-emitting the toggle., Rebuild the tree from the store, preserving the selected row., Commit a renamed or re-checked row, if anything actually changed., Run a row's edit once Qt has finished delivering the current signal. Committing…, Lock or unlock one measurement, making its endpoints draggable., Lists saved measurements and controls how they are drawn.

### Community 25 - "Camera"
Cohesion: 0.08
Nodes (19): Camera, ndarray, Near/far planes fitted to the scene bounding sphere., The near and far planes this frame: the fitted ones, unless set by hand. A…, Ray through a pixel, as ``(origin, unit direction)``. ``x``/``y`` are Qt widget…, Rays through a batch of pixels, as ``(origins, unit directions)``, ``(N, 3)``…, Project a world point to ``(x, y, ndc_depth)`` in widget pixels., Project ``(N, 3)`` world points to ``(xs, ys, ndc_depths)`` in widget pixels. (+11 more)

### Community 26 - "test_skin.py"
Cohesion: 0.06
Nodes (38): _area(), build_bvh(), ndarray, A bounding-volume hierarchy over triangle boxes, built by the surface-area…, Half the surface area of boxes; nought for an empty (inverted) one., Build the tree over triangle boxes. Returns the triangle order, and per node…, build_scene(), ndarray (+30 more)

### Community 27 - "SectionPanel"
Cohesion: 0.11
Nodes (14): Enum, str, Cutting the model open with planes. A section is described by one plane -- an…, The direction the section plane faces., Which side of the plane survives the cut., SectionAxis, SectionMode, Cross-section controls: the cutting plane, what it keeps and how it reads. (+6 more)

### Community 28 - "clay_lumps"
Cohesion: 0.14
Nodes (20): _box_facings(), clay_lumps(), clay_pieces(), fit_piece(), _frame(), grow_piece(), join_pieces(), piece_bounds() (+12 more)

### Community 29 - "ControlsWindow"
Cohesion: 0.22
Nodes (6): ControlsWindow, QWidget, The window the controls reference is read in. It was a message box, which is…, A scrolled, searchable page of prose., Find the next occurrence, wrapping round the end., Open the controls reference. A message box was the wrong container for this: it…

### Community 30 - "DenoiseService"
Cohesion: 0.07
Nodes (34): DenoiseSettings, atrous(), ndarray, ``(h, w, 3)`` light in, smoothed light out. ``noise`` is the expected error of…, DenoiseRequest, DenoiserInfo, DenoiseService, gpu_name() (+26 more)

### Community 31 - "ShadingPanel"
Cohesion: 0.13
Nodes (8): Chooses the shading model and edits its light and surface parameters., Pick an HDRI from disk and light with it., List the bundled HDRIs, and the one in use if it is from elsewhere., Put the light's numbers back in line with the settings, after a drag or an undo., Freeze the slices the way the camera faces now. The view direction is the one…, Show what this mode is actually lit and shaded by, and hide the rest. A matcap…, ShadingPanel, test_a_copied_group_still_drives_the_originals()

### Community 32 - "FilmRecorder"
Cohesion: 0.07
Nodes (35): QThread, FilmRecorder, Film, QObject, The film being recorded, or the last one finished., Whether a film is being made right now., The film already held for ``key``, if there is one., Stop any recording in flight and forget what it was making. The thread is asked… (+27 more)

### Community 33 - "symbol_button"
Cohesion: 0.17
Nodes (12): QTreeWidget, QPushButton, QWidget, Add a group below the list rather than to the panel root., The points the preset was built from, and the means to move them. Its own list…, A strip of buttons that one form row can show or hide as a unit., _row(), _ObjectTree (+4 more)

### Community 34 - "test_plane_clusters.py"
Cohesion: 0.05
Nodes (60): flatness(), How much each vertex's opinion of its plane is worth, 0 to 1., angle_deg(), bent_plate(), cube(), lumpy(), ndarray, parametrize (+52 more)

### Community 35 - "WakeLock"
Cohesion: 0.17
Nodes (13): Holds sleep off while the window that owns it is the one in front. The class…, WakeLock, Broken, The wake lock: it must ask once, drop once, and never take the viewer down., A backend that writes down what it was asked to do., A platform that refuses, the way an old or locked-down one might., The viewer must open and close normally on a machine that says no., Recorder (+5 more)

### Community 36 - "integrator.py"
Cohesion: 0.09
Nodes (41): camera_ray(), filter_offset(), Primary rays: the pixel filter, the lens, and the two projections. The pixel…, The ray through film position ``(x, y)`` in pixels, top-left origin., cap_normal(), intersect(), offset_origin(), The nearest hit along a unit ray: ``(triangle, distance, u, v)``. ``triangle``… (+33 more)

### Community 37 - "lights.py"
Cohesion: 0.14
Nodes (22): disc_hit(), env_background(), _env_frame(), env_pdf(), env_radiance(), env_sample(), _env_world(), light_row() (+14 more)

### Community 38 - "Frame"
Cohesion: 0.07
Nodes (28): carried(), _push_frame(), Nothing: each row inside the copy is linked on its own., Read a drag's payload back, or ``None`` if it is not one of ours., Make every control under ``root`` that can be copied Alt-draggable. A group is…, watch_tree(), CustomPanel, _detach() (+20 more)

### Community 39 - "film_export.py"
Cohesion: 0.07
Nodes (21): Enum, str, Quality, Turning a sequence of rendered frames into a file someone can play. A film of a…, What an artist should know before picking this one., How hard the encoder is asked to work at keeping the picture., H.264's constant-rate factor, where lower keeps more., MPEG-4's quantiser, 1 (best) to 31. (+13 more)

### Community 40 - "test_trace_integrator.py"
Cohesion: 0.15
Nodes (27): _inputs(), Whole renders: energy, determinism, the two methods, stopping, adaptive…, Under light of radiance one from everywhere, a convex matte ball shows its…, _render(), test_a_cancel_stops_the_render_promptly(), test_adaptive_sampling_spends_less_on_the_quiet_background(), test_bucket_and_progressive_make_the_same_picture(), test_no_sample_is_ever_nan() (+19 more)

### Community 41 - "ndarray"
Cohesion: 0.07
Nodes (30): _corner_groups(), _face_cross(), _gathered(), _group_normals(), loose_parts(), ndarray, Expanded triangle corners, shape ``(T, 3, 3)``., Return a copy turned by a 3x3 rotation, e.g. to fix the up axis. Rotations… (+22 more)

### Community 42 - "FrameBar"
Cohesion: 0.12
Nodes (8): FrameBar, QPainter, QSize, QWidget, The mark beside a group's name: filled when open, a ring when shut. It is the…, What colour a group's name is written in., The bar across the top of a :class:`Frame`: its name and its fold., _title_ink()

### Community 43 - "ValueSlider"
Cohesion: 0.07
Nodes (11): _pull_slider(), QSize, QWidget, Re-scale the bar, e.g. once a model's size is known., Put the bar at a value without telling anyone it moved., Grow the bar to take in a value from beyond its end., Set the value the way a hand on the control would., The value the track stands at ``x`` pixels across. (+3 more)

### Community 44 - "Rig"
Cohesion: 0.06
Nodes (49): _accessor(), _buffers(), _first_skin(), GltfLoadError, load_gltf(), _local_transform(), _primitive_geometry(), _primitive_skin() (+41 more)

### Community 45 - "ExportVideoDialog"
Cohesion: 0.09
Nodes (14): even(), ExportVideoDialog, Film, Path, QDialog, QWidget, ``value`` rounded down to a multiple of four. Two would do for H.264, which…, Where an artist says how the film should be written out. Everything on the… (+6 more)

### Community 46 - "trace/skin.py"
Cohesion: 0.13
Nodes (31): body_fetch(), bump(), dome(), _fract32(), hash4(), marks(), Human Skin, as the path tracer shades it: a port of ``render/glsl/skin.glsl``.…, Trilinear, wrapping read of the relief volume at tile coordinates ``q``. (+23 more)

### Community 47 - "landmarks.py"
Cohesion: 0.16
Nodes (20): _Build, _build_arm(), _build_leg(), _build_torso(), _humanoid_bones(), median_plane(), _mid(), mirror_point() (+12 more)

### Community 48 - "Agent Graph-First Instructions"
Cohesion: 0.50
Nodes (3): Query the graph before reading source, Run graphify update after modifying code, Copilot: graph-first repo questions

### Community 49 - "body_regions.py"
Cohesion: 0.06
Nodes (46): band_weights(), BodyMap, BodySource, bone_weights(), build_body_map(), _default_profiles(), looks_like_a_figure(), Enum (+38 more)

### Community 50 - "settings.py"
Cohesion: 0.05
Nodes (42): Shift-snapped orbiting (1.1.0), BodyRegionSettings, Where the regions come from, and what each does to the skin effects., One region's multiplier for ``effect`` after another, in :data:`REGIONS` order., build_grid(), GridLines, GridSettings, nice_step() (+34 more)

### Community 51 - "test_matcap_preview.py"
Cohesion: 0.09
Nodes (35): QPoint, _drag(), _listed(), _matcap_file(), parametrize, The matcap as its own control, and whether it tells the truth. The disc is only…, Positive rotation moves a feature clockwise, which is the way a drag goes.…, The picture follows the hand, which is the whole reason for the disc. (+27 more)

### Community 52 - "test_armature.py"
Cohesion: 0.05
Nodes (80): build_humanoid(), _kept_laying(), Turn placed landmarks into a figure's armature. Anything whose landmarks are…, Fresh bones, laid the way the armature was already laying them. The bone list…, The nodes and bones an armature's landmarks now imply. A node's name and…, rebuild(), _chain(), _derived() (+72 more)

### Community 53 - "ArmaturePanel"
Cohesion: 0.04
Nodes (31): ArmaturePanel, QTreeWidgetItem, Run a row's edit once Qt has finished delivering the current signal. Committing…, Arms the armature tool, lists its nodes and runs the guided presets., Adopt the viewport's tool, which is where the guided run lives., Reflect the tool state without re-emitting the toggle., Add an empty armature and select it., Begin a preset run against a fresh armature. (+23 more)

### Community 54 - "paths.py"
Cohesion: 0.08
Nodes (31): available_environments(), _bundled_root(), cache_dir(), environment_dir(), matcap_dir(), model_dir(), Path, Locations of the bundled resources. ``REFVIEW_RESOURCES`` overrides the search,… (+23 more)

### Community 55 - "test_hotkeys.py"
Cohesion: 0.05
Nodes (34): Command, HotkeyMap, Any, Which keys do what, as the artist has decided rather than as it ships. A hotkey…, Whether the artist has moved this command off what it ships with., Which command has these keys, if any., Every command with keys on it, declared or not, as id -> keys., Put ``keys`` on a command, taking them off whatever had them. Returns the id of… (+26 more)

### Community 56 - "FilmExport"
Cohesion: 0.09
Nodes (17): Queue, _Encoder, FilmExport, frame_bytes(), QImage, QObject, An image's pixels, packed tight, whatever padding Qt left on its rows. Qt pads…, The encoding itself, living on a thread of its own. It takes frames off a short… (+9 more)

### Community 57 - "FormsPanel"
Cohesion: 0.05
Nodes (29): FormsPanel, QTreeWidgetItem, Arms the forms tool, runs the guided presets and lists what they built., Adopt the viewport's tool, which is where the guided run lives., Reflect the tool state without re-emitting the toggle., Begin a run against a fresh form: a preset's walk, or a freeform's., Take up the selected freeform again, so more landmarks can go on it. The same…, The freeform the highlighted row belongs to, when no run is on. (+21 more)

### Community 58 - "PlanesPanel"
Cohesion: 0.17
Nodes (8): PlanesPanel, Lay one length of wire earlier or later, as one undoable step., Put the design matrix back the way it reads a figure., Breaks the form into planes, in the shading or in the geometry itself., The armature the clay is being built on, or ``None``. An index past the end of…, Re-read the armatures and what the chosen one is laying down. Called whenever…, Put the clay on all of the wire, or take it off all of it., Write which lengths of wire take clay, as one undoable step.

### Community 59 - "test_skeleton.py"
Cohesion: 0.05
Nodes (64): What to call the joint filling a humanoid slot: ``"knee.L"`` is ``"Knee L"``., role_name(), armature_from_skeleton(), build_humanoid_skeleton(), detail_joints(), humanoid_positions(), humanoid_roles(), looks_humanoid() (+56 more)

### Community 60 - "tasks.py"
Cohesion: 0.29
Nodes (6): Exception, CancelledError, Raised inside the work when it has been told to stop., _outcome(), Work that takes a while, run off the window and shown while it runs. Three…, The word a finished card ends on.

### Community 61 - "auto_skin"
Cohesion: 0.13
Nodes (35): auto_skin(), AutoSkin, bone_segments(), Skin ``mesh`` to ``skeleton``, both given in the same coordinates. The skeleton…, ``names`` with any repeat numbered, since the skin matches joints by name., Every bone as ``(start, end)`` points, and which joint each belongs to. A joint…, What :func:`auto_skin` hands back: the rig, and the joints to keep with it., unique_names() (+27 more)

### Community 62 - "form_group"
Cohesion: 0.09
Nodes (16): QComboBox, QSpinBox, The objects in the scene: what they are called, where they stand, what they…, _format_bytes(), Sets up and starts path-traced renders., What follows from the settings: the size in pixels, the memory, the notes., Look for the Neural Rendering engine again, as when its folder has changed., RenderPanel (+8 more)

### Community 63 - "test_forms.py"
Cohesion: 0.05
Nodes (77): One convex piece of a form: its hull vertices and outward-wound faces., The hull of the points with its faces bowed out; see :func:`rounded_hull`., The longest side of the box the solid sits in., Whether a point lies inside, or within ``slack`` of the surface., What is left on the ``normal @ x <= offset`` side of a plane. The hull of the…, Solid, _across(), blend_rings() (+69 more)

### Community 64 - "application.py"
Cohesion: 0.13
Nodes (20): ArgumentParser, QSplashScreen, _apply_startup_arguments(), build_parser(), _create_splash(), _fitted_title_font(), main(), Namespace (+12 more)

### Community 65 - "render_frame.py"
Cohesion: 0.11
Nodes (28): Rect, OutputSettings, How large the picture is and how it is saved., clamp_size(), frame_rect(), framed_camera(), memory_estimate(), output_size() (+20 more)

### Community 66 - "pose_panel.py"
Cohesion: 0.08
Nodes (24): JointRef, Quat4, Buried, What becomes of the part of the armature the model is standing in front of. An…, AutoSkinError, ValueError, Raised when there is nothing to skin, or nothing to skin it to., normalized_rotation() (+16 more)

### Community 67 - "PrimaryForm"
Cohesion: 0.05
Nodes (55): FormLandmarkRef, PlacedLandmark, One anatomical point the artist put on the model during a guided run., form_spec(), FormSettings, median_plane_ready(), mirror_form_landmarks(), PrimaryForm (+47 more)

### Community 68 - "Preview"
Cohesion: 0.07
Nodes (28): API, ComPtr, DXGI_FORMAT, HRESULT, ID3D11Device, ID3D11DeviceContext, NVSDK_NGX_Handle, NVSDK_NGX_Parameter (+20 more)

### Community 69 - "test_objects.py"
Cohesion: 0.11
Nodes (37): Write a mesh out; only OBJ is written, whatever the suffix asked for., save_mesh(), The triangles of ``mesh`` named by index, with only the vertices they use., submesh(), Where an object stands relative to its parent: an affine placement. Held as the…, Transform, app(), _key() (+29 more)

### Community 70 - "framebuffer.py"
Cohesion: 0.06
Nodes (21): AccumTarget, bind_default(), ColorTarget, current_framebuffer(), DepthTarget, GeometryTarget, Offscreen render targets used by the high-quality, ghost and smoothing passes.…, A depth-only framebuffer, sampled afterwards as a texture. (+13 more)

### Community 71 - "test_plane_solids.py"
Cohesion: 0.04
Nodes (94): plane_regions(), Break the surface into patches and merge them back into planes., A stand-in for ``mesh`` blocked in out of ``planes``, worked from one side. The…, sculpt_mesh(), The same the other way about: a lump adds material, so the form grows., A film nobody is waiting for any more is abandoned rather than finished.…, The claim the whole feature rests on, checked against the real thing. Not…, test_a_recording_can_be_stopped_part_way() (+86 more)

### Community 72 - "ObjectTool"
Cohesion: 0.12
Nodes (14): _axis_param(), Gizmo, _Grip, ObjectTool, ndarray, The three directions the arms run along, in world space. A move and a turn are…, Where the gizmo for an object at ``world`` falls on screen, or ``None`` if…, Which handle a screen point is over: ``"centre"``, ``"x"``, ``"y"``, ``"z"`` or… (+6 more)

### Community 73 - "PathTraceSettings"
Cohesion: 0.09
Nodes (23): _copy(), PathTraceSettings, Keep loaded settings finite and inside what the panel and the tracer allow., A deep copy of nested dataclasses, cheap enough for every render., _resolve(), Film, What of the settings a rendered picture shows, as a key. The viewport preview…, trace_settings_key() (+15 more)

### Community 74 - "ArmatureTool"
Cohesion: 0.07
Nodes (37): LandmarkRef, ArmatureSettings, How the armature is drawn, and how new nodes are placed., ArmatureTool, Handle, The landmarks still to place, in order, the current one first., The landmark the artist is being asked for right now., How many landmarks are placed, out of how many will be asked for. (+29 more)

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
Cohesion: 0.10
Nodes (24): ndarray, Unit plane normal, honouring the flip toggle., The half-spaces the current mode cuts with; empty when disabled., Line segments where ``plane`` cuts ``mesh``, shape ``(n, 2, 3)``. Every…, Unit axis, or ``None`` for a custom direction., A half-space: everything past ``offset`` along ``normal`` is cut away., Signed distance of each point; positive means cut away., How the model is cut open, and how the cut is drawn. (+16 more)

### Community 79 - "core/preferences.py"
Cohesion: 0.12
Nodes (18): _as_kind_of(), equal(), _fill(), FolderPreferences, InterfacePreferences, NavigationPreferences, Any, What the artist prefers, as distinct from what the document says. There are two… (+10 more)

### Community 80 - "core/environment.py"
Cohesion: 0.06
Nodes (64): direction_to_uv(), dominant_light(), downsized(), EnvironmentLoadError, evaluate_sh(), _exr_rgb(), _halve(), irradiance_sh() (+56 more)

### Community 81 - "NavigationController"
Cohesion: 0.08
Nodes (18): DragMode, NavigationController, Enum, ndarray, Mouse-gesture to camera-motion mapping. Orbiting pivots on the point where the…, Orbit in whole increments of ``step`` degrees from the drag's start., Zoom by wheel notches, keeping the point under the cursor fixed. ``anchor`` is…, Degrees of yaw per pixel, signed by whether the drag is inverted. (+10 more)

### Community 82 - "._apply"
Cohesion: 0.21
Nodes (6): Slot that writes one field of the light settings., Slot that writes one field of the surface settings., Slot that writes one field of the high-quality settings., Slot that writes one field of the pedestal settings., Slot that writes one field of the contour shading settings., Slot that writes one field of the grid settings.

### Community 83 - "._commit_objects"
Cohesion: 0.06
Nodes (24): concatenated(), Several meshes as one, in the coordinates they already stand in. The units are…, ObjectsEdit, Snapshot, A copy of ``obj``'s mesh on top of it, made active, as one undo step., Scale ``objects`` so each is the size of the active one, as one undo step. The…, The largest of ``obj``'s three extents as it stands in the world., ``rest`` as the bound skeleton poses it, or ``rest`` itself. Skinning is done… (+16 more)

### Community 84 - "test_forms_panel.py"
Cohesion: 0.11
Nodes (30): app(), _click(), panel(), _pending(), _pick(), _place_all(), fixture, The Forms panel: the guided run it drives, and the document it writes. The… (+22 more)

### Community 85 - "test_session.py"
Cohesion: 0.09
Nodes (20): Session persistence, measurements and bookmarks., The slider is linear in how much of a turn one plane covers., A step of the slider is worth a fixed share more planes, not a fixed number of…, The ceiling went from 64 planes to 256 without moving the slider under anyone:…, The panel edits the settings; the fit has to be told what they are., Both modes answer in degrees of turn, so the panel can just ask., Version 1 files predate the annotation layer and the endpoint lock., Version 6 files predate panels being something a session could carry. (+12 more)

### Community 86 - "Measurement"
Cohesion: 0.11
Nodes (12): Measurement, MeasurementStore, ndarray, The live list; mutate through the methods below where possible., Append a measurement, auto-naming it when no name is supplied., A straight distance between two points on the model surface., Distance in scene units., One end of the measurement, ``0`` for the start and ``1`` for the end. (+4 more)

### Community 87 - "ViewportRenderPreview"
Cohesion: 0.11
Nodes (12): neural_service(), The one Neural Rendering thread the whole window shares; see…, ndarray, QImage, QObject, Hold the preview still while a render runs, and pick it up again after., The picture to draw over a ``width`` by ``height`` view, or ``None`` for the GL…, The best picture there is: enhanced, denoised, or as it is. (+4 more)

### Community 88 - "MatcapPanel"
Cohesion: 0.15
Nodes (9): MatcapPanel, Picks the matcap image and tunes how it is sampled., A draggable split: thumbnails above, adjustments below. The gallery is the one…, The disc was dragged: show the renderer and the numbers what it did., A different matcap: the disc draws whichever one is on the model., Put the numbers back in line with the settings, and redraw the disc. Separate…, It is the panel's main control; a click on a bar must not take it away., test_the_disc_draws_the_matcap_that_is_on_the_model() (+1 more)

### Community 89 - "ReplaceItems"
Cohesion: 0.13
Nodes (7): Any, Command, Delete the item at ``index``, putting it back in place on undo., Swap the whole contents of a document list. Used for bulk edits -- clearing the…, RemoveItem, ReplaceItems, test_replace_items_covers_bulk_edits()

### Community 90 - "elements/__init__.py"
Cohesion: 0.10
Nodes (22): The widgets the panels are built out of, and the rules they follow. Four ideas,…, can_take_key(), is_hotkey_click(), KeyGesture, QObject, QWidget, The gesture that puts a key on a control: Ctrl/Cmd, Alt and a click. It sits…, Whether a mouse press is the assignment gesture rather than a click. (+14 more)

### Community 91 - "state.py"
Cohesion: 0.07
Nodes (31): AnnotateMode, Enum, str, Freehand annotations painted onto the model surface. A stroke is a polyline of…, What the annotate tool does with a drag. The first three describe the shape a…, The handful of undoable edits the whole application is built from.…, Undo/redo stack. Every document edit is expressed as a :class:`Command` that…, Named point-to-point measurements and their presentation options. (+23 more)

### Community 92 - "RenderWindow"
Cohesion: 0.14
Nodes (8): A render, finished or under way, and everything needed to show and save it., RenderResult, QWidget, The status line: pass, samples, time, speed, threads, memory., The window renders are shown in; made once and kept., RenderWindow, stats_text(), test_the_render_window_develops_and_saves_a_film()

### Community 93 - "test_elements.py"
Cohesion: 0.09
Nodes (16): Copies of controls: what they drive, and what keeps them honest. The contract a…, The original changed without saying so; the copy catches up anyway., A panel taken apart underneath a copy must not take the window with it., Controls that cannot be used take the room of controls that can., Folding is not a lock: switching it on again restores what was there., A matcap has no light to aim, so the Light group goes -- and its space. The…, Run the refresh the shared timer would have run., test_a_copy_follows_the_original_on_the_tick() (+8 more)

### Community 94 - "Mesh"
Cohesion: 0.04
Nodes (64): auto_smooth(), Mesh, A copy of ``mesh`` shaded smooth across every edge gentler than ``degrees``.…, An indexed triangle mesh with per-vertex positions and normals. The viewer…, Coefficients, PlaneAxes, PlaneSet, Reading the planes of a form out of the model's own normals. The grid quantiser… (+56 more)

### Community 95 - "RenderController"
Cohesion: 0.13
Nodes (10): enhance_key(), BaseException, QObject, Starts, watches and finishes renders for the Render panel and window., Render ``inputs`` (a :class:`~refview.trace.scene.TraceInputs`), stopping any…, Denoise a render's film now, with the settings as they are., Run DLSS 5 Neural Rendering on a render as it is developed now., Enhance again once the colour or Neural Rendering sliders stop moving. (+2 more)

### Community 96 - "ReflowLayout"
Cohesion: 0.14
Nodes (9): Orientations, QLayout, QLayoutItem, QRect, Put the items where the packing said, sharing out any room left. A panel is…, Whether an item asked to be given more height than it needs., Lays its items out in as many equal columns as the width allows., ReflowLayout (+1 more)

### Community 97 - "OrientationSettings"
Cohesion: 0.12
Nodes (22): OrientationSettings, A rigid turn from the file's axes to the viewer's Y-up world., Whether the model is used exactly as the file stored it., Path, Turning an imported model the right way up., A Z-up scan and a Y-up sculpt stand in one scene, each read its own way., A tall, thin shape lying along +Z, as a Z-up export would store it., A negative determinant would turn the model inside out. (+14 more)

### Community 98 - "_wires"
Cohesion: 0.12
Nodes (31): The order the artist put the bones in is what the scrub walks through, which is…, The claim the whole film rests on, asked again with an armature under it: an…, test_a_film_of_clay_on_a_wire_lays_it_down_in_the_order_it_was_listed(), test_the_last_stage_of_a_film_on_a_wire_is_the_form_the_slider_gives(), _bar(), _bed_for(), _holds(), A long ellipsoid: one closed form with an obvious axis to lie along. (+23 more)

### Community 99 - "FormStore"
Cohesion: 0.18
Nodes (4): FormStore, An ordered, named collection of forms, like the other stores., A name for a new form of this recipe, numbered past any it already has. A form…, test_a_form_store_names_forms_past_the_ones_it_has()

### Community 100 - "clone.py"
Cohesion: 0.03
Nodes (78): QAbstractButton, QLineEdit, QSlider, _begin(), can_clone(), clone(), _clone_button(), _clone_check() (+70 more)

### Community 101 - "armature_panel.py"
Cohesion: 0.11
Nodes (18): BoneLabels, Enum, str, When the length of a bone is written beside it., _draw_glyph(), glyph(), lock_icon(), QColor (+10 more)

### Community 102 - "Path"
Cohesion: 0.11
Nodes (14): A flat-shaded mesh, every triangle with its own three corners. Corners are not…, Path, Apply a matcap image, reporting unreadable files to the user., Pick up whatever was last being worked on, if that was asked for. A session…, Write down the session just saved or loaded, for the next start., Write down the model just opened, for when there is no session. This also…, Load a model, reporting failures without tearing down the window. In the…, Read a model file off the window, then hand it to ``adopt`` here. (+6 more)

### Community 103 - "plane_axes"
Cohesion: 0.08
Nodes (38): _empty(), plane_axes(), ndarray, A level with no place in it: nearest direction wins, as before., How much surface each vertex stands for: a third of each triangle on it.…, The plane direction of a group, its spread, and its total weight., Cut a group across its first principal component, or refuse to., Split the mesh's normals into planes, keeping every count on the way. (+30 more)

### Community 104 - "SetAttributes"
Cohesion: 0.08
Nodes (13): Assign one or more attributes on an object, remembering the old values.…, SetAttributes, Record an edit the viewport's tool worked out., Record the finished drag as a single undo step., Record the turn as one undo step., Alt forces the camera gesture, whichever tool is armed., Record the finished gesture: a move, a resize, or a plain click. A press that…, Record the finished drag as one step, or read a press as a selection. (+5 more)

### Community 105 - "ProgressCard"
Cohesion: 0.22
Nodes (5): ProgressCard, QPainter, QWidget, One task: its name, its message, its bar, and a cross to stop it. Painted by…, test_a_card_paints_every_state_it_can_be_in()

### Community 106 - "plane_count"
Cohesion: 0.12
Nodes (12): _along(), lattice_fineness(), plane_count(), Where a detail setting sits on its slider, 0 to 1., How much finer than usual a detail setting asks the lattice to be. One at the…, How many planes a detail setting asks for. See :attr:`PlaneSettings.axis_count`., How much of a turn in the surface one plane covers, in degrees. Linear in…, How many planes a mode fitted to the model keeps. The climb from two planes to… (+4 more)

### Community 107 - "skin_detail.py"
Cohesion: 0.16
Nodes (21): burley_marginal(), burley_profile(), cellular(), diffusion_lut(), _fade(), fbm(), ndarray, Procedural skin micro-relief and the pre-integrated diffusion table. Reference… (+13 more)

### Community 108 - "test_tasks.py"
Cohesion: 0.17
Nodes (16): app(), fixture, Work run off the window, and the cards that show it running., Turn the event loop until ``until()`` says so, or give up., runner(), _spin(), test_a_result_arriving_after_the_cross_is_thrown_away(), test_a_task_called_off_while_waiting_never_starts() (+8 more)

### Community 109 - "materials.py"
Cohesion: 0.16
Nodes (23): ggx_d(), ggx_eval(), ggx_sample(), principled_eval(), _principled_parts(), principled_sample(), Surface scattering: the GGX microfacet lobe, Lambert, and the principled blend…, A direction from the visible normals of the lobe about local ``wo``. (+15 more)

### Community 110 - "DockTitle"
Cohesion: 0.09
Nodes (14): QToolButton, DockTitle, make_switch(), QCheckBox, QSize, QWidget, One dock per panel, with a bar of its own across the top. Every panel is its…, Put a show/hide switch at the left of the bar and return it. (+6 more)

### Community 111 - "test_reflow.py"
Cohesion: 0.18
Nodes (17): _block(), _panel(), QLabel, The layout that decides how many columns a panel is. A panel does not know…, A tree or a gallery is worth as much of the dock as is going spare., What the columns are for: the same groups, in less height., The scroll area sizes the panel from this, so it has to be the truth., A column of plain groups sits at the top of a tall panel. (+9 more)

### Community 112 - "Path"
Cohesion: 0.09
Nodes (18): ObjectRecord, What a session writes down about an object; the mesh itself stays in its file., The store as a session writes it: parents by index into the same list., records_for(), Path, Write the document, and whatever the window says its layout is. The layout…, Write every skin made here beside the session; see :mod:`rig_file`., A file for ``obj`` next to the session, named for both. (+10 more)

### Community 113 - "Task"
Cohesion: 0.16
Nodes (7): BaseException, T, Mark the task over. The runner does this; a begun task's driver does., Run ``work(progress)`` on a thread; ``done(result)`` back here. ``failed`` is…, A task driven by the caller, on the GUI thread, a step at a time. For work that…, One piece of work in flight, as the window sees it. Made by the runner, never…, Task

### Community 114 - "AddItem"
Cohesion: 0.09
Nodes (20): Camera motion is deliberately not undoable, AddItem, Append an item to a document list., Command, History, One reversible change, named for the undo menu., A bounded undo/redo stack., Record ``command``, applying it first unless it already ran. Interactive… (+12 more)

### Community 115 - ".__init__"
Cohesion: 0.10
Nodes (10): BookmarkStore, CameraBookmark, Named camera positions the artist can jump between while sculpting., A camera pose stored under a name., An ordered list of :class:`CameraBookmark` with cycling support., Index of the most recently recalled bookmark, or ``-1``., Mark a bookmark as the one cycling continues from., Return the pose at ``index`` and remember it as the current one. (+2 more)

### Community 116 - "test_open_files.py"
Cohesion: 0.12
Nodes (13): opens_as(), What a file opens as, by its suffix: a model, a session, a matcap or an HDRI., app(), opened(), fixture, parametrize, Files arriving from outside: the command line, a drop, or the desktop's "Open…, One offscreen Qt application for the run; see test_film_recorder. (+5 more)

### Community 117 - "sampler.py"
Cohesion: 0.15
Nodes (22): _direction_numbers(), hash32(), hash_combine(), hash_float(), _laine_karras(), nested_uniform_scramble(), pixel_seed(), ndarray (+14 more)

### Community 118 - "session.py"
Cohesion: 0.20
Nodes (12): _coerce(), decode(), encode(), Any, T, Tolerant conversion between dataclasses and plain JSON structures. Sessions…, Convert dataclasses, enums, tuples and numpy arrays to JSON types., Build an instance of the dataclass ``cls`` from ``data``. (+4 more)

### Community 119 - "neural.py"
Cohesion: 0.10
Nodes (29): NeuralSettings, NVIDIA DLSS 5 Neural Rendering, run on the developed picture after denoising.…, _box_blur(), check_size(), composite(), feather(), masked(), NeuralError (+21 more)

### Community 120 - "ViewportOverlay"
Cohesion: 0.06
Nodes (49): QPointF, MeasurementSettings, How measurements are drawn and how their lengths are written out., Render a scene-unit length as a labelled display string., draw_rail(), draw_text(), One marker object for endpoints, nodes, landmarks and tool previews., Draw text as a filled outline rather than as glyphs. Qt's OpenGL paint engine… (+41 more)

### Community 121 - "test_camera.py"
Cohesion: 0.10
Nodes (12): _distance_or_none(), A clipping distance as a file wrote it, or ``None`` for one left to the fit., camera(), fixture, parametrize, Camera behaviour: framing, projection round trips and the navigation gestures., A drag applies many small steps, and the pivot barely moves on screen. It is…, test_clip_planes_set_by_hand_override_the_fit_within_reason() (+4 more)

### Community 122 - "ArmatureStore"
Cohesion: 0.16
Nodes (5): ArmatureStore, An ordered, named collection of armatures, usually holding one. Deliberately…, The live list; the undo commands operate on it directly., Append an empty armature, auto-naming it when no name is supplied., test_an_armature_survives_a_session_round_trip()

### Community 123 - "RenderSettings"
Cohesion: 0.05
Nodes (52): BucketOrder, ClaySettings, ColorSettings, DenoiserBackend, DenoiserDevice, DenoiserQuality, FilmSettings, LensSettings (+44 more)

### Community 124 - "compute_vertex_normals"
Cohesion: 0.10
Nodes (34): compute_vertex_normals(), Area-weighted smooth vertex normals for an indexed triangle soup., _assemble(), _face_corners(), _float_table(), _index_pairs(), _load_fast(), _load_generic() (+26 more)

### Community 125 - "test_trace_neural.py"
Cohesion: 0.12
Nodes (25): _complete(), engine_dir(), missing_reason(), Path, Why no engine was found, in words that say what to do., Look for the engine in ``folder`` (from the preferences), or only where it…, The folder holding all three engine files, or ``None`` when there is none. The…, set_engine_dir() (+17 more)

### Community 126 - "forms.py"
Cohesion: 0.04
Nodes (64): A graph of named points under the form, and the wire it stands for. An armature…, convex_hull(), DegenerateHullError, flat_mesh(), _outward(), _patch_samples(), ndarray, ValueError (+56 more)

### Community 127 - "Cuda"
Cohesion: 0.14
Nodes (7): Cuda, CudaError, RuntimeError, The CUDA driver, as much of it as moving a picture to the GPU and back needs.…, The driver, and the primary context of one device., _Export, A function as a DLL exports it: callable, and taking ``argtypes`` and…

### Community 128 - "._upload_sculpt"
Cohesion: 0.12
Nodes (7): The armature the clay is to be built on, if one was chosen. Read here rather…, Rebuild the planar stand-in and hand it to the renderer. Cutting a form into…, Cut the stand-in on a thread; see :meth:`_upload_sculpt`., Show the recording as a task, its bar the stages landed so far., The cross on the recording's card: the film is dropped, the switch too., A stage landed: show it if it is the one being looked at., Draw whichever stage of ``film`` the scrub handle is on.

### Community 129 - "._sync_scene"
Cohesion: 0.08
Nodes (11): Cut the mesh with each section plane and expand the result to strokes., The wire changed: redraw it, and re-cut anything built on it. Not mid-drag,…, A skeleton changed: redraw it, and let the skin's body map follow its bones., What the renderer draws: each object as it stands, AutoSmoothed if asked., ``mesh`` shaded by the object's smoothing groups, found once and kept. The…, The whole scene as one mesh, as the planes and the skin tracer read it. The…, Tell the renderer what the skin's body map is made from now., Hand the renderer a re-posed model and nothing else. For the frames of a pose… (+3 more)

### Community 130 - "render_window.py"
Cohesion: 0.13
Nodes (26): _aces(), develop(), develop_image(), develop_region(), _encode(), linear_to_display(), _neutral(), ndarray (+18 more)

### Community 131 - "AnnotateTool"
Cohesion: 0.10
Nodes (15): AnnotationSettings, The annotate tool's brush, shared by every stroke it lays down., An empty stroke carrying the current brush., AnnotateTool, ndarray, Centre and world radius of the eraser, or ``None`` when off the model., Add one freehand point, unless the cursor has barely moved., Project screen-space samples onto the surface, breaking at the misses. (+7 more)

### Community 132 - "ExportLook"
Cohesion: 0.07
Nodes (21): The stage at ``index``, clamped to what has actually been recorded., One moment in the making of a form. :attr:`solids` is how many blocks or lumps…, What to call this stage in the panel, under the scrub handle., Stage, ExportLook, What the frames are to look like, as against what they are of. Laid over the…, Which of the things drawn over the model belong in the frames., ``base`` with this export's choices laid over it. (+13 more)

### Community 133 - "Panel"
Cohesion: 0.10
Nodes (11): Panel, QWidget, A panel bound to the :class:`ViewerState`. Subclasses build their controls in…, Pull current values out of the state and into the widgets., Whether what this panel draws is on screen, or ``None`` if it draws nothing.…, Show or hide what this panel draws; see :meth:`shown`., Ignore widget signals for the duration of the block., Nothing: the reflow already packs its groups against the top. Kept because… (+3 more)

### Community 134 - "preview"
Cohesion: 0.29
Nodes (7): app(), gallery_settings(), preview(), fixture, The gallery's list on a settings file of the tests' own, empty to begin with., One offscreen Qt application for the run; see test_film_recorder., A disc the size the panel gives it, with settings of its own to write.

### Community 135 - "widgets.py"
Cohesion: 0.06
Nodes (46): QScrollArea, framed(), QFormLayout, A titled frame that folds away behind its own bar. Every group of controls in…, The rows inside the frame. ``layout()`` is the frame's own, which stacks the…, The row layout the frames are filled with., A frame with a form layout in it, ready to be filled., Whether a group that goes dead folds away or merely greys out. Turning it back… (+38 more)

### Community 136 - "load_mesh"
Cohesion: 0.14
Nodes (20): load_mesh(), Path, Load any supported mesh file, raising :class:`MeshLoadError` otherwise., Reading the mesh formats the viewer imports., Negative face indices count back from the most recent vertex., A minimal GLB holding the tetrahedron under a scaled node., test_an_unsupported_suffix_is_reported(), test_ascii_stl_matches_the_binary_one() (+12 more)

### Community 137 - "Release"
Cohesion: 0.11
Nodes (19): QRunnable, The newest published release, as GitHub describes it., Release, Ask GitHub for the newest release in the background. The startup check is…, _CheckTask, is_skipped(), QObject, QWidget (+11 more)

### Community 138 - "RenderJob"
Cohesion: 0.08
Nodes (20): adaptive_error(), Add samples ``s0`` to ``s1`` of every unfinished pixel in the rectangle to the…, Mark blocks whose noise has fallen below ``threshold`` as done; returns pixels…, render_tile(), _hilbert_index(), JobState, _lower_priority(), pass_schedule() (+12 more)

### Community 139 - "test_viewport_markers.py"
Cohesion: 0.13
Nodes (22): app(), event(), fixture, parametrize, Marker interaction, selection identity, and section dragging regressions., The cues that share the overlay's text path get its halo too., A grid facing the camera, through the point wherever it has got to., A button held on a panel, or a click that has not moved, leaves the samples… (+14 more)

### Community 140 - "VideoError"
Cohesion: 0.11
Nodes (15): _FFmpegWriter, _no_window(), ndarray, RuntimeError, An export that could not be written, said in words for the artist., Keep a console window from flashing up on Windows for each ffmpeg call., What an export needs of whatever is doing the encoding., Offered the last frame before the first is written, if it helps. (+7 more)

### Community 141 - "core/__init__.py"
Cohesion: 0.13
Nodes (18): Qt-free geometry, camera and document model for the reference viewer., Bounds, Triangle-mesh containers shared by the loader, the renderer and picking., An axis-aligned bounding box., Radius of the sphere circumscribing the box (never zero)., build_pedestal(), _disc(), PedestalSettings (+10 more)

### Community 142 - "vec.py"
Cohesion: 0.12
Nodes (9): ndarray, The parameter row and the region multipliers for…, skin_parameters(), cosine_hemisphere(), linear3(), Three-vectors as tuples of floats, for the kernels. numba keeps a tuple of…, ``v`` mirrored about ``n``, both pointing away from the surface., reflect() (+1 more)

### Community 143 - "MatcapPreview"
Cohesion: 0.06
Nodes (21): MatcapPreview, Path, QImage, QMenu, QRect, QSize, QWidget, A matcap on a sphere, which is also how the matcap is graded. (+13 more)

### Community 144 - "._picker"
Cohesion: 0.07
Nodes (16): Rub out the stroke points under the eraser, live., Turn the lights by how far the drag has come: across about the vertical, up in…, Take hold of a node, to move it, resize it, or just to select it. This works…, Apply the drag live, so the artist sees the wire bend as they pull it., Take hold of a landmark, to move it or just to say which one it is., Apply the drag live, so the figure re-forms under the cursor., Orbit increment while Shift is held, or 0 for a free orbit., Track whatever the cursor is over, so the overlay can respond. (+8 more)

### Community 145 - "in_flight"
Cohesion: 0.19
Nodes (5): in_flight(), Whether the drag is a copy being moved out of a hand-built panel., Whether this drag is a copied control being let go over the model. Dragging a…, Whether a point in the window's own coordinates is on the model., Take a copied control out of whichever hand-built panel holds it.

### Community 146 - "shader_files.py"
Cohesion: 0.19
Nodes (9): _expand(), load_glsl(), Reading the GLSL out of :file:`render/glsl`. Each program's source lives in a…, The source of ``name`` with its includes, constants and defines worked in., _read(), GLSL sources for the viewport, read from :file:`render/glsl`. A handful of…, Skin BRDF and bounded-depth light transport, shared by preview and refinement.…, The GLSL on disk: its includes and constants, and that every program is whole. (+1 more)

### Community 147 - "MarkerVisibility"
Cohesion: 0.18
Nodes (5): MarkerVisibility, Cache surface occlusion by view and position for every kind of marker. The…, Whether the last pass is recent enough to be read instead of repeated., Mark these points as standing in front of the surface, untested. For frames…, Answer for a batch of points at once, ahead of being asked one by one. Every…

### Community 148 - "MatcapSettings"
Cohesion: 0.11
Nodes (22): MatcapSettings, Post-processing applied to the sampled matcap texel., _angle(), _clone_preview(), grade(), _pull_preview(), _push_preview(), ndarray (+14 more)

### Community 149 - "SurfacePicker"
Cohesion: 0.06
Nodes (29): BoneRef, GuideRun, _project(), Placing and editing the nodes of an armature, freehand or led by a preset.…, Begin a preset run against an armature already in the store., The thickness a resize drag is asking for: the cursor's reach, in world units., The nearest bone under the cursor, for showing its length., Where on a bone a click at ``(x, y)`` landed. The share along the bone is read… (+21 more)

### Community 150 - "solid_count"
Cohesion: 0.15
Nodes (17): How many solids each stage of a film is made of. Every count from the coarsest…, stage_counts(), block_count(), piece_count(), How many blocks a count of planes asks the stone to be cut into. One at the…, How many lumps a count of planes asks the clay to be built out of. The masses…, How many solids the form is made of, whichever way it is being worked., solid_count() (+9 more)

### Community 151 - "plane_volume.py"
Cohesion: 0.18
Nodes (15): _axes(), encloses(), lattice(), lay_bed(), nearest_surface(), _passes(), Blocking a form in out of its own planes, from the outside or from a core. A…, Read the model onto a lattice, ready for solids to be laid on it. (+7 more)

### Community 152 - "mesh_renderer.py"
Cohesion: 0.05
Nodes (25): EnvironmentTextures, The map, the sampling tables, and the uniforms that describe them., Put a map on the card, or take it off; cheap when it is the one already there., Point ``program`` at the map, scaled by ``scale_factor`` on top of the rig's…, OpenGL rendering layer: shader programs, textures and the scene renderer., _ghost_depth_range(), OpenGL scene renderer: background, shaded mesh, wireframe, section and paint.…, What of the settings a refined skin image can show, as a key. The refinement… (+17 more)

### Community 153 - "Session"
Cohesion: 0.15
Nodes (14): Path, A snapshot of everything worth keeping between runs., Session, test_region_settings_round_trip_bound_and_default_where_a_session_has_none(), parametrize, The contour shading mode: slices across the form, read off it like a map., test_a_custom_direction_is_normalised_and_an_empty_one_falls_back(), test_the_density_floor_keeps_the_spacing_finite() (+6 more)

### Community 154 - "NeuralService"
Cohesion: 0.17
Nodes (9): NeuralInfo, NeuralService, Future, Whether Neural Rendering can run here, and on what., The one thread Neural Rendering runs on, and the engine it has loaded. One…, Find out, on the service thread, whether the engine is here. The future holds a…, What the last probe found, or ``None`` before one has finished., Enhance ``display``, ``(h, w, 4)`` display values, off the calling thread.… (+1 more)

### Community 155 - "RenderView"
Cohesion: 0.20
Nodes (4): QPainter, QRectF, The picture, over a checkerboard where it is transparent, zoomed and moved at…, RenderView

### Community 156 - "theme.py"
Cohesion: 0.15
Nodes (12): css(), A colour as a style sheet function, for the parts Qt draws., QObject, Making the whole of a switch the part you can press. The theme turns every…, Turns a press anywhere on a switch into a click on it., WholeFaceToggles, apply_dark_theme(), QApplication (+4 more)

### Community 157 - "geometry.py"
Cohesion: 0.09
Nodes (29): _pass(), The built-in denoiser: an edge-avoiding a-trous wavelet filter (Dammertz et al.…, _accept(), any_rays(), cast_rays(), clipped(), new_stacks(), occluded() (+21 more)

### Community 159 - "render_controller.py"
Cohesion: 0.14
Nodes (14): exposure_scale(), Film, ndarray, The picture and its guides, as a film holds them., request_from_film(), colour_args(), denoise_service(), develop() (+6 more)

### Community 160 - "Workspace"
Cohesion: 0.04
Nodes (35): QDockWidget, QTabBar, PanelDock, A dock that can go anywhere, with :class:`DockTitle` across the top., _number_in(), QMainWindow, QObject, QSettings (+27 more)

### Community 161 - "wakelock.py"
Cohesion: 0.16
Nodes (9): _Backend, _platform_backend(), Keeping the machine awake while the viewer is the window in front. An artist…, The freedesktop screensaver service, which hands back a cookie., The backend for this machine, or a do-nothing one if it cannot be had., A way of asking one platform to stay awake., Ask for sleep to be held off., Withdraw the request. (+1 more)

### Community 162 - "mesh_io.py"
Cohesion: 0.07
Nodes (40): Cross-section tool (1.1.0), High Quality shading mode (1.1.0), Model orientation (1.1.0), Pedestal (1.1.0), Every panel scrolls, Semantic versioning policy, Session format version 4, STL corner welding (+32 more)

### Community 163 - "FakeEngine"
Cohesion: 0.13
Nodes (12): NeuralBridge, The engine, loaded once, and the calls into it. ``library`` stands in for the…, Load the engine and check it speaks this module's ABI; binds no GPU yet., Free the engine's features, keeping NGX itself loaded (never shut down)., FakeEngine, parametrize, The engine's exported functions, in Python: inverts the picture, or misbehaves., test_a_crash_or_a_hang_stops_the_engine_for_good() (+4 more)

### Community 164 - "Human Skin renderer"
Cohesion: 0.25
Nodes (7): Human Skin renderer, Marks and body regions, Material and transport, Scheduling, precision and compatibility, Surface, The HDRI, Where to change it

### Community 165 - "test_navigation.py"
Cohesion: 0.36
Nodes (10): _azimuth(), Mouse gestures driving the camera, including Shift-snapped orbiting., Compass angle of the camera around the object, in degrees., Snapped angles are measured from the press, so the two modes agree., _start(), test_a_free_orbit_follows_the_mouse_exactly(), test_releasing_shift_resumes_the_free_orbit_from_there(), test_snapping_holds_still_until_the_next_step() (+2 more)

### Community 166 - "ndarray"
Cohesion: 0.18
Nodes (14): block_labels(), block_splits(), blocks(), _cuts(), _hull_air(), ndarray, Which lengths of wire take a lump, in the order they take one., The corners a hull round ``points`` holds that ``points`` do not fill. The hull… (+6 more)

### Community 167 - "test_plane_film.py"
Cohesion: 0.10
Nodes (27): coarse_lattice(), film_of(), fixture, MonkeyPatch, parametrize, Scrubbing through the making of a form, rather than only arriving at it. The…, A cut takes material away, so no stage of a carving is larger than the one…, A stage is something to look at, so it has to be closed and wound out.… (+19 more)

### Community 168 - "._place_armature_node"
Cohesion: 0.33
Nodes (3): Which armature an edit lands in, counting a guided run as binding., Drop a node, or record the landmark a guided run is asking for., A click on a length of wire lengthens the chain rather than branching off it.…

### Community 169 - "TaskRunner"
Cohesion: 0.17
Nodes (8): Any, QObject, The function itself, living on the worker thread., Runs work off the GUI thread and keeps the window told. :attr:`started` and…, Every task in flight, oldest first., The blocking task running now, if there is one., TaskRunner, _Worker

### Community 170 - "surface_of"
Cohesion: 0.16
Nodes (13): Bed, _flat_mesh(), The gradient of a lattice field, by central differences. Which is the direction…, Drop the loose pieces, keeping the form and anything of its size. A block is a…, Settle the surface into itself, without letting it out of the model. What a…, A mesh that shades every facet flat and every crease as an edge. A vertex on a…, The lattice a form is worked on, and the model read onto it. Everything here…, Which way the model's own surface faces, at every corner. (+5 more)

### Community 171 - "test_trace_bvh.py"
Cohesion: 0.33
Nodes (12): _cast(), _geometry(), The path tracer's tree and rays, against brute force., _rays(), _soup(), _sphere_geometry(), test_a_ghost_is_hit_as_often_as_it_is_solid(), test_nearest_hit_matches_brute_force_on_a_soup() (+4 more)

### Community 172 - "Path tracer"
Cohesion: 0.12
Nodes (15): Colour, Compilation, Denoisers, DLSS 5 Neural Rendering, DLSS Super Resolution, Human Skin, Integrator, Jobs (+7 more)

### Community 173 - "TriangleIndex"
Cohesion: 0.09
Nodes (28): Picking about a hundred times faster, Morton-curve leaf boxes for picking, Picking accelerator, built on first use and kept for the mesh's life., _morton_order(), ndarray, Spatial index that keeps picking fast on large meshes. Every click, every hover…, Box the leaves up, coarsest level first and the leaves themselves last., Indices that sort ``points`` along a Morton (Z-order) curve. Neighbours on the… (+20 more)

### Community 174 - "SkinEdit"
Cohesion: 0.31
Nodes (4): BakeEdit, Dressing an object in a skin made for a skeleton, or taking it off. One step…, Writing an object's turn and scale into its mesh -- Reset XForm -- or undoing…, SkinEdit

### Community 175 - "._build"
Cohesion: 0.28
Nodes (4): _NameOnlyDelegate, QStyledItemDelegate, QWidget, _row()

### Community 176 - "picking.py"
Cohesion: 0.08
Nodes (34): _cross(), Hit, intersects_bounds(), ndarray, Ray/mesh intersection used by the measuring and annotating tools. The test…, Row-wise cross product, without :func:`numpy.cross`'s axis shuffling., Snap a hit onto the nearest corner of its triangle, when close enough.…, A point where a ray met the mesh surface. (+26 more)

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
Cohesion: 0.08
Nodes (27): _encode_arguments(), _encoders(), ffmpeg_path(), open_writer(), Path, How long the film runs and what it is written as. Everything here is about time…, One stage's hold, in whole milliseconds. The encoders are driven off this…, How many input frames the stage at ``index`` of ``count`` takes. One, except… (+19 more)

### Community 182 - "OpenRequests"
Cohesion: 0.15
Nodes (8): Application, OpenRequests, Path, QApplication, The Qt application, listening for the desktop's way of handing over a file., Files the desktop asked the viewer to open, kept until there is a window. On…, Open ``path`` in the window, or hold it until there is one., Name the window files go to, and hand over any that came early.

### Community 183 - "matcap_panel.py"
Cohesion: 0.15
Nodes (19): REFVIEW_RESOURCES resource override, available_matcaps(), Every image in the matcap folder, sorted by name., added_matcaps(), forget_matcap(), Path, QIcon, Matcap selection and colour grading. The grading is done on the matcap itself:… (+11 more)

### Community 184 - "SectionGizmo"
Cohesion: 0.18
Nodes (8): A screen-space rail for sliding the cutting plane along its normal. The rail…, Centre, half-length and offset span of the rail, or ``None``., Handle position, drag axis in pixels per scene unit, and its direction., Whether ``(x, y)`` lands on the rail or its handle., SectionGizmo, The rail stands still while the camera moves, and never leaves the frame., test_section_rail_is_a_screen_space_cue_at_the_right_edge(), test_section_rail_paints_its_label()

### Community 185 - "lzw"
Cohesion: 0.36
Nodes (5): lzw(), The GIF flavour of LZW: variable-width codes, packed low bit first. Straight…, A plain GIF LZW decoder, for testing the encoder against. Deliberately written…, TestLzw, unlzw()

### Community 186 - "ModelPanel"
Cohesion: 0.05
Nodes (21): ModelPanel, _NameOnlyDelegate, QPushButton, QStyledItemDelegate, QTreeWidgetItem, QWidget, Bind the panel to the viewport's transform tool., Reflect the tool state without re-emitting the toggle. (+13 more)

### Community 187 - "ui/preferences.py"
Cohesion: 0.09
Nodes (19): Reference Viewer 3D -- a matcap-shaded OBJ, STL and glTF viewer for sculpting., Read the version from ``pyproject.toml``, bundled or in the source checkout., _read_version(), current(), forget(), PreferenceStore, QObject, QSettings (+11 more)

### Community 188 - "AnnotatePanel"
Cohesion: 0.20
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

### Community 192 - "._build_menus"
Cohesion: 0.20
Nodes (6): _plain(), QAction, Open the preferences, on one group when the menu asked for one., A menu entry's text as a name: no accelerator ampersand, no trailing dots., Which panels are open, and the panels the artist builds. Rebuilt every time it…, Add a menu entry, optionally with a window-wide shortcut. Given a ``command``…

### Community 193 - "ui/hotkeys.py"
Cohesion: 0.04
Nodes (61): QKeySequence, QKeySequenceEdit, QShortcut, ask_for(), assign(), command_for(), control_of(), decorate() (+53 more)

### Community 194 - "Film"
Cohesion: 0.13
Nodes (13): jit, Film, ndarray, Linear radiance and coverage per pixel, ``(h, w, 4)`` float32, premultiplied., How much of each pixel the model covers, 0 to 1: the alpha without the…, World-space normals of the first surface, unit length where there is one., Distance of the first surface along the view, 0 where there is none., CudaRenderer (+5 more)

### Community 195 - ".update_enabled"
Cohesion: 0.22
Nodes (6): Hold the settings a recording is built from still while it runs. A film is a…, Show what this way of working needs, and put the rest away. A setting that does…, The line under the normals slider: what the setting has asked for., The bones of the chosen armature, in the order the clay goes down. Every intact…, What can be done to the list, given where the handle is and whether a film is…, _summary()

### Community 196 - "test_trace_jit.py"
Cohesion: 0.20
Nodes (8): available(), The CPU and CUDA path tracer: numpy and numba, never Qt and never OpenGL.…, Whether the path tracer can run here (numba loads)., Why the path tracer cannot run, or ``None`` when it can., unavailable_reason(), The path tracer's plumbing: numba, its cache, and what restarts a preview., test_a_frozen_builds_cache_locator_can_be_installed(), test_numba_is_here_and_caches_in_a_folder_of_ours()

### Community 197 - "test_trace_lights.py"
Cohesion: 0.31
Nodes (9): The path tracer's lights: discs, the sky and the HDRI's importance sampling., Radiance over pdf, averaged, is the integral of the radiance: the same both…, test_a_sampled_direction_has_the_pdf_env_pdf_gives_it(), test_importance_sampling_estimates_the_irradiance(), test_the_hdri_pdf_integrates_to_one_over_the_sphere(), test_the_sky_is_brighter_overhead(), _uniform_directions(), gradient_sky() (+1 more)

### Community 198 - "save_display"
Cohesion: 0.28
Nodes (5): ndarray, Path, QImage, Display values ``(h, w, 4)`` in [0, 1] to a PNG, 8 or 16 bits a channel., save_display()

### Community 199 - ".source_mesh"
Cohesion: 0.25
Nodes (5): setter, The active object turned and centred but not posed or placed., The active object exactly as its file stored it., Set the active object's file mesh; its rest mesh is turned from it as at a load., The active object, made on the spot when a mesh is handed to an empty scene.

### Community 200 - "ViewportMenu"
Cohesion: 0.21
Nodes (6): MenuEditor, QDialog, QMenu, The viewport's ordered selection of existing menu actions., ViewportMenu, test_viewport_menu_and_render_device()

### Community 201 - "FormRun"
Cohesion: 0.40
Nodes (3): FormRun, Begin a run against a form already in the store., A guided form part-way through.

### Community 202 - "_shifts"
Cohesion: 0.25
Nodes (8): _balloon(), close_gaps(), outside_points(), Fill the slots the lumps leave between them, without taking clay away. The…, Grow or shrink a solid by ``reach`` cells, one axis at a time. A separable…, Where the model stops: the corners just outside ``room``. ``(n, 3)``. Only the…, The pair of slices that read a lattice ``span`` cells over along ``axis``., _shifts()

### Community 203 - "ColorButton"
Cohesion: 0.11
Nodes (11): _clone_swatch(), _pull_swatch(), _AxisBox, ColorButton, QColor, QDoubleSpinBox, QSize, QWidget (+3 more)

### Community 204 - "stone_field"
Cohesion: 0.25
Nodes (8): block_bounds(), coarse_bounds(), point_support(), The union of the blocks a labelling cuts the model into, and its facings. Stone…, The index range each block covers. ``(count, 3)`` lows and highs, inclusive. A…, Those ranges, read on the fine lattice the coarse one stands for., The same, read off the model's own surface rather than off the lattice. Which…, stone_field()

### Community 205 - "_WindowsBackend"
Cohesion: 0.25
Nodes (5): ``SetThreadExecutionState``: a flag on this thread, not a handle. The flags…, _WindowsBackend, skipif, The flag the viewer sets is the one Windows reports back afterwards., test_windows_really_sets_the_execution_state()

### Community 207 - "_MacBackend"
Cohesion: 0.33
Nodes (3): c_void_p, _MacBackend, An IOKit power assertion, held by id until it is released.

### Community 208 - "section"
Cohesion: 0.50
Nodes (4): app(), fixture, One offscreen Qt application for the run; see test_film_recorder., section()

### Community 209 - ".column_of"
Cohesion: 0.25
Nodes (3): How many columns this layout would break into at ``width``., Which column a widget currently sits in, or -1 if it is not laid out., How many columns the widget is currently broken into.

### Community 210 - "._build"
Cohesion: 0.39
Nodes (4): QPushButton, QWidget, A strip of buttons that one form row can show or hide as a unit., _row()

### Community 212 - ".install"
Cohesion: 0.29
Nodes (6): QApplication, Put the rule in place for every switch in the application., The theme makes a check box a button; Qt still thinks it is a tick box. Left…, Alt and a drag copies a control; that gesture must reach its own filter., test_a_switch_answers_a_press_anywhere_on_its_face(), test_alt_is_left_alone_so_a_switch_can_still_be_copied()

### Community 214 - "sample_count"
Cohesion: 0.50
Nodes (3): How many samples the framebuffer bound right now is drawing with. One where…, sample_count(), How many samples this view is really drawing with, or ``None``. Asked of GL…

### Community 216 - "MeshBuffers"
Cohesion: 0.10
Nodes (9): MeshBuffers, Vertex/index buffers for one mesh, bound through a single VAO., Forget the contents without releasing the buffer objects., Replace the model: the whole scene as one mesh, and the objects it is made of.…, Draw ``mesh`` in place of the model; pass ``None`` to draw the model. The…, Replace the ground disc; pass ``None`` to hide it., Replace the clay of the primary forms; pass ``None`` to hide it. The forms are…, Every buffer standing for the model, for the passes that draw them all alike. (+1 more)

### Community 217 - "._on_bone_toggled"
Cohesion: 0.29
Nodes (4): QListWidgetItem, Catch the selection a click on a checkbox is about to collapse. Qt selects a…, Which bones of the armature the picked-out rows stand for., Take lengths of wire out of the clay, or put them back. A tick on a row that…

### Community 219 - "_height_of"
Cohesion: 0.40
Nodes (3): _height_of(), QSize, How tall an item needs to be once it has been given ``width``.

### Community 221 - "UpAxis"
Cohesion: 0.40
Nodes (4): Enum, str, Which axis of the file points up., UpAxis

### Community 222 - "_back_inside"
Cohesion: 0.50
Nodes (4): _back_inside(), Read lattice fields at places between their corners, straight-line. Nearest-…, Put anything that has drifted out of the model back onto its surface. One…, _read_at()

### Community 223 - "kept_off"
Cohesion: 0.50
Nodes (4): kept_off(), Which points lie in the sleeve a length of wire declares round itself. The wire…, Which material lies under a length of wire that is to take no clay. Turning a…, within_sleeve()

### Community 224 - "_wire_frame"
Cohesion: 0.50
Nodes (4): _perpendicular(), Two unit directions across ``along``, neither of them near it., Which three ways a lump laid along a wire runs. Columns, thinnest first. The…, _wire_frame()

### Community 225 - "share_cuda_context"
Cohesion: 0.50
Nodes (4): Make the CUDA primary context of device ``ordinal`` one the engine accepts. The…, share_cuda_context(), The OptiX denoiser holds the primary context first, with the driver's flags., test_the_cuda_context_is_made_one_the_engine_joins()

### Community 227 - "box"
Cohesion: 0.50
Nodes (4): box(), A unit cube, shaded flat: six planes and twelve right angles., Every edge of a cube is a right angle, and no reading of AutoSmooth short of…, test_autosmooth_leaves_a_real_plane_change_hard()

### Community 228 - "panel"
Cohesion: 0.50
Nodes (4): app(), panel(), fixture, One offscreen Qt application for the run; see test_film_recorder.

### Community 230 - "app"
Cohesion: 0.67
Nodes (3): app(), fixture, One offscreen Qt application for the run; see test_film_recorder.

## Knowledge Gaps
- **42 isolated node(s):** `refview`, `FunctionTable`, `OptixDenoiserOptions`, `OptixDenoiserGuideLayer`, `OptixDenoiserLayer` (+37 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Mesh` connect `Mesh` to `ExportLook`, `SceneObject`, `trace/scene.py`, `load_mesh`, `core/camera.py`, `SceneRenderer`, `autoskin.py`, `test_viewport_markers.py`, `core/__init__.py`, `plane_clusters.py`, `ViewerState`, `Skeleton`, `build_form`, `PoseTool`, `plane_volume.py`, `mesh_renderer.py`, `Camera`, `test_skin.py`, `SectionPanel`, `FilmRecorder`, `mesh_io.py`, `test_plane_clusters.py`, `test_plane_film.py`, `test_trace_integrator.py`, `ndarray`, `surface_of`, `test_trace_bvh.py`, `Rig`, `TriangleIndex`, `ExportVideoDialog`, `picking.py`, `body_regions.py`, `settings.py`, `record`, `FilmExport`, `test_skeleton.py`, `auto_skin`, `test_forms.py`, `pose_panel.py`, `PrimaryForm`, `test_objects.py`, `test_plane_solids.py`, `.source_mesh`, `FrameTarget`, `SectionSettings`, `core/environment.py`, `._commit_objects`, `MeshBuffers`, `state.py`, `OrientationSettings`, `_wires`, `FormStore`, `box`, `Path`, `plane_axes`, `Path`, `compute_vertex_normals`, `forms.py`?**
  _High betweenness centrality (0.166) - this node is a cross-community bridge._
- **Why does `ViewerState` connect `ViewerState` to `test_preferences.py`, `render_window.py`, `Viewport`, `SceneObject`, `Panel`, `MainWindow`, `widgets.py`, `test_viewport_markers.py`, `Armature`, `CameraPanel`, `PoseTool`, `test_skin.py`, `RenderView`, `render_controller.py`, `ShadingPanel`, `Workspace`, `mesh_io.py`, `TaskRunner`, `body_regions.py`, `test_matcap_preview.py`, `auto_skin`, `test_render_panel.py`, `PrimaryForm`, `test_objects.py`, `.source_mesh`, `test_custom_panels.py`, `section`, `._commit_objects`, `test_forms_panel.py`, `Measurement`, `MatcapPanel`, `state.py`, `RenderWindow`, `test_elements.py`, `RenderController`, `OrientationSettings`, `panel`, `test_an_attribute_beats_a_group_title_to_a_name`, `Path`, `.__init__`, `ViewportOverlay`, `test_trace_neural.py`?**
  _High betweenness centrality (0.059) - this node is a cross-community bridge._
- **Why does `Viewport` connect `Viewport` to `._upload_sculpt`, `._sync_scene`, `test_preferences.py`, `AnnotateTool`, `ExportLook`, `MainWindow`, `test_viewport_markers.py`, `ViewerState`, `._picker`, `build_form`, `SurfacePicker`, `PoseTool`, `._export_surface`, `FilmRecorder`, `film_export.py`, `._place_armature_node`, `ExportVideoDialog`, `FilmExport`, `SectionGizmo`, `PrimaryForm`, `test_objects.py`, `framebuffer.py`, `ObjectTool`, `ArmatureTool`, `._place_joint`, `NavigationController`, `._place_form_landmark`, `sample_count`, `ViewportRenderPreview`, `state.py`, `._scene_center`, `SetAttributes`, `ViewportOverlay`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 60 inferred relationships involving `Mesh` (e.g. with `AutoSkin` and `AutoSkinError`) actually correct?**
  _`Mesh` has 60 INFERRED edges - model-reasoned connections that need verification._
- **Are the 14 inferred relationships involving `ViewerState` (e.g. with `MainWindow` and `OverlayParts`) actually correct?**
  _`ViewerState` has 14 INFERRED edges - model-reasoned connections that need verification._
- **Are the 21 inferred relationships involving `Viewport` (e.g. with `_Encoder` and `ExportLook`) actually correct?**
  _`Viewport` has 21 INFERRED edges - model-reasoned connections that need verification._
- **Are the 5 inferred relationships involving `Camera` (e.g. with `BookmarkStore` and `CameraBookmark`) actually correct?**
  _`Camera` has 5 INFERRED edges - model-reasoned connections that need verification._