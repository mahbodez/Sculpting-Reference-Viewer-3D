# Graph Report - reference-viewer  (2026-09-30)

## Corpus Check
- 222 files · ~586,957 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 6978 nodes · 16544 edges · 222 communities (212 shown, 10 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 879 edges (avg confidence: 0.59)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `8483d676`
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
- stroke_renderer.py
- GifWriter
- core/camera.py
- RenderSettings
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
- FrameTarget
- SectionPanel
- plane_volume.py
- ControlsWindow
- DenoiseService
- ShadingPanel
- SculptCache
- symbol_button
- test_plane_clusters.py
- WakeLock
- integrator.py
- lights.py
- Frame
- VideoFormat
- RenderJob
- ndarray
- FrameBar
- ValueSlider
- gltf_loader.py
- ExportVideoDialog
- trace/skin.py
- _Build
- Agent Graph-First Instructions
- body_regions.py
- core/__init__.py
- test_matcap_preview.py
- test_armature.py
- ArmaturePanel
- RegionSource
- test_hotkeys.py
- FilmExport
- FormsPanel
- PlanesPanel
- pose_panel.py
- Progress
- Workspace
- form_group
- test_forms.py
- application.py
- render_frame.py
- skeleton.py
- PrimaryForm
- _derived
- test_objects.py
- build_bvh
- test_plane_solids.py
- ObjectTool
- ._built
- ArmatureSettings
- auto_skin
- load_matcap_pixels
- test_custom_panels.py
- test_skeleton.py
- core/preferences.py
- core/environment.py
- NavigationController
- ._apply
- ._commit_objects
- test_forms_panel.py
- test_session.py
- ArmatureTool
- ViewportRenderPreview
- MatcapPanel
- AnnotatePanel
- overlay.py
- main_window.py
- RenderWindow
- test_elements.py
- PlaneSettings
- Measurement
- ReflowLayout
- OrientationSettings
- _wires
- FormStore
- clone.py
- skin_detail.py
- Path
- Mesh
- .mouseReleaseEvent
- ProgressCard
- test_typing_past_the_geometry_slider_buys_a_finer_lattice_and_nothing_else
- ColorButton
- test_tasks.py
- materials.py
- DockTitle
- test_reflow.py
- Session
- Task
- AddItem
- BookmarkStore
- test_open_files.py
- sampler.py
- decode
- neural.py
- ViewportOverlay
- test_camera.py
- ArmatureStore
- ShadingMode
- obj_loader.py
- FakeEngine
- forms.py
- Cuda
- ._upload_sculpt
- ._sync_scene
- colour.py
- SurfacePicker
- ExportLook
- test_mesh_io.py
- preview
- elements/__init__.py
- paths.py
- Release
- Film
- ._turn
- _FFmpegWriter
- test_trace_denoise.py
- vec.py
- MatcapPreview
- ._picker
- in_flight
- shader_files.py
- MarkerVisibility
- _clone_preview
- viewport.py
- test_body_regions.py
- AnnotationStore
- MeshBuffers
- BodyRegionSettings
- NeuralService
- test_spatial.py
- WholeFaceToggles
- jit.py
- .stage_images
- .paintGL
- SkeletonStore
- wakelock.py
- state.py
- engine_dir
- Human Skin renderer
- test_navigation.py
- Stroke
- coarse_lattice
- ._place_armature_node
- _Export
- Reflow
- test_trace_bvh.py
- Path tracer
- TriangleIndex
- SkinEdit
- .split
- raycast_mesh
- test_annotation.py
- StrokeBuffers
- write_exr
- .refresh_bookmarks
- VideoSettings
- .column_of
- OidnDenoiser
- ._chosen_armature
- lzw
- ModelPanel
- ui/preferences.py
- MeasureTool
- ThreadWakeLock
- test_render_panel.py
- release.yml
- ndarray
- ui/hotkeys.py
- .__init__
- denoise_oidn.py
- coarse_lattice
- test_workspace_layout.py
- _height_of
- test_the_disc_samples_where_the_shader_would
- .recall
- FormRun
- ._selected_rows
- .update_enabled
- refview/__init__.py
- _WindowsBackend
- ._place_joint
- _MacBackend
- section
- panel
- ._commit_node_drag
- ._place_form_landmark
- .film
- .film_changed
- sample_count
- .cancel
- ._active_changed
- _NameOnlyDelegate
- app
- ArmatureNode
- quad
- no_ffmpeg

## God Nodes (most connected - your core abstractions)
1. `Mesh` - 250 edges
2. `ViewerState` - 203 edges
3. `Viewport` - 167 edges
4. `Skeleton` - 114 edges
5. `Camera` - 113 edges
6. `MainWindow` - 103 edges
7. `RenderSettings` - 96 edges
8. `SceneObject` - 83 edges
9. `Armature` - 81 edges
10. `PrimaryForm` - 79 edges

## Surprising Connections (you probably didn't know these)
- `Orthographic extent derived from FOV and distance` --rationale_for--> `Camera`  [EXTRACTED]
  README.md → src/refview/core/camera.py
- `REFVIEW_RESOURCES resource override` --rationale_for--> `available_matcaps()`  [EXTRACTED]
  README.md → src/refview/paths.py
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

## Communities (222 total, 10 thin omitted)

### Community 0 - "SettingsWindow"
Cohesion: 0.14
Nodes (11): The preferences as they stand. Treat as read-only; use :meth:`set`., QWidget, Fill in the groups. A switch with nothing to put in the caption column is given…, Every command with its keys, each key a box that takes one keystroke. The list…, The one button that is not a preference, and what the window is for., Say what the view is really drawing with, beside what was asked for. A sample…, Put one field back into the store, which applies and saves it., Pull every control back into line with the store. Run when the window is built,… (+3 more)

### Community 1 - "test_preferences.py"
Cohesion: 0.07
Nodes (41): Preferences, Everything above, in one object, which is what gets saved and applied., Read preferences back, keeping whatever makes sense and no less. A field that…, app(), model(), fixture, What the artist prefers: kept apart from the document, and acted upon. Two…, An external drive that is not plugged in is not an empty gallery. (+33 more)

### Community 2 - "update_check.py"
Cohesion: 0.10
Nodes (31): check_for_update(), fetch_latest_release(), is_newer(), _macos_root_certificates(), _padded(), parse_version(), RuntimeError, Ask GitHub whether a newer release exists. The check is deliberately small and… (+23 more)

### Community 3 - "Viewport"
Cohesion: 0.06
Nodes (15): QOpenGLWidget, Free every GL object while the owning context is still current., Arm one tool, disarming the rest. Only one gesture can own the left button, so…, Drop whatever gesture is half-finished, without disarming the tool., One of the renderer's :data:`~refview.render.mesh_renderer.ANTIALIASING_MODES`., Renders the scene and turns mouse gestures into camera and tool actions., Slide the view so a point sits at the centre, keeping the angle., The gesture a key press chooses, if the transform tool is armed to hear it. (+7 more)

### Community 4 - "SceneObject"
Cohesion: 0.07
Nodes (21): duplicate_object(), ObjectStore, ndarray, Snapshot, One model in the scene. Three meshes are kept, as the viewer kept them when…, The centred mesh carried by ``matrix`` -- the mesh itself for the identity., Drop the derived meshes, after the rest mesh has been replaced., The objects of the scene, in the order the panel lists their roots. Exactly one… (+13 more)

### Community 5 - "trace/scene.py"
Cohesion: 0.03
Nodes (104): IntEnum, PathTraceSettings, filter_table(), ndarray, The inverse cumulative distribution of a separable filter, as offsets in…, develop_image(), develop_region(), exposure_scale() (+96 more)

### Community 6 - "MainWindow"
Cohesion: 0.05
Nodes (17): MainWindow, QMainWindow, The document this window edits., Open the window that writes the film of a form's making to a file. Nothing is…, Keep the menu entry agreeing with the panel's own checkbox., Put every panel button and menu entry where the tools now stand. Only one tool…, Swap between the eraser and the drawing mode it was called from., Path-trace the view, at the Render panel's size, into the Render window. (+9 more)

### Community 7 - "stroke_renderer.py"
Cohesion: 0.23
Nodes (11): Replace the reference grids; pass ``None`` to take them away. ``lines`` is a…, build_segment_vertices(), build_vertices(), _expand(), ndarray, Geometry for the surface annotations and the cross-section contour. Strokes are…, Expand strokes into the triangle soup the stroke shader expects. Every segment…, Expand loose ``(n, 2, 3)`` segments -- the section contour -- the same way. The… (+3 more)

### Community 8 - "GifWriter"
Cohesion: 0.08
Nodes (27): _bayer(), _blocks(), GifWriter, _indices(), _lookup(), palette_of(), ndarray, Path (+19 more)

### Community 9 - "core/camera.py"
Cohesion: 0.05
Nodes (60): Quat, Quat4, Projection, Enum, str, Interactive camera model driving both perspective and orthographic views., Projection used by :class:`Camera`., Turntable-orbit around ``pivot`` (defaults to the camera target). (+52 more)

### Community 10 - "RenderSettings"
Cohesion: 0.03
Nodes (78): EnvironmentMap, An HDRI read and made ready for the renderer. Built off the thread., What the radiance is multiplied by so that :attr:`peak` comes out at one. One…, A turn about the vertical axis, as a 3x3 matrix., rotation_y(), environment_matrix(), light_rig(), LightRig (+70 more)

### Community 11 - "autoskin.py"
Cohesion: 0.09
Nodes (29): _baked_rest(), _conjugate_gradients(), _CotLaplacian, _envelope_weights(), _Graph, _heat_weights(), _joint_distances(), _nearest_weights() (+21 more)

### Community 12 - "OptixDenoiser"
Cohesion: 0.07
Nodes (26): FunctionTable, OptixDenoiserGuideLayer, OptixDenoiserLayer, OptixDenoiserOptions, OptixDenoiserParams, OptixDenoiserSizes, OptixDeviceContextOptions, OptixImage2D (+18 more)

### Community 13 - "plane_clusters.py"
Cohesion: 0.06
Nodes (43): PlaneAxes, PlaneSet, One level of a fit: the planes the shader is to quantise against. A plane is a…, The planes a model falls into, at every count. Built once per mesh and per…, The best ``count`` planes, or as many as the model supports. A model whose…, _compact(), _consensus(), _cut() (+35 more)

### Community 14 - "Armature"
Cohesion: 0.05
Nodes (44): Armature, Bone, Point3, The end that is not ``index``., A graph of nodes and the bones joining them. When it came from a preset the…, The two points a bone runs between, or ``None`` if it dangles., The longest bone, falling back to the span of the nodes themselves., A plausible thickness for a node placed by hand. (+36 more)

### Community 15 - "environment.yml"
Cohesion: 0.40
Nodes (5): numpy, PySide6 and PyOpenGL installed with pip, Python 3.11 from conda-forge, refview conda environment, refview, PySide6 pinned below 6.8

### Community 16 - "ViewerState"
Cohesion: 0.05
Nodes (31): Command, ndarray, QObject, Write ``obj``'s turn and scale into its mesh, leaving it standing as it is.…, A parenting policy changed: what is shown and how solid may have too., The 4x4 that takes a point on the old rest mesh onto the new one. A point sits…, Carry the measurements, annotations, armature and forms through ``carry``., Have the HDRI at ``path`` read off the thread, and light with it when it lands.… (+23 more)

### Community 17 - "Skeleton"
Cohesion: 0.05
Nodes (40): bone_segments(), Every bone as ``(start, end)`` points, and which joint each belongs to. A joint…, Joint, make_joint(), _matrix16(), _pose_matrices(), ndarray, Whether the pose differs from the rest at all. (+32 more)

### Community 18 - "build_form"
Cohesion: 0.11
Nodes (30): build_form(), built_count(), form_mesh(), freeform_landmark(), landmark_signature(), ndarray, A landmark the artist has just named, keyed so it does not collide., The placed landmarks made exactly symmetric about the median plane. The midline… (+22 more)

### Community 19 - "CameraPanel"
Cohesion: 0.15
Nodes (6): CameraPanel, Start editing the selected view's name in place., Jump to a stored view by index., Step to the next or previous stored view, wrapping around., Edits the projection and manages the saved camera positions., test_the_camera_panel_takes_the_clip_planes_in_hand_where_the_fit_left_them()

### Community 20 - "PosePanel"
Cohesion: 0.05
Nodes (22): Assign one or more attributes on an object, remembering the old values.…, SetAttributes, Record an edit the viewport's tool worked out., PosePanel, QTreeWidgetItem, The skeleton the panel is about: the selected row's, else the last., Highlight a row, in the tree and in the view., Highlight the row for a joint picked in the view. (+14 more)

### Community 21 - "ShaderProgram"
Cohesion: 0.13
Nodes (8): ndarray, RuntimeError, Thin wrapper around an OpenGL shader program., Raised when a shader fails to compile or link., Upload a row-major numpy 4x4, transposing for GL's column-major., Compiles a vertex/fragment pair and caches its uniform locations. Uniform…, ShaderError, ShaderProgram

### Community 22 - "PoseTool"
Cohesion: 0.07
Nodes (44): JointRef, How skeletons are drawn, and how the pose tool behaves., SkeletonSettings, PoseTool, _project_many(), ndarray, The nearest unlocked joint of a visible skeleton under the cursor., The bone under the cursor, named by the joint at its far end. Taking hold of a… (+36 more)

### Community 23 - "test_planes_panel.py"
Cohesion: 0.08
Nodes (21): _names(), The Planes panel, where the clay is told which armature to build on. Most of…, It is a reordering of the making, not a structural edit, so an armature derived…, The question in front of this list is what one more step of Detail would buy,…, A session saved with two wires and reopened with one has to come back as…, Or there would be no way to turn one back on., A limb is four bones, and deciding not to block the arms in is one decision.…, It is rebuilt on every change, and ticking one row of a selected limb would be… (+13 more)

### Community 24 - "MeasurePanel"
Cohesion: 0.09
Nodes (14): lock_icon(), A padlock, shut or hanging open. Open reads as "this measurement will move if…, MeasurePanel, _NameOnlyDelegate, QStyledItemDelegate, QTreeWidgetItem, Reflect the tool state without re-emitting the toggle., Rebuild the tree from the store, preserving the selected row. (+6 more)

### Community 25 - "Camera"
Cohesion: 0.07
Nodes (21): Camera, ndarray, Near/far planes fitted to the scene bounding sphere., The near and far planes this frame: the fitted ones, unless set by hand. A…, Ray through a pixel, as ``(origin, unit direction)``. ``x``/``y`` are Qt widget…, Rays through a batch of pixels, as ``(origins, unit directions)``, ``(N, 3)``…, Project a world point to ``(x, y, ndc_depth)`` in widget pixels., Project ``(N, 3)`` world points to ``(xs, ys, ndc_depths)`` in widget pixels. (+13 more)

### Community 26 - "FrameTarget"
Cohesion: 0.03
Nodes (69): AccumTarget, ColorTarget, DepthTarget, FrameTarget, GeometryTarget, Offscreen render targets used by the high-quality, ghost and smoothing passes.…, A depth-only framebuffer, sampled afterwards as a texture., ``clamp_to_lit`` makes everything outside the map read as unshadowed. (+61 more)

### Community 27 - "SectionPanel"
Cohesion: 0.07
Nodes (20): Enum, ndarray, str, Cutting the model open with planes. A section is described by one plane -- an…, Unit plane normal, honouring the flip toggle., The half-spaces the current mode cuts with; empty when disabled., The direction the section plane faces., Unit axis, or ``None`` for a custom direction. (+12 more)

### Community 28 - "plane_volume.py"
Cohesion: 0.04
Nodes (111): _axes(), _back_inside(), _balloon(), Bed, block_bounds(), block_field(), block_labels(), block_splits() (+103 more)

### Community 29 - "ControlsWindow"
Cohesion: 0.22
Nodes (6): ControlsWindow, QWidget, The window the controls reference is read in. It was a message box, which is…, A scrolled, searchable page of prose., Find the next occurrence, wrapping round the end., Open the controls reference. A message box was the wrong container for this: it…

### Community 30 - "DenoiseService"
Cohesion: 0.19
Nodes (8): DenoiserInfo, DenoiseService, Future, The denoiser a setting stands for, here; probes if nothing has yet., Denoise off the calling thread; the future holds ``(image, info, note)``., The one thread every denoise runs on, and the denoisers it has started., Find out, on the service thread, which denoisers can run. The future holds a…, What the last probe found, or ``None`` before one has finished.

### Community 31 - "ShadingPanel"
Cohesion: 0.15
Nodes (6): Chooses the shading model and edits its light and surface parameters., Where on the body skin effects appear, and their relative strength., Pick an HDRI from disk and light with it., List the bundled HDRIs, and the one in use if it is from elsewhere., Freeze the slices the way the camera faces now. The view direction is the one…, ShadingPanel

### Community 32 - "SculptCache"
Cohesion: 0.06
Nodes (21): QThread, Holds the working state between one turn of the sliders and the next.…, The fit these settings ask for, refitting only if it has gone stale. The fit is…, The stand-in these settings ask for, or ``None`` for the model itself., SculptCache, An armature, as the clay reads it: where each length of wire runs. The order…, How many lumps the wire itself asks for., What a cache has to compare to know the wire has not moved. (+13 more)

### Community 33 - "symbol_button"
Cohesion: 0.09
Nodes (19): QTreeWidget, _NameOnlyDelegate, QPushButton, QStyledItemDelegate, QWidget, Allows in-place editing of the name column only., Add a group below the list rather than to the panel root., The points the preset was built from, and the means to move them. Its own list… (+11 more)

### Community 34 - "test_plane_clusters.py"
Cohesion: 0.06
Nodes (58): angle_deg(), bent_plate(), cube(), lumpy(), ndarray, parametrize, quad(), Fitting planes to a model's surface rather than only to its normals. What… (+50 more)

### Community 35 - "WakeLock"
Cohesion: 0.17
Nodes (13): Holds sleep off while the window that owns it is the one in front. The class…, WakeLock, Broken, The wake lock: it must ask once, drop once, and never take the viewer down., A backend that writes down what it was asked to do., A platform that refuses, the way an old or locked-down one might., The viewer must open and close normally on a machine that says no., Recorder (+5 more)

### Community 36 - "integrator.py"
Cohesion: 0.09
Nodes (47): camera_ray(), filter_offset(), device, Primary rays: the pixel filter, the lens, and the two projections. The pixel…, The ray through film position ``(x, y)`` in pixels, top-left origin., _accept(), any_rays(), cap_normal() (+39 more)

### Community 37 - "lights.py"
Cohesion: 0.10
Nodes (37): disc_hit(), disc_sample(), env_background(), _env_frame(), env_pdf(), env_radiance(), env_sample(), _env_world() (+29 more)

### Community 38 - "Frame"
Cohesion: 0.06
Nodes (29): carried(), _push_frame(), Nothing: each row inside the copy is linked on its own., Read a drag's payload back, or ``None`` if it is not one of ours., Make every control under ``root`` that can be copied Alt-draggable. A group is…, watch_tree(), CustomPanel, _detach() (+21 more)

### Community 39 - "VideoFormat"
Cohesion: 0.09
Nodes (13): Enum, str, Quality, What an artist should know before picking this one., How hard the encoder is asked to work at keeping the picture., H.264's constant-rate factor, where lower keeps more., MPEG-4's quantiser, 1 (best) to 31., WebP's quality, 0 to 100. (+5 more)

### Community 40 - "RenderJob"
Cohesion: 0.06
Nodes (42): The film: the sums a render adds its samples into, and the passes read off…, _hilbert_index(), JobState, _lower_priority(), pass_schedule(), Enum, A render in progress: the threads, the order the pixels are done in, and when…, Sample ranges of the progressive passes: 1, 1, 2, 4, 8, 16, 16, ... up to… (+34 more)

### Community 41 - "ndarray"
Cohesion: 0.08
Nodes (24): _corner_groups(), _face_cross(), _group_normals(), ndarray, Expanded triangle corners, shape ``(T, 3, 3)``., Which corners of a mesh share a normal under AutoSmooth, worked out once. What…, Whether ``mesh`` is laid out as the one the groups were read from., ``mesh`` -- the one the groups were read from, or it moved or posed -- shaded… (+16 more)

### Community 42 - "FrameBar"
Cohesion: 0.09
Nodes (13): FrameBar, framed(), QFormLayout, QPainter, QSize, QWidget, The mark beside a group's name: filled when open, a ring when shut. It is the…, The rows inside the frame. ``layout()`` is the frame's own, which stacks the… (+5 more)

### Community 43 - "ValueSlider"
Cohesion: 0.07
Nodes (11): _pull_slider(), QSize, QWidget, Re-scale the bar, e.g. once a model's size is known., Put the bar at a value without telling anyone it moved., Grow the bar to take in a value from beyond its end., Set the value the way a hand on the control would., The value the track stands at ``x`` pixels across. (+3 more)

### Community 44 - "gltf_loader.py"
Cohesion: 0.11
Nodes (32): _accessor(), _buffers(), _first_skin(), GltfLoadError, load_gltf(), _local_transform(), _primitive_geometry(), _primitive_skin() (+24 more)

### Community 45 - "ExportVideoDialog"
Cohesion: 0.09
Nodes (14): even(), ExportVideoDialog, Film, Path, QDialog, QWidget, ``value`` rounded down to a multiple of four. Two would do for H.264, which…, Where an artist says how the film should be written out. Everything on the… (+6 more)

### Community 46 - "trace/skin.py"
Cohesion: 0.13
Nodes (34): body_fetch(), bump(), burley_pdf(), diffusion_lengths(), dome(), _fract32(), hash4(), marks() (+26 more)

### Community 47 - "_Build"
Cohesion: 0.19
Nodes (14): _Build, _build_arm(), _build_leg(), _build_torso(), _humanoid_bones(), _mid(), ndarray, Somewhere to collect nodes while the rules that need each other run. (+6 more)

### Community 48 - "Agent Graph-First Instructions"
Cohesion: 0.50
Nodes (3): Query the graph before reading source, Run graphify update after modifying code, Copilot: graph-first repo questions

### Community 49 - "body_regions.py"
Cohesion: 0.10
Nodes (26): band_weights(), BodyMap, BodySource, bone_weights(), build_body_map(), looks_like_a_figure(), ndarray, Where on the body a point of the skin is, so that the skin can be marked as… (+18 more)

### Community 50 - "core/__init__.py"
Cohesion: 0.03
Nodes (100): Shift-snapped orbiting (1.1.0), Cross-section tool (1.1.0), High Quality shading mode (1.1.0), Pedestal (1.1.0), Every panel scrolls, Semantic versioning policy, Session format version 4, STL corner welding (+92 more)

### Community 51 - "test_matcap_preview.py"
Cohesion: 0.11
Nodes (30): QPoint, _drag(), _listed(), _matcap_file(), The matcap as its own control, and whether it tells the truth. The disc is only…, Positive rotation moves a feature clockwise, which is the way a drag goes.…, The picture follows the hand, which is the whole reason for the disc., Dragging further than the range goes is not a negative gamma. (+22 more)

### Community 52 - "test_armature.py"
Cohesion: 0.11
Nodes (38): build_humanoid(), Turn placed landmarks into a figure's armature. Anything whose landmarks are…, _figure(), ndarray, The armature graph, the humanoid landmarks and the joints they infer., Every plane through a straight line is as good as every other., The femoral head is in from the ASIS, below it and behind it, by shares of the…, A wire in two halves is not an armature anybody could bend. (+30 more)

### Community 53 - "ArmaturePanel"
Cohesion: 0.04
Nodes (31): ArmaturePanel, QTreeWidgetItem, Run a row's edit once Qt has finished delivering the current signal. Committing…, Arms the armature tool, lists its nodes and runs the guided presets., Adopt the viewport's tool, which is where the guided run lives., Reflect the tool state without re-emitting the toggle., Add an empty armature and select it., Begin a preset run against a fresh armature. (+23 more)

### Community 54 - "RegionSource"
Cohesion: 0.18
Nodes (8): _default_profiles(), Enum, str, How much of each skin effect one region gets, relative to its slider., Starting values for skin effects across a generic body., Where the region map comes from., RegionProfile, RegionSource

### Community 55 - "test_hotkeys.py"
Cohesion: 0.04
Nodes (46): QKeySequence, Command, HotkeyMap, Any, Which keys do what, as the artist has decided rather than as it ships. A hotkey…, Whether the artist has moved this command off what it ships with., Which command has these keys, if any., Every command with keys on it, declared or not, as id -> keys. (+38 more)

### Community 56 - "FilmExport"
Cohesion: 0.09
Nodes (16): Queue, _Encoder, FilmExport, frame_bytes(), QImage, QObject, An image's pixels, packed tight, whatever padding Qt left on its rows. Qt pads…, The encoding itself, living on a thread of its own. It takes frames off a short… (+8 more)

### Community 57 - "FormsPanel"
Cohesion: 0.05
Nodes (29): FormsPanel, QTreeWidgetItem, Arms the forms tool, runs the guided presets and lists what they built., Adopt the viewport's tool, which is where the guided run lives., Reflect the tool state without re-emitting the toggle., Begin a run against a fresh form: a preset's walk, or a freeform's., Take up the selected freeform again, so more landmarks can go on it. The same…, The freeform the highlighted row belongs to, when no run is on. (+21 more)

### Community 58 - "PlanesPanel"
Cohesion: 0.14
Nodes (10): PlanesPanel, Lay one length of wire earlier or later, as one undoable step., Put the design matrix back the way it reads a figure., Hold the settings a recording is built from still while it runs. A film is a…, Show what this way of working needs, and put the rest away. A setting that does…, The line under the normals slider: what the setting has asked for., Breaks the form into planes, in the shading or in the geometry itself., Re-read the armatures and what the chosen one is laying down. Called whenever… (+2 more)

### Community 59 - "pose_panel.py"
Cohesion: 0.08
Nodes (32): What to call the joint filling a humanoid slot: ``"knee.L"`` is ``"Knee L"``., role_name(), build_humanoid_skeleton(), detail_joints(), humanoid_positions(), humanoid_roles(), looks_humanoid(), ndarray (+24 more)

### Community 60 - "Progress"
Cohesion: 0.08
Nodes (21): Exception, CancelledError, Progress, What a long piece of work says about itself while it runs, and how it is…, Ask the work to stop at its next report., How far along, 0 to 1, or ``None`` when the work has not said., Whether the work has said how much there is to do., A window onto part of a parent's range; see :meth:`Progress.slice`. (+13 more)

### Community 61 - "Workspace"
Cohesion: 0.05
Nodes (28): QDockWidget, QTabBar, PanelDock, A dock that can go anywhere, with :class:`DockTitle` across the top., _number_in(), QMainWindow, QObject, QSettings (+20 more)

### Community 62 - "form_group"
Cohesion: 0.07
Nodes (17): QComboBox, QPushButton, QWidget, A strip of buttons that one form row can show or hide as a unit., _row(), QWidget, _row(), _format_bytes() (+9 more)

### Community 63 - "test_forms.py"
Cohesion: 0.05
Nodes (80): merged(), One convex piece of a form: its hull vertices and outward-wound faces., The hull of the points with its faces bowed out; see :func:`rounded_hull`., The longest side of the box the solid sits in., Whether a point lies inside, or within ``slack`` of the surface., What is left on the ``normal @ x <= offset`` side of a plane. The hull of the…, Several flat meshes as one, or ``None`` when there is nothing to draw., Solid (+72 more)

### Community 64 - "application.py"
Cohesion: 0.07
Nodes (28): ArgumentParser, QSplashScreen, Application, _apply_startup_arguments(), build_parser(), _create_splash(), _fitted_title_font(), main() (+20 more)

### Community 65 - "render_frame.py"
Cohesion: 0.11
Nodes (28): Rect, OutputSettings, How large the picture is and how it is saved., clamp_size(), frame_rect(), framed_camera(), memory_estimate(), output_size() (+20 more)

### Community 66 - "skeleton.py"
Cohesion: 0.08
Nodes (20): BoneLabels, Buried, Enum, str, When the length of a bone is written beside it., What becomes of the part of the armature the model is standing in front of. An…, AutoSkin, AutoSkinError (+12 more)

### Community 67 - "PrimaryForm"
Cohesion: 0.05
Nodes (47): FormLandmarkRef, form_spec(), FormSettings, median_plane_ready(), mirror_form_landmarks(), PrimaryForm, The midline landmarks, which are what the median plane is fitted to., One form in the document: which recipe, and where its landmarks are. The solids… (+39 more)

### Community 68 - "_derived"
Cohesion: 0.08
Nodes (29): _kept_laying(), Fresh bones, laid the way the armature was already laying them. The bone list…, The nodes and bones an armature's landmarks now imply. A node's name and…, rebuild(), _derived(), A guess the artist corrects is theirs, and the mirror leaves it alone., The new list is the edit; the old one has to survive to be undone to., Mirroring moves a guess in place, which must not reach the undo history. (+21 more)

### Community 69 - "test_objects.py"
Cohesion: 0.07
Nodes (49): concatenated(), loose_parts(), Several meshes as one, in the coordinates they already stand in. The units are…, The triangles of ``mesh`` named by index, with only the vertices they use., The triangles of ``mesh`` gathered into the pieces that touch, largest first.…, submesh(), _bare(), merge_objects() (+41 more)

### Community 70 - "build_bvh"
Cohesion: 0.38
Nodes (6): _area(), build_bvh(), ndarray, A bounding-volume hierarchy over triangle boxes, built by the surface-area…, Half the surface area of boxes; nought for an empty (inverted) one., Build the tree over triangle boxes. Returns the triangle order, and per node…

### Community 71 - "test_plane_solids.py"
Cohesion: 0.04
Nodes (99): auto_smooth(), A copy of ``mesh`` shaded smooth across every edge gentler than ``degrees``.…, plane_regions(), Break the surface into patches and merge them back into planes., A stand-in for ``mesh`` blocked in out of ``planes``, worked from one side. The…, sculpt_mesh(), The same the other way about: a lump adds material, so the form grows., test_the_clay_only_ever_builds_up_towards_the_model() (+91 more)

### Community 72 - "ObjectTool"
Cohesion: 0.12
Nodes (14): _axis_param(), Gizmo, _Grip, ObjectTool, ndarray, The three directions the arms run along, in world space. A move and a turn are…, Where the gizmo for an object at ``world`` falls on screen, or ``None`` if…, Which handle a screen point is over: ``"centre"``, ``"x"``, ``"y"``, ``"z"`` or… (+6 more)

### Community 73 - "._built"
Cohesion: 0.33
Nodes (4): QImage, QRect, Where the sphere goes: square, centred, above the legend., The graded disc at ``side`` pixels, rebuilt only when it has to be. A drag…

### Community 74 - "ArmatureSettings"
Cohesion: 0.11
Nodes (24): ArmatureSettings, How the armature is drawn, and how new nodes are placed., The landmarks still to place, in order, the current one first., The landmark the artist is being asked for right now., How many landmarks are placed, out of how many will be asked for., Pass over the landmark being asked for; the figure loses what it fed., Un-skip or un-place the landmark before this one, and ask again. Returns the…, _at() (+16 more)

### Community 75 - "auto_skin"
Cohesion: 0.17
Nodes (29): auto_skin(), Skin ``mesh`` to ``skeleton``, both given in the same coordinates. The skeleton…, ``names`` with any repeat numbered, since the skin matches joints by name., unique_names(), AutoSkinSettings, What the artist sets before auto-skinning, and rarely needs to., _arm(), _dense() (+21 more)

### Community 76 - "load_matcap_pixels"
Cohesion: 0.15
Nodes (23): Color, Charcoal matcap, Terracotta clay matcap, Jade matcap, Steel matcap, Studio white matcap, Wax skin matcap, load_matcap_pixels() (+15 more)

### Community 77 - "test_custom_panels.py"
Cohesion: 0.07
Nodes (23): QMimeData, app(), custom(), _drop_on(), fixture, Panels the artist builds, and putting them back next time. A hand-built panel…, A panel reorganised between versions loads with a gap, not an error., A group is not a row, so it goes ahead of the group it was dropped on. (+15 more)

### Community 78 - "test_skeleton.py"
Cohesion: 0.13
Nodes (29): quat_from_axis_angle(), The model as ``skeleton`` poses it, or ``rest`` itself when it cannot. Linear…, skinned_mesh(), _arm(), ndarray, Skeletons: the joint tree, posing, skinning, and where skeletons come from., The strip as a GLB with a two-joint skin, optionally saved mid-bend., Three joints in a line along +X: shoulder, elbow, wrist. (+21 more)

### Community 79 - "core/preferences.py"
Cohesion: 0.11
Nodes (20): _as_kind_of(), _clamp(), equal(), _fill(), FolderPreferences, InterfacePreferences, NavigationPreferences, Any (+12 more)

### Community 80 - "core/environment.py"
Cohesion: 0.07
Nodes (59): direction_to_uv(), dominant_light(), downsized(), EnvironmentLoadError, evaluate_sh(), _exr_rgb(), _halve(), irradiance_sh() (+51 more)

### Community 81 - "NavigationController"
Cohesion: 0.08
Nodes (18): DragMode, NavigationController, Enum, ndarray, Mouse-gesture to camera-motion mapping. Orbiting pivots on the point where the…, Orbit in whole increments of ``step`` degrees from the drag's start., Zoom by wheel notches, keeping the point under the cursor fixed. ``anchor`` is…, Degrees of yaw per pixel, signed by whether the drag is inverted. (+10 more)

### Community 82 - "._apply"
Cohesion: 0.19
Nodes (6): Slot that writes one field of the light settings., Slot that writes one field of the surface settings., Slot that writes one field of the high-quality settings., Slot that writes one field of the pedestal settings., Slot that writes one field of the contour shading settings., Slot that writes one field of the grid settings.

### Community 83 - "._commit_objects"
Cohesion: 0.07
Nodes (20): ObjectsEdit, Snapshot, A copy of ``obj``'s mesh on top of it, made active, as one undo step., Scale ``objects`` so each is the size of the active one, as one undo step. The…, The largest of ``obj``'s three extents as it stands in the world., Re-read how solid each part is drawn, without touching the geometry., An edit to the objects -- a move, a parenting, a removal -- as two snapshots.…, Where everything stands now; the start of a gesture keeps one. (+12 more)

### Community 84 - "test_forms_panel.py"
Cohesion: 0.10
Nodes (32): app(), _click(), panel(), _pending(), _pick(), _place_all(), fixture, The Forms panel: the guided run it drives, and the document it writes. The… (+24 more)

### Community 85 - "test_session.py"
Cohesion: 0.07
Nodes (24): MeasurementSettings, How measurements are drawn and how their lengths are written out., Render a scene-unit length as a labelled display string., Handle, The nearest grabbable endpoint under the cursor, if any. Only unlocked, visible…, Session persistence, measurements and bookmarks., The slider is linear in how much of a turn one plane covers., A step of the slider is worth a fixed share more planes, not a fixed number of… (+16 more)

### Community 86 - "ArmatureTool"
Cohesion: 0.09
Nodes (12): LandmarkRef, ArmatureTool, Handle, Begin a preset run against an armature already in the store., Where a click at ``(x, y)`` would put a node. With free placement the node…, Where a grabbed node should move to. Free placement -- and a drag that wanders…, The thickness a resize drag is asking for: the cursor's reach, in world units., The nearest grabbable node under the cursor, if any. Only unlocked nodes of a… (+4 more)

### Community 87 - "ViewportRenderPreview"
Cohesion: 0.10
Nodes (13): Film, ndarray, The picture and its guides, as a film holds them., request_from_film(), ndarray, QImage, QObject, Hold the preview still while a render runs, and pick it up again after. (+5 more)

### Community 88 - "MatcapPanel"
Cohesion: 0.08
Nodes (28): QScrollArea, MatcapLoadError, RuntimeError, Raised when an image cannot be used as a matcap., added_matcaps(), forget_matcap(), MatcapPanel, Path (+20 more)

### Community 89 - "AnnotatePanel"
Cohesion: 0.19
Nodes (3): AnnotatePanel, Arms the annotate tool and edits the brush it paints with., Reflect the tool state without re-emitting the toggle.

### Community 90 - "overlay.py"
Cohesion: 0.06
Nodes (41): QPointF, Named point-to-point measurements and their presentation options., DepthDrag, draw_rail(), draw_text(), Shared marker appearance, visibility, and constrained depth gestures., A grid across the depth axis, at the depth the point has reached. Returns…, One marker object for endpoints, nodes, landmarks and tool previews. (+33 more)

### Community 91 - "main_window.py"
Cohesion: 0.05
Nodes (52): AnnotateMode, Enum, str, Freehand annotations painted onto the model surface. A stroke is a polyline of…, What the annotate tool does with a drag. The first three describe the shape a…, The handful of undoable edits the whole application is built from.…, Undo/redo stack. Every document edit is expressed as a :class:`Command` that…, _draw_glyph() (+44 more)

### Community 92 - "RenderWindow"
Cohesion: 0.05
Nodes (25): BaseException, QObject, Starts, watches and finishes renders for the Render panel and window., Render ``inputs`` (a :class:`~refview.trace.scene.TraceInputs`), stopping any…, Denoise a render's film now, with the settings as they are., Run DLSS 5 Neural Rendering on a render as it is developed now., Enhance again once the colour or Neural Rendering sliders stop moving., A render, finished or under way, and everything needed to show and save it. (+17 more)

### Community 93 - "test_elements.py"
Cohesion: 0.08
Nodes (19): Copies of controls: what they drive, and what keeps them honest. The contract a…, The original changed without saying so; the copy catches up anyway., A panel taken apart underneath a copy must not take the window with it., Controls that cannot be used take the room of controls that can., Folding is not a lock: switching it on again restores what was there., A matcap has no light to aim, so the Light group goes -- and its space. The…, Run the refresh the shared timer would have run., ``self._mode`` is ``mode``; the group called Mode settles for a number. (+11 more)

### Community 94 - "PlaneSettings"
Cohesion: 0.03
Nodes (103): Film, film_key(), planes_for(), The stages a form passes through on its way from a block to a figure. The…, What a film depends on. Everything that changes the shape of any stage, and…, How many solids each stage of a film is made of. Every count from the coarsest…, The detail setting that asks for ``solids``, or ``None`` if none does. The…, Work the form stage by stage, handing each one back as it is finished. A… (+95 more)

### Community 95 - "Measurement"
Cohesion: 0.12
Nodes (10): Measurement, MeasurementStore, ndarray, The live list; mutate through the methods below where possible., Append a measurement, auto-naming it when no name is supplied., A straight distance between two points on the model surface., Distance in scene units., One end of the measurement, ``0`` for the start and ``1`` for the end. (+2 more)

### Community 96 - "ReflowLayout"
Cohesion: 0.14
Nodes (9): Orientations, QLayout, QLayoutItem, QRect, Put the items where the packing said, sharing out any room left. A panel is…, Whether an item asked to be given more height than it needs., Lays its items out in as many equal columns as the width allows., ReflowLayout (+1 more)

### Community 97 - "OrientationSettings"
Cohesion: 0.10
Nodes (24): OrientationSettings, A rigid turn from the file's axes to the viewer's Y-up world., Whether the model is used exactly as the file stored it., Path, Turn every object the same way; see :meth:`set_object_orientation`. For files…, Turn one object, bringing the marks made on it along. Measurements,…, Turning an imported model the right way up., A Z-up scan and a Y-up sculpt stand in one scene, each read its own way. (+16 more)

### Community 98 - "_wires"
Cohesion: 0.14
Nodes (27): _bar(), _bed_for(), _holds(), A long ellipsoid: one closed form with an obvious axis to lie along., A model read onto a lattice, ready for lumps to be laid on it., Whether a fitted solid has a point inside it., An armature for the volume, with ``off`` naming the rows taking no clay., The claim the whole armature mode rests on. A lump that merely landed near its… (+19 more)

### Community 99 - "FormStore"
Cohesion: 0.18
Nodes (4): FormStore, An ordered, named collection of forms, like the other stores., A name for a new form of this recipe, numbered past any it already has. A form…, test_a_form_store_names_forms_past_the_ones_it_has()

### Community 100 - "clone.py"
Cohesion: 0.03
Nodes (78): QAbstractButton, QLineEdit, QSlider, QSpinBox, _begin(), can_clone(), clone(), _clone_button() (+70 more)

### Community 101 - "skin_detail.py"
Cohesion: 0.17
Nodes (20): burley_marginal(), burley_profile(), cellular(), diffusion_lut(), _fade(), fbm(), ndarray, Procedural skin micro-relief and the pre-integrated diffusion table. Reference… (+12 more)

### Community 102 - "Path"
Cohesion: 0.11
Nodes (13): A flat-shaded mesh, every triangle with its own three corners. Corners are not…, Path, Apply a matcap image, reporting unreadable files to the user., Pick up whatever was last being worked on, if that was asked for. A session…, Write down the session just saved or loaded, for the next start., Write down the model just opened, for when there is no session. This also…, Load a model, reporting failures without tearing down the window. In the…, Read a model file off the window, then hand it to ``adopt`` here. (+5 more)

### Community 103 - "Mesh"
Cohesion: 0.04
Nodes (70): compute_vertex_normals(), Mesh, Return a copy turned by a 3x3 rotation, e.g. to fix the up axis. Rotations…, Return a copy carried by a full 4x4 -- a move, a turn and a scale together.…, Return a copy whose bounding-box centre sits at the origin., Area-weighted smooth vertex normals for an indexed triangle soup., An indexed triangle mesh with per-vertex positions and normals. The viewer…, _empty() (+62 more)

### Community 104 - ".mouseReleaseEvent"
Cohesion: 0.09
Nodes (11): Record the finished drag as a single undo step., Record the turn as one undo step., Alt forces the camera gesture, whichever tool is armed., Record the finished drag as one step, or read a press as a selection., Track whatever the cursor is over, so the overlay can respond., Track the node and bone under the cursor; True when anything changed., Make the object under the cursor the active one., Record the finished pull as one step, or read a press as a selection. (+3 more)

### Community 105 - "ProgressCard"
Cohesion: 0.13
Nodes (9): _outcome(), ProgressCard, QPainter, QWidget, One task: its name, its message, its bar, and a cross to stop it. Painted by…, The word a finished card ends on., The cards for the window's tasks, floated over the bottom of the viewport. Told…, TaskBanner (+1 more)

### Community 106 - "test_typing_past_the_geometry_slider_buys_a_finer_lattice_and_nothing_else"
Cohesion: 0.33
Nodes (5): lattice_fineness(), How much finer than usual a detail setting asks the lattice to be. One at the…, How much finer than usual the geometry's lattice is worked on., The slider's own end already asks for every plane a fit will give, so what a…, test_typing_past_the_geometry_slider_buys_a_finer_lattice_and_nothing_else()

### Community 107 - "ColorButton"
Cohesion: 0.11
Nodes (11): _clone_swatch(), _pull_swatch(), _AxisBox, ColorButton, QColor, QDoubleSpinBox, QSize, QWidget (+3 more)

### Community 108 - "test_tasks.py"
Cohesion: 0.15
Nodes (17): Qt user interface: the viewport widget, the panels and the main window., app(), fixture, Work run off the window, and the cards that show it running., Turn the event loop until ``until()`` says so, or give up., runner(), _spin(), test_a_result_arriving_after_the_cross_is_thrown_away() (+9 more)

### Community 109 - "materials.py"
Cohesion: 0.16
Nodes (26): ggx_d(), ggx_eval(), ggx_sample(), material_alpha(), principled_eval(), _principled_parts(), principled_sample(), device (+18 more)

### Community 110 - "DockTitle"
Cohesion: 0.13
Nodes (7): QToolButton, DockTitle, QSize, QWidget, The bar across the top of a dock: a switch, a name and two buttons., As tall as the bar really is. A dock puts the panel directly below its title…, StandardPixmap

### Community 111 - "test_reflow.py"
Cohesion: 0.18
Nodes (17): _block(), _panel(), QLabel, The layout that decides how many columns a panel is. A panel does not know…, A tree or a gallery is worth as much of the dock as is going spare., What the columns are for: the same groups, in less height., The scroll area sizes the panel from this, so it has to be the truth., A column of plain groups sits at the top of a tall panel. (+9 more)

### Community 112 - "Session"
Cohesion: 0.06
Nodes (36): ObjectRecord, What a session writes down about an object; the mesh itself stays in its file., The store as a session writes it: parents by index into the same list., records_for(), Path, Session file that sits beside a model, e.g. ``bust.refview.json``., A snapshot of everything worth keeping between runs., Session (+28 more)

### Community 113 - "Task"
Cohesion: 0.10
Nodes (15): Any, BaseException, QObject, T, Mark the task over. The runner does this; a begun task's driver does., The function itself, living on the worker thread., Runs work off the GUI thread and keeps the window told. :attr:`started` and…, Every task in flight, oldest first. (+7 more)

### Community 114 - "AddItem"
Cohesion: 0.06
Nodes (27): Camera motion is deliberately not undoable, AddItem, Any, Command, Append an item to a document list., Delete the item at ``index``, putting it back in place on undo., Swap the whole contents of a document list. Used for bulk edits -- clearing the…, RemoveItem (+19 more)

### Community 115 - "BookmarkStore"
Cohesion: 0.12
Nodes (9): BookmarkStore, CameraBookmark, A camera pose stored under a name., An ordered list of :class:`CameraBookmark` with cycling support., Index of the most recently recalled bookmark, or ``-1``., Mark a bookmark as the one cycling continues from., Deletion goes through the undo stack, so the store only tracks position., test_bookmarks_cycle_and_wrap() (+1 more)

### Community 116 - "test_open_files.py"
Cohesion: 0.12
Nodes (13): opens_as(), What a file opens as, by its suffix: a model, a session, a matcap or an HDRI., app(), opened(), fixture, parametrize, Files arriving from outside: the command line, a drop, or the desktop's "Open…, One offscreen Qt application for the run; see test_film_recorder. (+5 more)

### Community 117 - "sampler.py"
Cohesion: 0.16
Nodes (24): bounce_set(), _direction_numbers(), hash32(), hash_combine(), hash_float(), _laine_karras(), nested_uniform_scramble(), pixel_seed() (+16 more)

### Community 118 - "decode"
Cohesion: 0.27
Nodes (8): _coerce(), decode(), encode(), Any, T, Tolerant conversion between dataclasses and plain JSON structures. Sessions…, Convert dataclasses, enums, tuples and numpy arrays to JSON types., Build an instance of the dataclass ``cls`` from ``data``.

### Community 119 - "neural.py"
Cohesion: 0.10
Nodes (27): _box_blur(), check_size(), composite(), feather(), masked(), missing_reason(), NeuralError, NeuralPoisonedError (+19 more)

### Community 120 - "ViewportOverlay"
Cohesion: 0.08
Nodes (29): project_visible(), Handle, ndarray, QColor, QFont, QPainter, QRectF, Convert a 0-1 RGB tuple to a QColor. (+21 more)

### Community 121 - "test_camera.py"
Cohesion: 0.11
Nodes (9): _distance_or_none(), A clipping distance as a file wrote it, or ``None`` for one left to the fit., parametrize, Camera behaviour: framing, projection round trips and the navigation gestures., A drag applies many small steps, and the pivot barely moves on screen. It is…, test_clip_planes_set_by_hand_override_the_fit_within_reason(), test_orbit_keeps_the_pivot_under_the_cursor(), test_serialisation_round_trip() (+1 more)

### Community 122 - "ArmatureStore"
Cohesion: 0.16
Nodes (5): ArmatureStore, An ordered, named collection of armatures, usually holding one. Deliberately…, The live list; the undo commands operate on it directly., Append an empty armature, auto-naming it when no name is supplied., test_an_armature_survives_a_session_round_trip()

### Community 123 - "ShadingMode"
Cohesion: 0.04
Nodes (52): BucketOrder, ClaySettings, ColorSettings, _copy(), DenoiserBackend, DenoiserDevice, DenoiserQuality, FilmSettings (+44 more)

### Community 124 - "obj_loader.py"
Cohesion: 0.11
Nodes (30): _assemble(), _face_corners(), _float_table(), _index_pairs(), _load_fast(), _load_generic(), load_obj(), ObjLoadError (+22 more)

### Community 125 - "FakeEngine"
Cohesion: 0.10
Nodes (32): NeuralSettings, NVIDIA DLSS 5 Neural Rendering, run on the developed picture after denoising.…, NeuralBridge, The engine, loaded once, and the calls into it. ``library`` stands in for the…, Look for the engine in ``folder`` (from the preferences), or only where it…, set_engine_dir(), test_the_controller_enhances_after_denoising(), test_the_rendered_viewport_shows_the_enhanced_picture() (+24 more)

### Community 126 - "forms.py"
Cohesion: 0.06
Nodes (51): convex_hull(), DegenerateHullError, flat_mesh(), _outward(), _patch_samples(), ndarray, ValueError, Convex solids from points: the hull, a cut through it, and its mesh. A primary… (+43 more)

### Community 127 - "Cuda"
Cohesion: 0.15
Nodes (8): Cuda, CudaError, RuntimeError, The CUDA driver, as much of it as moving a picture to the GPU and back needs.…, The driver, and the primary context of one device., NVIDIA's OptiX AI denoiser, run on the GPU through the driver. The denoiser is…, The OptiX denoiser holds the primary context first, with the driver's flags., test_the_cuda_context_is_made_one_the_engine_joins()

### Community 128 - "._upload_sculpt"
Cohesion: 0.12
Nodes (7): The armature the clay is to be built on, if one was chosen. Read here rather…, Rebuild the planar stand-in and hand it to the renderer. Cutting a form into…, Cut the stand-in on a thread; see :meth:`_upload_sculpt`., Show the recording as a task, its bar the stages landed so far., The cross on the recording's card: the film is dropped, the switch too., A stage landed: show it if it is the one being looked at., Draw whichever stage of ``film`` the scrub handle is on.

### Community 129 - "._sync_scene"
Cohesion: 0.09
Nodes (10): Cut the mesh with each section plane and expand the result to strokes., The wire changed: redraw it, and re-cut anything built on it. Not mid-drag,…, A skeleton changed: redraw it, and let the skin's body map follow its bones., What the renderer draws: each object as it stands, AutoSmoothed if asked., ``mesh`` shaded by the object's smoothing groups, found once and kept. The…, The whole scene as one mesh, as the planes and the skin tracer read it. The…, Tell the renderer what the skin's body map is made from now., Hand the renderer a re-posed model and nothing else. For the frames of a pose… (+2 more)

### Community 130 - "colour.py"
Cohesion: 0.21
Nodes (17): _aces(), develop(), _encode(), linear_to_display(), _neutral(), device, From scene light to pixel values: exposure, the view transform, and the…, The sRGB encoding of one linear value, for tests and the panel. (+9 more)

### Community 131 - "SurfacePicker"
Cohesion: 0.07
Nodes (26): BoneRef, AnnotationSettings, The annotate tool's brush, shared by every stroke it lays down., AnnotateTool, ndarray, Painting annotations onto the model surface. Every shape is laid down the same…, Centre and world radius of the eraser, or ``None`` when off the model., Add one freehand point, unless the cursor has barely moved. (+18 more)

### Community 132 - "ExportLook"
Cohesion: 0.07
Nodes (22): The stage at ``index``, clamped to what has actually been recorded., One moment in the making of a form. :attr:`solids` is how many blocks or lumps…, What to call this stage in the panel, under the scrub handle., Stage, ExportLook, What the frames are to look like, as against what they are of. Laid over the…, Which of the things drawn over the model belong in the frames., ``base`` with this export's choices laid over it. (+14 more)

### Community 133 - "test_mesh_io.py"
Cohesion: 0.20
Nodes (13): Reading the mesh formats the viewer imports., Negative face indices count back from the most recent vertex., A minimal GLB holding the tetrahedron under a scaled node., test_an_unsupported_suffix_is_reported(), test_ascii_stl_matches_the_binary_one(), test_binary_stl_welds_shared_corners(), test_glb_applies_node_transforms_and_reports_metres(), test_glb_computes_normals_when_the_file_has_none() (+5 more)

### Community 134 - "preview"
Cohesion: 0.29
Nodes (7): app(), gallery_settings(), preview(), fixture, The gallery's list on a settings file of the tests' own, empty to begin with., One offscreen Qt application for the run; see test_film_recorder., A disc the size the panel gives it, with settings of its own to write.

### Community 135 - "elements/__init__.py"
Cohesion: 0.04
Nodes (62): The small controls that are not sliders: a swatch, and a point in space., make_switch(), QCheckBox, One dock per panel, with a bar of its own across the top. Every panel is its…, Put a show/hide switch at the left of the bar and return it., A square that is on or off, and is clickable all over. A check box decides…, The square that shows or hides what a panel draws. One is kept on each dock's…, Switch (+54 more)

### Community 136 - "paths.py"
Cohesion: 0.18
Nodes (19): available_environments(), available_matcaps(), _bundled_root(), cache_dir(), environment_dir(), image_path(), matcap_dir(), model_dir() (+11 more)

### Community 137 - "Release"
Cohesion: 0.11
Nodes (19): QRunnable, The newest published release, as GitHub describes it., Release, Ask GitHub for the newest release in the background. The startup check is…, _CheckTask, is_skipped(), QObject, QWidget (+11 more)

### Community 138 - "Film"
Cohesion: 0.22
Nodes (6): Film, ndarray, Linear radiance and coverage per pixel, ``(h, w, 4)`` float32, premultiplied., How much of each pixel the model covers, 0 to 1: the alpha without the…, World-space normals of the first surface, unit length where there is one., Distance of the first surface along the view, 0 where there is none.

### Community 139 - "._turn"
Cohesion: 0.13
Nodes (9): _angle(), Redraw from the settings, which something else has changed., Put the grading back, which is the one thing a disc cannot show., Turn the matcap by the angle the cursor swept about the centre. By angle and…, Two grades on one drag: one along each axis of the movement. Both move together…, Keep the angle in -180 to 180, the range the setting is stored in., The angle of ``point`` about ``centre``, anticlockwise with y upwards., An angle difference brought back into -pi to pi. (+1 more)

### Community 140 - "_FFmpegWriter"
Cohesion: 0.13
Nodes (10): _FFmpegWriter, ndarray, What an export needs of whatever is doing the encoding., Offered the last frame before the first is written, if it helps., Write one frame, held for ``seconds``., Give up, leaving nothing half-written behind., Raw frames down a pipe, a finished file out the other end. The frames go in as…, Nothing to do: ffmpeg reads the whole stream before it decides. (+2 more)

### Community 141 - "test_trace_denoise.py"
Cohesion: 0.26
Nodes (12): DenoiseSettings, DenoiseRequest, _backends(), fixture, parametrize, The denoisers, each as far as this machine can run it, and EXR output., _scene(), service() (+4 more)

### Community 142 - "vec.py"
Cohesion: 0.16
Nodes (21): add(), basis(), clamp(), length(), linear3(), madd(), mul(), neg() (+13 more)

### Community 143 - "MatcapPreview"
Cohesion: 0.11
Nodes (11): QMenu, MatcapPreview, _push_preview(), Path, QSize, A matcap on a sphere, which is also how the matcap is graded., Offer the picture back as a file: as graded here, or as it came. A grading…, What a copy of this is called when it is dropped into a panel. (+3 more)

### Community 144 - "._picker"
Cohesion: 0.08
Nodes (14): ndarray, Rub out the stroke points under the eraser, live., Turn the lights by how far the drag has come: across about the vertical, up in…, Take hold of a node, to move it, resize it, or just to select it. This works…, Apply the drag live, so the artist sees the wire bend as they pull it., Take hold of a landmark, to move it or just to say which one it is., Apply the drag live, so the figure re-forms under the cursor., Orbit increment while Shift is held, or 0 for a free orbit. (+6 more)

### Community 145 - "in_flight"
Cohesion: 0.19
Nodes (5): in_flight(), Whether the drag is a copy being moved out of a hand-built panel., Whether this drag is a copied control being let go over the model. Dragging a…, Whether a point in the window's own coordinates is on the model., Take a copied control out of whichever hand-built panel holds it.

### Community 146 - "shader_files.py"
Cohesion: 0.19
Nodes (9): _expand(), load_glsl(), Reading the GLSL out of :file:`render/glsl`. Each program's source lives in a…, The source of ``name`` with its includes, constants and defines worked in., _read(), GLSL sources for the viewport, read from :file:`render/glsl`. A handful of…, Skin BRDF and bounded-depth light transport, shared by preview and refinement.…, The GLSL on disk: its includes and constants, and that every program is whole. (+1 more)

### Community 147 - "MarkerVisibility"
Cohesion: 0.18
Nodes (5): MarkerVisibility, Cache surface occlusion by view and position for every kind of marker. The…, Whether the last pass is recent enough to be read instead of repeated., Mark these points as standing in front of the surface, untested. For frames…, Answer for a batch of points at once, ahead of being asked one by one. Every…

### Community 148 - "_clone_preview"
Cohesion: 0.21
Nodes (7): _clone_preview(), _pull_preview(), ndarray, QWidget, Point the preview at the settings it edits. The object itself, not a copy: this…, The matcap image, in the orientation the renderer uploads it. ``None`` for the…, The matcap image this is drawing, for a copy of it to draw too.

### Community 149 - "viewport.py"
Cohesion: 0.05
Nodes (40): PlacedLandmark, A graph of named points under the form, and the wire it stands for. An armature…, One anatomical point the artist put on the model during a guided run., _centre(), form_landmark_title(), Point3, The freeform landmark the artist named with this key, if any., The named landmarks with one more, or the same one re-described. (+32 more)

### Community 150 - "test_body_regions.py"
Cohesion: 0.29
Nodes (12): _column(), _figure_bones(), ndarray, Where on the body the skin is: bones, height bands, the map, and the settings., A thin column standing from the ground to ``height``., _region(), test_height_bands_follow_the_canon_and_are_soft_at_the_edges(), test_points_go_to_the_region_of_the_nearest_bone_and_blend_between() (+4 more)

### Community 151 - "AnnotationStore"
Cohesion: 0.17
Nodes (4): AnnotationStore, An ordered collection of strokes, oldest first., The live list; the undo commands operate on it directly., Single-key shortcuts, scoped so they never eat text input. They only fire while…

### Community 152 - "MeshBuffers"
Cohesion: 0.04
Nodes (37): MatcapSettings, Post-processing applied to the sampled matcap texel., EnvironmentTextures, The map, the sampling tables, and the uniforms that describe them., Put a map on the card, or take it off; cheap when it is the one already there., Point ``program`` at the map, scaled by ``scale_factor`` on top of the rig's…, OpenGL rendering layer: shader programs, textures and the scene renderer., MeshBuffers (+29 more)

### Community 153 - "BodyRegionSettings"
Cohesion: 0.18
Nodes (9): BodyRegionSettings, Where the regions come from, and what each does to the skin effects., One region's multiplier for ``effect`` after another, in :data:`REGIONS` order., Keep loaded settings finite and inside the supported shader domain., ndarray, The parameter row and the region multipliers for…, skin_parameters(), test_marks_and_body_regions_write_to_the_material_and_presets_leave_them_alone() (+1 more)

### Community 154 - "NeuralService"
Cohesion: 0.18
Nodes (9): NeuralInfo, NeuralService, Future, Whether Neural Rendering can run here, and on what., The one thread Neural Rendering runs on, and the engine it has loaded. One…, Find out, on the service thread, whether the engine is here. The future holds a…, What the last probe found, or ``None`` before one has finished., Enhance ``display``, ``(h, w, 4)`` display values, off the calling thread.… (+1 more)

### Community 155 - "test_spatial.py"
Cohesion: 0.26
Nodes (11): _grid(), The picking accelerator: it must be fast without changing any answer., A bumpy height field, so rays hit different triangles at different depths., The pruned candidate set must never miss the true intersection., Every parent must enclose its children, or a ray could slip past a leaf., test_a_batch_of_rays_gets_the_same_candidates_as_one_at_a_time(), test_a_ray_that_misses_the_model_is_pruned_away(), test_every_triangle_lands_in_exactly_one_leaf() (+3 more)

### Community 156 - "WholeFaceToggles"
Cohesion: 0.14
Nodes (10): QApplication, QObject, Making the whole of a switch the part you can press. The theme turns every…, Turns a press anywhere on a switch into a click on it., Put the rule in place for every switch in the application., WholeFaceToggles, The theme makes a check box a button; Qt still thinks it is a tick box. Left…, Alt and a drag copies a control; that gesture must reach its own filter. (+2 more)

### Community 157 - "jit.py"
Cohesion: 0.13
Nodes (15): _pass(), The built-in denoiser: an edge-avoiding a-trous wavelet filter (Dammertz et al.…, adaptive_error(), Add samples ``s0`` to ``s1`` of every unfinished pixel in the rectangle to the…, Mark blocks whose noise has fallen below ``threshold`` as done; returns pixels…, render_tile(), available(), _install_frozen_locator() (+7 more)

### Community 158 - ".stage_images"
Cohesion: 0.23
Nodes (7): QOpenGLFramebufferObject, QImage, Draw the scene into ``surface`` and read it back as an image., Lay the overlay -- and the caption, if it was asked for -- on a frame. Painted…, One stage, rendered as it would be exported. For the preview., Render each of ``stages`` offscreen, at the size and look asked for. A…, An offscreen target the frames are drawn into, made once per export.…

### Community 159 - ".paintGL"
Cohesion: 0.17
Nodes (5): Use the same cached visibility test for bones and all point markers., Which part wears the line this frame, and how solid it is, or ``None``. Also…, Hand the renderer the depth grid, or take it away, before a frame., Whether a gesture in the view is moving something right now. What holds the…, The render's size in pixels, as the Render panel sets it for this view.

### Community 160 - "SkeletonStore"
Cohesion: 0.18
Nodes (3): An ordered collection of skeletons, like the other document stores., The skeleton the model follows: the first one bound to its rig., SkeletonStore

### Community 161 - "wakelock.py"
Cohesion: 0.16
Nodes (9): _Backend, _platform_backend(), Keeping the machine awake while the viewer is the window in front. An artist…, The freedesktop screensaver service, which hands back a cookie., The backend for this machine, or a do-nothing one if it cannot be had., A way of asking one platform to stay awake., Ask for sleep to be held off., Withdraw the request. (+1 more)

### Community 162 - "state.py"
Cohesion: 0.08
Nodes (36): Model orientation (1.1.0), STL and glTF import (1.1.0), Annotations drawn as widened geometry, core never imports Qt, Every document edit is a command, Three-layer separation: core, render, ui, Measurements drawn in screen space with QPainter, Units are adopted, never guessed (+28 more)

### Community 163 - "engine_dir"
Cohesion: 0.50
Nodes (4): _complete(), engine_dir(), Path, The folder holding all three engine files, or ``None`` when there is none. The…

### Community 164 - "Human Skin renderer"
Cohesion: 0.25
Nodes (7): Human Skin renderer, Marks and body regions, Material and transport, Scheduling, precision and compatibility, Surface, The HDRI, Where to change it

### Community 165 - "test_navigation.py"
Cohesion: 0.36
Nodes (10): _azimuth(), Mouse gestures driving the camera, including Shift-snapped orbiting., Compass angle of the camera around the object, in degrees., Snapped angles are measured from the press, so the two modes agree., _start(), test_a_free_orbit_follows_the_mouse_exactly(), test_releasing_shift_resumes_the_free_orbit_from_there(), test_snapping_holds_still_until_the_next_step() (+2 more)

### Community 166 - "Stroke"
Cohesion: 0.20
Nodes (7): An empty stroke carrying the current brush., One painted polyline lying on the surface., Stroke, The strokes being laid down; the overlay previews them in 2D., The surviving arc wraps past the start of the list, so the gap is rotated to…, test_a_broken_circle_stays_one_piece(), test_normals_are_padded_to_match_the_points()

### Community 167 - "coarse_lattice"
Cohesion: 0.50
Nodes (4): coarse_lattice(), fixture, MonkeyPatch, Read every model on a small lattice, so the suite stays quick.

### Community 168 - "._place_armature_node"
Cohesion: 0.33
Nodes (3): Which armature an edit lands in, counting a guided run as binding., Drop a node, or record the landmark a guided run is asking for., A click on a length of wire lengthens the chain rather than branching off it.…

### Community 169 - "_Export"
Cohesion: 0.20
Nodes (7): The engine's controls for one frame, as its ABI version 6 lays them out. Each…, The engine's controls for a still picture with ``settings``. A still has no…, render_parameters(), RenderParameters, _Export, A function as a DLL exports it: callable, and taking ``argtypes`` and…, test_settings_become_the_engines_controls()

### Community 170 - "Reflow"
Cohesion: 0.30
Nodes (4): QWidget, A widget laid out by :class:`ReflowLayout`, sized to fit its columns. A scroll…, Add a widget at a position, rather than only at the end., Reflow

### Community 171 - "test_trace_bvh.py"
Cohesion: 0.33
Nodes (12): _cast(), _geometry(), The path tracer's tree and rays, against brute force., _rays(), _soup(), _sphere_geometry(), test_a_ghost_is_hit_as_often_as_it_is_solid(), test_nearest_hit_matches_brute_force_on_a_soup() (+4 more)

### Community 172 - "Path tracer"
Cohesion: 0.13
Nodes (14): Colour, Compilation, Denoisers, DLSS 5 Neural Rendering, Human Skin, Integrator, Jobs, Lights (+6 more)

### Community 173 - "TriangleIndex"
Cohesion: 0.13
Nodes (17): Picking about a hundred times faster, Morton-curve leaf boxes for picking, Picking accelerator, built on first use and kept for the mesh's life., _morton_order(), ndarray, Spatial index that keeps picking fast on large meshes. Every click, every hover…, Box the leaves up, coarsest level first and the leaves themselves last., Indices that sort ``points`` along a Morton (Z-order) curve. Neighbours on the… (+9 more)

### Community 174 - "SkinEdit"
Cohesion: 0.10
Nodes (11): setter, BakeEdit, Dressing an object in a skin made for a skeleton, or taking it off. One step…, Writing an object's turn and scale into its mesh -- Reset XForm -- or undoing…, The active object turned and centred but not posed or placed., The active object exactly as its file stored it., Set the active object's file mesh; its rest mesh is turned from it as at a load., The active object, made on the spot when a mesh is handed to an empty scene. (+3 more)

### Community 175 - ".split"
Cohesion: 0.22
Nodes (6): ndarray, Half-open index ranges of the contiguous ``True`` regions of ``mask``., Strokes with the points within ``radius`` of ``center`` rubbed out. Returns…, Normals padded to match the points, so callers can zip them freely., Break the stroke into the runs of points ``keep`` marks as surviving., _runs()

### Community 176 - "raycast_mesh"
Cohesion: 0.13
Nodes (25): _cross(), Hit, intersects_bounds(), ndarray, Ray/mesh intersection used by the measuring and annotating tools. The test…, Row-wise cross product, without :func:`numpy.cross`'s axis shuffling., Snap a hit onto the nearest corner of its triangle, when close enough.…, A point where a ray met the mesh surface. (+17 more)

### Community 177 - "test_annotation.py"
Cohesion: 0.31
Nodes (9): line_stroke(), Surface annotations: erasing, splitting and the geometry handed to GL., A stroke running along +X, one unit apart, with +Y normals., test_a_closed_stroke_gains_the_wrapping_segment(), test_each_segment_becomes_six_vertices(), test_erasing_keeps_the_brush_and_drops_stubs(), test_erasing_nothing_reports_no_change(), test_erasing_the_middle_splits_a_stroke_in_two() (+1 more)

### Community 178 - "StrokeBuffers"
Cohesion: 0.25
Nodes (3): A single vertex buffer holding every visible stroke., Replace the buffer contents with a prepared vertex block., StrokeBuffers

### Community 179 - "write_exr"
Cohesion: 0.31
Nodes (8): ndarray, Path, Writing a render as OpenEXR: the light as it is, and its passes as layers. An…, Write ``layers`` -- ``"RGBA"`` first, then passes by name -- to ``path``.…, Every channel of an EXR by name, as the file groups them; for tests., read_exr_channels(), write_exr(), test_exr_layers_round_trip()

### Community 180 - ".refresh_bookmarks"
Cohesion: 0.25
Nodes (3): QListWidgetItem, Take the planes in hand where the fit left them, or hand them back., Update the projection controls only. The camera changes on every frame of an…

### Community 181 - "VideoSettings"
Cohesion: 0.07
Nodes (33): _encode_arguments(), _encoders(), ffmpeg_path(), _no_window(), open_writer(), Path, RuntimeError, Turning a sequence of rendered frames into a file someone can play. A film of a… (+25 more)

### Community 182 - ".column_of"
Cohesion: 0.25
Nodes (3): How many columns this layout would break into at ``width``., Which column a widget currently sits in, or -1 if it is not laid out., How many columns the widget is currently broken into.

### Community 183 - "OidnDenoiser"
Cohesion: 0.29
Nodes (3): OidnDenoiser, ndarray, A filter, kept for its size. One instance belongs to one thread.

### Community 184 - "._chosen_armature"
Cohesion: 0.24
Nodes (6): QListWidgetItem, The armature the clay is being built on, or ``None``. An index past the end of…, The bones of the chosen armature, in the order the clay goes down. Every intact…, Take lengths of wire out of the clay, or put them back. A tick on a row that…, Put the clay on all of the wire, or take it off all of it., Write which lengths of wire take clay, as one undoable step.

### Community 185 - "lzw"
Cohesion: 0.36
Nodes (5): lzw(), The GIF flavour of LZW: variable-width codes, packed low bit first. Straight…, A plain GIF LZW decoder, for testing the encoder against. Deliberately written…, TestLzw, unlzw()

### Community 186 - "ModelPanel"
Cohesion: 0.06
Nodes (14): ModelPanel, QTreeWidgetItem, Bind the panel to the viewport's transform tool., Reflect the tool state without re-emitting the toggle., Choose the gesture, from the menu or a key., Rebuild the tree from the store, with the active object current., Offer every object the active one could hang from., The objects whose rows are selected, in list order. (+6 more)

### Community 187 - "ui/preferences.py"
Cohesion: 0.10
Nodes (19): current(), forget(), PreferenceStore, QObject, QSettings, _qcolor(), Where the preferences are kept, and what happens when one changes.…, Push the preferences that something in the process holds a copy of.… (+11 more)

### Community 188 - "MeasureTool"
Cohesion: 0.10
Nodes (12): MeasureTool, ndarray, Consume a picked point; returns a measurement on the second click., Length of the rubber band currently being dragged out, if any., Picks points and turns pairs of them into measurements. The tool stays armed…, Drop the half-finished measurement and the hover preview., Where a click at ``(x, y)`` would put a point. With free placement the point…, Where a grabbed endpoint should move to. Free placement -- and a drag that… (+4 more)

### Community 189 - "ThreadWakeLock"
Cohesion: 0.22
Nodes (4): Hold sleep off, or stop holding it, whichever is not already true., Drop the request, if one is out. Safe to call more than once., Holds sleep off from a thread of its own, for as long as some work runs. For a…, ThreadWakeLock

### Community 190 - "test_render_panel.py"
Cohesion: 0.17
Nodes (5): app(), panel(), fixture, The Render panel and the Render window, offscreen., test_neural_rendering_controls_write_their_settings()

### Community 191 - "release.yml"
Cohesion: 0.47
Nodes (5): Publish job creates the GitHub release, PyInstaller build from packaging/refview.spec, Release triggered by a v* tag, Windows, Intel macOS and Apple Silicon matrix, Tag-driven desktop releases

### Community 192 - "ndarray"
Cohesion: 0.29
Nodes (3): ndarray, Every node position as ``(n, 3)``., The landmarks as a mapping a preset builder can read.

### Community 193 - "ui/hotkeys.py"
Cohesion: 0.05
Nodes (56): QKeySequenceEdit, QShortcut, ask_for(), assign(), command_for(), control_of(), decorate(), describe() (+48 more)

### Community 194 - ".__init__"
Cohesion: 0.10
Nodes (10): _plain(), QAction, Open the preferences, on one group when the menu asked for one., Push the preferences that this window's own parts hold a copy of. The store has…, Put the docks and the hand-built panels back where they were. Unless the artist…, A menu entry's text as a name: no accelerator ampersand, no trailing dots., Give each panel a dock of its own, tabbed together on the right. Each panel can…, Which panels are open, and the panels the artist builds. Rebuilt every time it… (+2 more)

### Community 195 - "denoise_oidn.py"
Cohesion: 0.39
Nodes (6): gpu_name(), _module(), OidnError, RuntimeError, Intel Open Image Denoise, through the ``mitsuba-oidn`` bindings. Open Image…, The GPU Open Image Denoise would use, or ``None`` for none.

### Community 196 - "coarse_lattice"
Cohesion: 0.33
Nodes (6): app(), coarse_lattice(), fixture, MonkeyPatch, One Qt application for the whole run; offscreen, so CI needs no display.…, Read every model on a small lattice, so the suite stays quick.

### Community 197 - "test_workspace_layout.py"
Cohesion: 0.24
Nodes (7): app(), _Plain, fixture, QMainWindow, A layout saved before a panel existed still tabs that panel in with the rest., test_a_new_panel_joins_the_tab_strip_of_an_old_layout(), _window()

### Community 198 - "_height_of"
Cohesion: 0.40
Nodes (3): _height_of(), QSize, How tall an item needs to be once it has been given ``width``.

### Community 199 - "test_the_disc_samples_where_the_shader_would"
Cohesion: 0.33
Nodes (6): parametrize, ``sampleMatcap``, transcribed from the GLSL, for a camera down +z. Deliberately…, The mapping :func:`sample` uses, for one normal rather than a grid., _shader_uv(), test_the_disc_samples_where_the_shader_would(), _widget_uv()

### Community 201 - "FormRun"
Cohesion: 0.40
Nodes (3): FormRun, Begin a run against a form already in the store., A guided form part-way through.

### Community 204 - "refview/__init__.py"
Cohesion: 0.50
Nodes (3): Reference Viewer 3D -- a matcap-shaded OBJ, STL and glTF viewer for sculpting., Read the version from ``pyproject.toml``, bundled or in the source checkout., _read_version()

### Community 205 - "_WindowsBackend"
Cohesion: 0.25
Nodes (5): ``SetThreadExecutionState``: a flag on this thread, not a handle. The flags…, _WindowsBackend, skipif, The flag the viewer sets is the one Windows reports back afterwards., test_windows_really_sets_the_execution_state()

### Community 207 - "_MacBackend"
Cohesion: 0.33
Nodes (3): c_void_p, _MacBackend, An IOKit power assertion, held by id until it is released.

### Community 208 - "section"
Cohesion: 0.50
Nodes (4): app(), fixture, One offscreen Qt application for the run; see test_film_recorder., section()

### Community 209 - "panel"
Cohesion: 0.50
Nodes (4): app(), panel(), fixture, One offscreen Qt application for the run; see test_film_recorder.

### Community 210 - "._commit_node_drag"
Cohesion: 0.33
Nodes (3): Record the finished gesture: a move, a resize, or a plain click. A press that…, Run a bone between two nodes of the same armature., A node moved by hand stops following its landmarks. Recorded as its own step…

### Community 214 - "sample_count"
Cohesion: 0.50
Nodes (3): How many samples the framebuffer bound right now is drawing with. One where…, sample_count(), How many samples this view is really drawing with, or ``None``. Asked of GL…

### Community 218 - "app"
Cohesion: 0.67
Nodes (3): app(), fixture, One offscreen Qt application for the run; see test_film_recorder.

### Community 219 - "ArmatureNode"
Cohesion: 0.09
Nodes (24): ArmatureNode, One joint of the wire: where it is, and how thick the form is there., ndarray, Drop a new node into the middle of a bone, taking its thickness from the ends., What the armature becomes when a picked point is dropped into it. Returns the…, Mirror what is missing, then rebuild the figure from the whole set. The…, The same question in three dimensions, for interpolating along a bone., _share_between() (+16 more)

### Community 220 - "quad"
Cohesion: 0.67
Nodes (3): fixture, quad(), Two triangles covering the unit square on the z = 0 plane.

### Community 221 - "no_ffmpeg"
Cohesion: 0.67
Nodes (3): no_ffmpeg(), fixture, A machine with no video encoder on it, which is most of them.

## Knowledge Gaps
- **27 isolated node(s):** `refview`, `FunctionTable`, `OptixDenoiserOptions`, `OptixDenoiserGuideLayer`, `OptixDenoiserLayer` (+22 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Mesh` connect `Mesh` to `ExportLook`, `SceneObject`, `trace/scene.py`, `RenderSettings`, `autoskin.py`, `plane_clusters.py`, `ViewerState`, `Skeleton`, `build_form`, `PoseTool`, `test_body_regions.py`, `MeshBuffers`, `BodyRegionSettings`, `FrameTarget`, `SectionPanel`, `plane_volume.py`, `test_spatial.py`, `SculptCache`, `SkeletonStore`, `state.py`, `test_plane_clusters.py`, `RenderJob`, `ndarray`, `test_trace_bvh.py`, `gltf_loader.py`, `TriangleIndex`, `SkinEdit`, `ExportVideoDialog`, `raycast_mesh`, `body_regions.py`, `core/__init__.py`, `RegionSource`, `test_forms.py`, `skeleton.py`, `PrimaryForm`, `test_objects.py`, `test_plane_solids.py`, `auto_skin`, `test_skeleton.py`, `test_forms_panel.py`, `overlay.py`, `main_window.py`, `quad`, `PlaneSettings`, `OrientationSettings`, `_wires`, `FormStore`, `Path`, `Session`, `obj_loader.py`, `forms.py`?**
  _High betweenness centrality (0.161) - this node is a cross-community bridge._
- **Why does `ViewerState` connect `ViewerState` to `test_preferences.py`, `Viewport`, `SceneObject`, `trace/scene.py`, `MainWindow`, `Armature`, `Skeleton`, `CameraPanel`, `viewport.py`, `test_body_regions.py`, `PoseTool`, `MeasurePanel`, `BodyRegionSettings`, `FrameTarget`, `state.py`, `SkinEdit`, `body_regions.py`, `test_matcap_preview.py`, `pose_panel.py`, `MeasureTool`, `test_render_panel.py`, `.__init__`, `test_objects.py`, `test_workspace_layout.py`, `auto_skin`, `test_custom_panels.py`, `section`, `panel`, `._commit_objects`, `test_forms_panel.py`, `ArmatureTool`, `overlay.py`, `main_window.py`, `RenderWindow`, `test_elements.py`, `OrientationSettings`, `test_tasks.py`, `Session`, `Task`, `ViewportOverlay`, `FakeEngine`?**
  _High betweenness centrality (0.081) - this node is a cross-community bridge._
- **Why does `Viewport` connect `Viewport` to `._upload_sculpt`, `._sync_scene`, `test_preferences.py`, `SurfacePicker`, `ExportLook`, `trace/scene.py`, `MainWindow`, `ViewerState`, `._picker`, `build_form`, `viewport.py`, `PoseTool`, `.stage_images`, `.paintGL`, `._place_armature_node`, `ExportVideoDialog`, `VideoSettings`, `FilmExport`, `MeasureTool`, `.__init__`, `PrimaryForm`, `test_objects.py`, `ObjectTool`, `._place_joint`, `NavigationController`, `._commit_node_drag`, `._place_form_landmark`, `.film`, `ArmatureTool`, `ViewportRenderPreview`, `._active_changed`, `sample_count`, `overlay.py`, `main_window.py`, `PlaneSettings`, `.mouseReleaseEvent`, `test_tasks.py`, `ViewportOverlay`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Are the 60 inferred relationships involving `Mesh` (e.g. with `AutoSkin` and `AutoSkinError`) actually correct?**
  _`Mesh` has 60 INFERRED edges - model-reasoned connections that need verification._
- **Are the 14 inferred relationships involving `ViewerState` (e.g. with `MainWindow` and `OverlayParts`) actually correct?**
  _`ViewerState` has 14 INFERRED edges - model-reasoned connections that need verification._
- **Are the 21 inferred relationships involving `Viewport` (e.g. with `_Encoder` and `ExportLook`) actually correct?**
  _`Viewport` has 21 INFERRED edges - model-reasoned connections that need verification._
- **Are the 9 inferred relationships involving `Skeleton` (e.g. with `AutoSkin` and `AutoSkinError`) actually correct?**
  _`Skeleton` has 9 INFERRED edges - model-reasoned connections that need verification._