# Graph Report - reference-viewer  (2026-12-15)

## Corpus Check
- 233 files · ~687,710 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 7173 nodes · 16767 edges · 222 communities (219 shown, 3 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 863 edges (avg confidence: 0.58)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6108f741`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- SettingsWindow
- test_preferences.py
- Release
- Viewport
- state.py
- trace/scene.py
- MainWindow
- Stroke
- gif.py
- PoseTool
- SceneRenderer
- autoskin.py
- OptixDenoiser
- Mesh
- Armature
- Viewer tools
- ViewerState
- Skeleton
- ._build_objects
- CameraPanel
- PosePanel
- ShaderProgram
- ._commit_objects
- test_planes_panel.py
- MeasurePanel
- Camera
- test_skin.py
- SectionPanel
- ndarray
- ControlsWindow
- DenoiseService
- ShadingPanel
- FilmRecorder
- FrameTarget
- test_plane_clusters.py
- WakeLock
- integrator.py
- lights.py
- Frame
- film_export.py
- convex.py
- mesh.py
- FrameBar
- ValueSlider
- Rig
- ExportVideoDialog
- trace/skin.py
- landmarks.py
- Agent Graph-First Instructions
- body_regions.py
- core/__init__.py
- test_matcap_preview.py
- build_humanoid
- ArmaturePanel
- paths.py
- test_hotkeys.py
- FilmExport
- FormsPanel
- PlanesPanel
- pose_panel.py
- Progress
- PointEdit
- form_group
- test_forms.py
- application.py
- render_frame.py
- EnvironmentMap
- PrimaryForm
- Preview
- test_objects.py
- _Target
- test_plane_solids.py
- ObjectTool
- PathTraceSettings
- test_armature.py
- test_skin_gl.py
- load_matcap_pixels
- test_custom_panels.py
- SectionSettings
- core/preferences.py
- core/environment.py
- NavigationController
- caption.py
- ArmatureNode
- test_forms_panel.py
- ProgressCard
- GifWriter
- ViewportRenderPreview
- MatcapPanel
- plane_volume.py
- watch_keys
- session.py
- RenderWindow
- test_elements.py
- PlaneSettings
- RenderController
- ReflowLayout
- skin_detail.py
- windows
- FormStore
- clone.py
- jit.py
- Path
- test_body_regions.py
- .mouseReleaseEvent
- test_environment.py
- test_spatial.py
- skeleton.py
- test_tasks.py
- materials.py
- DockTitle
- test_reflow.py
- .source_mesh
- Task
- History
- BookmarkStore
- test_open_files.py
- sampler.py
- .paintGL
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
- clay_lumps
- AnnotationSettings
- ExportLook
- main_window.py
- MeshBuffers
- RegionSource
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
- OverlayParts
- MeasureTool
- viewport.py
- record
- RenderView
- DataTexture
- OrientationSettings
- NeuralService
- test_slider.py
- theme.py
- geometry.py
- .stage_images
- AnnotateTool
- Workspace
- wakelock.py
- test_workspace_layout.py
- engine_dir
- Human Skin renderer
- OpenRequests
- ._apply
- Wires
- ._place_armature_node
- Hit
- .__init__
- test_trace_bvh.py
- Path tracer
- spatial.py
- .__init__
- _shifts
- raycast_mesh
- MatcapSettings
- ._start_update_check
- write_exr
- Reflow
- VideoSettings
- prepare_environment
- TriangleIndex
- .current
- armature.py
- ModelPanel
- ui/preferences.py
- ReplaceItems
- ThreadWakeLock
- test_render_panel.py
- ndarray
- ._menu_action
- ui/hotkeys.py
- block_splits
- ._commit_node_drag
- outline
- armature_tool.py
- SamplingTables
- .film
- ViewportMenu
- FormRun
- _wire_frame
- ColorButton
- .matrix
- _WindowsBackend
- refview/__init__.py
- _MacBackend
- ._place_joint
- .column_of
- section
- ._place_form_landmark
- .install
- box
- sample_count
- background_basis
- coarse_lattice
- app
- quad
- _height_of
- app

## God Nodes (most connected - your core abstractions)
1. `Mesh` - 250 edges
2. `ViewerState` - 205 edges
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
- 3-file cycle: `src/refview/ui/elements/__init__.py -> src/refview/ui/elements/custom.py -> src/refview/ui/elements/caption.py -> src/refview/ui/elements/__init__.py`
- 4-file cycle: `src/refview/ui/elements/__init__.py -> src/refview/ui/elements/custom.py -> src/refview/ui/elements/clone.py -> src/refview/ui/elements/slider.py -> src/refview/ui/elements/__init__.py`

## Hyperedges (group relationships)
- **The bundled matcap set** — resources_matcaps_clay_terracotta_matcap, resources_matcaps_charcoal_matcap, resources_matcaps_jade_matcap, resources_matcaps_steel_matcap, resources_matcaps_studio_white_matcap, resources_matcaps_wax_skin_matcap, tools_generate_matcaps_matcappreset, tools_generate_matcaps_render [INFERRED 0.85]
- **The four generic undo commands** — src_refview_core_commands_setattributes, src_refview_core_commands_additem, src_refview_core_commands_removeitem, src_refview_core_commands_replaceitems, src_refview_core_history_command, readme_every_edit_is_a_command [EXTRACTED 1.00]
- **Windows binary-compatibility decisions** — readme_pyside6_pinned_below_68, environment_pip_installed_binaries, environment_python_311, github_workflows_release_pyinstaller_build [INFERRED 0.75]

## Communities (222 total, 3 thin omitted)

### Community 0 - "SettingsWindow"
Cohesion: 0.14
Nodes (11): The preferences as they stand. Treat as read-only; use :meth:`set`., QWidget, Fill in the groups. A switch with nothing to put in the caption column is given…, Every command with its keys, each key a box that takes one keystroke. The list…, The one button that is not a preference, and what the window is for., Say what the view is really drawing with, beside what was asked for. A sample…, Put one field back into the store, which applies and saves it., Pull every control back into line with the store. Run when the window is built,… (+3 more)

### Community 1 - "test_preferences.py"
Cohesion: 0.09
Nodes (30): _clamp(), Preferences, Everything above, in one object, which is what gets saved and applied., Read preferences back, keeping whatever makes sense and no less. A field that…, Pull anything out of range back into it. The window cannot produce these…, Read the preferences off the machine. Never raises., What the artist prefers: kept apart from the document, and acted upon. Two…, An external drive that is not plugged in is not an empty gallery. (+22 more)

### Community 2 - "Release"
Cohesion: 0.08
Nodes (39): check_for_update(), fetch_latest_release(), is_newer(), _macos_root_certificates(), _padded(), parse_version(), RuntimeError, Ask GitHub whether a newer release exists. The check is deliberately small and… (+31 more)

### Community 3 - "Viewport"
Cohesion: 0.06
Nodes (18): QOpenGLWidget, Free every GL object while the owning context is still current., Arm one tool, disarming the rest. Only one gesture can own the left button, so…, Drop whatever gesture is half-finished, without disarming the tool., One of the renderer's :data:`~refview.render.mesh_renderer.ANTIALIASING_MODES`., Renders the scene and turns mouse gestures into camera and tool actions., Slide the view so a point sits at the centre, keeping the angle., The gesture a key press chooses, if the transform tool is armed to hear it. (+10 more)

### Community 4 - "state.py"
Cohesion: 0.05
Nodes (39): concatenated(), Several meshes as one, in the coordinates they already stand in. The units are…, The triangles of ``mesh`` named by index, with only the vertices they use., submesh(), _bare(), duplicate_object(), merge_objects(), ObjectRecord (+31 more)

### Community 5 - "trace/scene.py"
Cohesion: 0.06
Nodes (73): IntEnum, filter_table(), ndarray, The inverse cumulative distribution of a separable filter, as offsets in…, empty_geometry(), flatten(), Geometry, NamedTuple (+65 more)

### Community 6 - "MainWindow"
Cohesion: 0.05
Nodes (19): MainWindow, QMainWindow, The document this window edits., Open the window that writes the film of a form's making to a file. Nothing is…, Keep the menu entry agreeing with the panel's own checkbox., Put every panel button and menu entry where the tools now stand. Only one tool…, Swap between the eraser and the drawing mode it was called from., Path-trace the view, at the Render panel's size, into the Render window. (+11 more)

### Community 7 - "Stroke"
Cohesion: 0.05
Nodes (39): AnnotationStore, ndarray, Half-open index ranges of the contiguous ``True`` regions of ``mask``., An ordered collection of strokes, oldest first., The live list; the undo commands operate on it directly., Strokes with the points within ``radius`` of ``center`` rubbed out. Returns…, One painted polyline lying on the surface., Normals padded to match the points, so callers can zip them freely. (+31 more)

### Community 8 - "gif.py"
Cohesion: 0.10
Nodes (21): _bayer(), _blocks(), _indices(), _lookup(), lzw(), palette_of(), ndarray, Writing an animated GIF with nothing but numpy and the standard library. The… (+13 more)

### Community 9 - "PoseTool"
Cohesion: 0.04
Nodes (69): JointRef, Quat, Quat4, compose(), euler_to_quat(), matrix_to_quat(), quat_between(), quat_conjugate() (+61 more)

### Community 10 - "SceneRenderer"
Cohesion: 0.06
Nodes (32): normal_matrix(), ndarray, Point the shading pass at the shadow map and the occlusion buffer., Flood the exposed interior with a flat colour so the cut reads solid. The…, The bright outline where the section plane meets the surface., Draw the annotations, depth-tested against the model but not each other.…, The depth grid, in the scene: hidden where the model is nearer. Depth-tested…, The reference grids: in the scene, behind whatever stands on them. Drawn as the… (+24 more)

### Community 11 - "autoskin.py"
Cohesion: 0.06
Nodes (62): auto_skin(), AutoSkin, AutoSkinError, _baked_rest(), bone_segments(), _conjugate_gradients(), _CotLaplacian, _envelope_weights() (+54 more)

### Community 12 - "OptixDenoiser"
Cohesion: 0.10
Nodes (18): OptixDenoiser, ndarray, NVIDIA's OptiX AI denoiser, run on the GPU through the driver. The denoiser is…, ``(h, w, 3)`` linear light in, the same out; guides are ``(h, w, 3)`` too.…, NVIDIA OptiX, reached through the display driver: for now, its AI denoiser.…, load_library(), Optix, OptixError (+10 more)

### Community 13 - "Mesh"
Cohesion: 0.03
Nodes (85): Mesh, Return a copy turned by a 3x3 rotation, e.g. to fix the up axis. Rotations…, Return a copy carried by a full 4x4 -- a move, a turn and a scale together.…, Return a copy whose bounding-box centre sits at the origin., An indexed triangle mesh with per-vertex positions and normals. The viewer…, _empty(), plane_axes(), PlaneAxes (+77 more)

### Community 14 - "Armature"
Cohesion: 0.05
Nodes (39): Armature, Bone, Point3, The end that is not ``index``., A graph of nodes and the bones joining them. When it came from a preset the…, The two points a bone runs between, or ``None`` if it dangles., The longest bone, falling back to the span of the nodes themselves., A plausible thickness for a node placed by hand. (+31 more)

### Community 15 - "Viewer tools"
Cohesion: 0.05
Nodes (42): Annotating, Armature, Camera, Cross-section, Forms, Grid, Hotkeys, Matcap controls (+34 more)

### Community 16 - "ViewerState"
Cohesion: 0.04
Nodes (42): ndarray, Path, Write ``obj``'s turn and scale into its mesh, leaving it standing as it is.…, A parenting policy changed: what is shown and how solid may have too., The 4x4 that takes a point on the old rest mesh onto the new one. A point sits…, Carry the measurements, annotations, armature and forms through ``carry``., Take the display unit from the file when the format declares one. Only glTF…, Set the active matcap, or fall back to the built-in one. (+34 more)

### Community 17 - "Skeleton"
Cohesion: 0.06
Nodes (31): Joint, _matrix16(), _pose_matrices(), ndarray, Whether the pose differs from the rest at all., A copy with the rest translation replaced and the frame kept., A tree -- or a forest -- of joints and the pose they stand in., Every joint, parents before children. A file may list a child before its… (+23 more)

### Community 18 - "._build_objects"
Cohesion: 0.25
Nodes (5): _NameOnlyDelegate, _ObjectTree, QStyledItemDelegate, Allows in-place editing of the name column only., A tree whose rows can be dropped onto one another to hang one from another. Qt…

### Community 19 - "CameraPanel"
Cohesion: 0.11
Nodes (9): CameraPanel, QListWidgetItem, Take the planes in hand where the fit left them, or hand them back., Update the projection controls only. The camera changes on every frame of an…, Start editing the selected view's name in place., Jump to a stored view by index., Step to the next or previous stored view, wrapping around., Edits the projection and manages the saved camera positions. (+1 more)

### Community 20 - "PosePanel"
Cohesion: 0.04
Nodes (29): Any, Assign one or more attributes on an object, remembering the old values.…, SetAttributes, Record an edit the viewport's tool worked out., _NameOnlyDelegate, PosePanel, QStyledItemDelegate, QTreeWidgetItem (+21 more)

### Community 21 - "ShaderProgram"
Cohesion: 0.12
Nodes (9): OpenGL rendering layer: shader programs, textures and the scene renderer., ndarray, RuntimeError, Thin wrapper around an OpenGL shader program., Raised when a shader fails to compile or link., Upload a row-major numpy 4x4, transposing for GL's column-major., Compiles a vertex/fragment pair and caches its uniform locations. Uniform…, ShaderError (+1 more)

### Community 22 - "._commit_objects"
Cohesion: 0.07
Nodes (19): ObjectsEdit, Snapshot, A copy of ``obj``'s mesh on top of it, made active, as one undo step., Scale ``objects`` so each is the size of the active one, as one undo step. The…, The largest of ``obj``'s three extents as it stands in the world., Re-read how solid each part is drawn, without touching the geometry., An edit to the objects -- a move, a parenting, a removal -- as two snapshots.…, Where everything stands now; the start of a gesture keeps one. (+11 more)

### Community 23 - "test_planes_panel.py"
Cohesion: 0.07
Nodes (25): app(), _names(), panel(), fixture, The Planes panel, where the clay is told which armature to build on. Most of…, It is a reordering of the making, not a structural edit, so an armature derived…, The question in front of this list is what one more step of Detail would buy,…, A session saved with two wires and reopened with one has to come back as… (+17 more)

### Community 24 - "MeasurePanel"
Cohesion: 0.10
Nodes (11): MeasurePanel, _NameOnlyDelegate, QStyledItemDelegate, QTreeWidgetItem, Reflect the tool state without re-emitting the toggle., Rebuild the tree from the store, preserving the selected row., Commit a renamed or re-checked row, if anything actually changed., Run a row's edit once Qt has finished delivering the current signal. Committing… (+3 more)

### Community 25 - "Camera"
Cohesion: 0.05
Nodes (46): Camera, ndarray, Near/far planes fitted to the scene bounding sphere., The near and far planes this frame: the fitted ones, unless set by hand. A…, Ray through a pixel, as ``(origin, unit direction)``. ``x``/``y`` are Qt widget…, Rays through a batch of pixels, as ``(origins, unit directions)``, ``(N, 3)``…, Project a world point to ``(x, y, ndc_depth)`` in widget pixels., Project ``(N, 3)`` world points to ``(xs, ys, ndc_depths)`` in widget pixels. (+38 more)

### Community 26 - "test_skin.py"
Cohesion: 0.08
Nodes (32): _area(), build_bvh(), ndarray, A bounding-volume hierarchy over triangle boxes, built by the surface-area…, Half the surface area of boxes; nought for an empty (inverted) one., Build the tree over triangle boxes. Returns the triangle order, and per node…, build_scene(), ndarray (+24 more)

### Community 27 - "SectionPanel"
Cohesion: 0.17
Nodes (7): Cross-section tool (1.1.0), Turn the cut on or off, for the menu and the keyboard shortcut., Face the plane along the camera, so the cut squares up with the view., Only the settings this cut has a use for. A thickness is what a slab is; the…, Slices the model with a plane and shows the profile at the cut., Write one field; ``arms`` also switches the cut on. Moving the plane is a clear…, SectionPanel

### Community 28 - "ndarray"
Cohesion: 0.12
Nodes (24): _back_inside(), _balloon(), close_gaps(), dual_contour(), _flat_mesh(), ndarray, The surface where ``value`` changes sign, one vertex per lattice cell. Each…, Fill the slots the lumps leave between them, without taking clay away. The… (+16 more)

### Community 29 - "ControlsWindow"
Cohesion: 0.22
Nodes (6): ControlsWindow, QWidget, The window the controls reference is read in. It was a message box, which is…, A scrolled, searchable page of prose., Find the next occurrence, wrapping round the end., Open the controls reference. A message box was the wrong container for this: it…

### Community 30 - "DenoiseService"
Cohesion: 0.07
Nodes (34): DenoiseSettings, atrous(), ndarray, ``(h, w, 3)`` light in, smoothed light out. ``noise`` is the expected error of…, DenoiseRequest, DenoiserInfo, DenoiseService, gpu_name() (+26 more)

### Community 31 - "ShadingPanel"
Cohesion: 0.10
Nodes (10): Chooses the shading model and edits its light and surface parameters., Where on the body skin effects appear, and their relative strength., Pick an HDRI from disk and light with it., List the bundled HDRIs, and the one in use if it is from elsewhere., Put the light's numbers back in line with the settings, after a drag or an undo., Freeze the slices the way the camera faces now. The view direction is the one…, Show what this mode is actually lit and shaded by, and hide the rest. A matcap…, ShadingPanel (+2 more)

### Community 32 - "FilmRecorder"
Cohesion: 0.11
Nodes (15): QThread, FilmRecorder, Film, QObject, The film being recorded, or the last one finished., Whether a film is being made right now., The film already held for ``key``, if there is one., Stop any recording in flight and forget what it was making. The thread is asked… (+7 more)

### Community 33 - "FrameTarget"
Cohesion: 0.08
Nodes (20): bind_default(), FrameTarget, Offscreen render targets used by the high-quality, ghost and smoothing passes.…, Restore a framebuffer captured with :func:`current_framebuffer`., The whole frame, drawn offscreen so it can be smoothed on the way out. A colour…, Idle scheduling, asynchronous BVH and body-map preparation, shared skin tables…, Have the body map for ``source`` built off the thread, and take it when it…, Restart on any image change; never mix a moving preview into the sum. (+12 more)

### Community 34 - "test_plane_clusters.py"
Cohesion: 0.06
Nodes (58): angle_deg(), bent_plate(), cube(), lumpy(), ndarray, parametrize, quad(), Fitting planes to a model's surface rather than only to its normals. What… (+50 more)

### Community 35 - "WakeLock"
Cohesion: 0.17
Nodes (13): Holds sleep off while the window that owns it is the one in front. The class…, WakeLock, Broken, The wake lock: it must ask once, drop once, and never take the viewer down., A backend that writes down what it was asked to do., A platform that refuses, the way an old or locked-down one might., The viewer must open and close normally on a machine that says no., Recorder (+5 more)

### Community 36 - "integrator.py"
Cohesion: 0.11
Nodes (28): jit, camera_ray(), filter_offset(), Primary rays: the pixel filter, the lens, and the two projections. The pixel…, The ray through film position ``(x, y)`` in pixels, top-left origin., cap_normal(), The cut face's normal where a ray met it: the plane it entered through, toward…, CUDA path tracing with the same integrator and film sums as the CPU. Keep the… (+20 more)

### Community 37 - "lights.py"
Cohesion: 0.10
Nodes (33): disc_hit(), env_background(), _env_frame(), env_pdf(), env_radiance(), env_sample(), _env_world(), light_row() (+25 more)

### Community 38 - "Frame"
Cohesion: 0.07
Nodes (25): carried(), _push_frame(), Nothing: each row inside the copy is linked on its own., Read a drag's payload back, or ``None`` if it is not one of ours., CustomPanel, _detach(), QFormLayout, QWidget (+17 more)

### Community 39 - "film_export.py"
Cohesion: 0.08
Nodes (17): Enum, str, Quality, Turning a sequence of rendered frames into a file someone can play. A film of a…, What an artist should know before picking this one., How hard the encoder is asked to work at keeping the picture., H.264's constant-rate factor, where lower keeps more., MPEG-4's quantiser, 1 (best) to 31. (+9 more)

### Community 40 - "convex.py"
Cohesion: 0.10
Nodes (27): convex_hull(), DegenerateHullError, flat_mesh(), merged(), _outward(), _patch_samples(), ndarray, ValueError (+19 more)

### Community 41 - "mesh.py"
Cohesion: 0.04
Nodes (62): auto_smooth(), _corner_groups(), _face_cross(), _gathered(), _group_normals(), loose_parts(), ndarray, Triangle-mesh containers shared by the loader, the renderer and picking. (+54 more)

### Community 42 - "FrameBar"
Cohesion: 0.09
Nodes (13): FrameBar, framed(), QFormLayout, QPainter, QSize, QWidget, The mark beside a group's name: filled when open, a ring when shut. It is the…, The rows inside the frame. ``layout()`` is the frame's own, which stacks the… (+5 more)

### Community 43 - "ValueSlider"
Cohesion: 0.06
Nodes (14): _pull_slider(), _push_slider(), QSize, QWidget, Re-scale the bar, e.g. once a model's size is known., Put the bar at a value without telling anyone it moved., Grow the bar to take in a value from beyond its end., Set the value the way a hand on the control would. (+6 more)

### Community 44 - "Rig"
Cohesion: 0.05
Nodes (56): Model orientation (1.1.0), STL and glTF import (1.1.0), Units are adopted, never guessed, _accessor(), _buffers(), _first_skin(), GltfLoadError, load_gltf() (+48 more)

### Community 45 - "ExportVideoDialog"
Cohesion: 0.09
Nodes (14): even(), ExportVideoDialog, Film, Path, QDialog, QWidget, ``value`` rounded down to a multiple of four. Two would do for H.264, which…, Where an artist says how the film should be written out. Everything on the… (+6 more)

### Community 46 - "trace/skin.py"
Cohesion: 0.13
Nodes (31): body_fetch(), bump(), dome(), _fract32(), hash4(), marks(), Human Skin, as the path tracer shades it: a port of ``render/glsl/skin.glsl``.…, Trilinear, wrapping read of the relief volume at tile coordinates ``q``. (+23 more)

### Community 47 - "landmarks.py"
Cohesion: 0.14
Nodes (20): _Build, _build_arm(), _build_leg(), _build_torso(), _humanoid_bones(), _humanoid_landmarks(), _kept_laying(), _mid() (+12 more)

### Community 48 - "Agent Graph-First Instructions"
Cohesion: 0.50
Nodes (3): Query the graph before reading source, Run graphify update after modifying code, Copilot: graph-first repo questions

### Community 49 - "body_regions.py"
Cohesion: 0.14
Nodes (21): band_weights(), BodySource, bone_weights(), build_body_map(), looks_like_a_figure(), ndarray, Where on the body a point of the skin is, so that the skin can be marked as…, Whether the bones say enough about a body to place its skin by. (+13 more)

### Community 50 - "core/__init__.py"
Cohesion: 0.03
Nodes (80): High Quality shading mode (1.1.0), High Quality without ray tracing, The pedestal is ordinary geometry so it catches the shadow, BodyRegionSettings, Where the regions come from, and what each does to the skin effects., One region's multiplier for ``effect`` after another, in :data:`REGIONS` order., build_grid(), GridLines (+72 more)

### Community 51 - "test_matcap_preview.py"
Cohesion: 0.06
Nodes (47): QPoint, _angle(), The angle of ``point`` about ``centre``, anticlockwise with y upwards., app(), _drag(), gallery_settings(), _listed(), _matcap_file() (+39 more)

### Community 52 - "build_humanoid"
Cohesion: 0.12
Nodes (32): build_humanoid(), Turn placed landmarks into a figure's armature. Anything whose landmarks are…, _figure(), ndarray, The femoral head is in from the ASIS, below it and behind it, by shares of the…, A wire in two halves is not an armature anybody could bend., Place every landmark the run asks for; returns how many were asked., Every required humanoid landmark, both sides, scaled about the origin. (+24 more)

### Community 53 - "ArmaturePanel"
Cohesion: 0.04
Nodes (38): QTreeWidget, ArmaturePanel, QPushButton, QTreeWidgetItem, QWidget, Run a row's edit once Qt has finished delivering the current signal. Committing…, Arms the armature tool, lists its nodes and runs the guided presets., Add a group below the list rather than to the panel root. (+30 more)

### Community 54 - "paths.py"
Cohesion: 0.08
Nodes (33): available_environments(), available_matcaps(), _bundled_root(), cache_dir(), environment_dir(), image_path(), matcap_dir(), model_dir() (+25 more)

### Community 55 - "test_hotkeys.py"
Cohesion: 0.05
Nodes (36): Command, HotkeyMap, Any, Which keys do what, as the artist has decided rather than as it ships. A hotkey…, Whether the artist has moved this command off what it ships with., Which command has these keys, if any., Every command with keys on it, declared or not, as id -> keys., Put ``keys`` on a command, taking them off whatever had them. Returns the id of… (+28 more)

### Community 56 - "FilmExport"
Cohesion: 0.09
Nodes (16): Queue, _Encoder, FilmExport, frame_bytes(), QImage, QObject, An image's pixels, packed tight, whatever padding Qt left on its rows. Qt pads…, The encoding itself, living on a thread of its own. It takes frames off a short… (+8 more)

### Community 57 - "FormsPanel"
Cohesion: 0.04
Nodes (35): FormsPanel, QPushButton, QTreeWidgetItem, QWidget, A strip of buttons that one form row can show or hide as a unit., Arms the forms tool, runs the guided presets and lists what they built., Adopt the viewport's tool, which is where the guided run lives., Reflect the tool state without re-emitting the toggle. (+27 more)

### Community 58 - "PlanesPanel"
Cohesion: 0.08
Nodes (20): PlanesPanel, QListWidgetItem, Lay one length of wire earlier or later, as one undoable step., Put the design matrix back the way it reads a figure., Hold the settings a recording is built from still while it runs. A film is a…, Size the scrub slider to the film as it is recorded. The stages arrive one at a…, The line under the scrub handle: which stage, and of how many., Show what this way of working needs, and put the rest away. A setting that does… (+12 more)

### Community 59 - "pose_panel.py"
Cohesion: 0.09
Nodes (35): What to call the joint filling a humanoid slot: ``"knee.L"`` is ``"Knee L"``., role_name(), armature_from_skeleton(), build_humanoid_skeleton(), detail_joints(), humanoid_positions(), humanoid_roles(), looks_humanoid() (+27 more)

### Community 60 - "Progress"
Cohesion: 0.08
Nodes (22): Exception, CancelledError, Progress, What a long piece of work says about itself while it runs, and how it is…, Ask the work to stop at its next report., How far along, 0 to 1, or ``None`` when the work has not said., Whether the work has said how much there is to do., A window onto part of a parent's range; see :meth:`Progress.slice`. (+14 more)

### Community 61 - "PointEdit"
Cohesion: 0.08
Nodes (15): _clone_point(), CloneGesture, Link, _pull_point(), _Pulse, _push_point(), QObject, One timer for every copy in the window. (+7 more)

### Community 62 - "form_group"
Cohesion: 0.11
Nodes (10): _format_bytes(), Sets up and starts path-traced renders., What follows from the settings: the size in pixels, the memory, the notes., Look for the Neural Rendering engine again, as when its folder has changed., RenderPanel, collapsible_group(), form_group(), QFormLayout (+2 more)

### Community 63 - "test_forms.py"
Cohesion: 0.06
Nodes (70): The hull of the points with its faces bowed out; see :func:`rounded_hull`., _across(), blend_rings(), build_head(), build_pelvis(), build_ribcage(), fit_plane(), _head_frame() (+62 more)

### Community 64 - "application.py"
Cohesion: 0.13
Nodes (18): ArgumentParser, QSplashScreen, _apply_startup_arguments(), build_parser(), _create_splash(), _fitted_title_font(), main(), Namespace (+10 more)

### Community 65 - "render_frame.py"
Cohesion: 0.11
Nodes (28): Rect, OutputSettings, How large the picture is and how it is saved., clamp_size(), frame_rect(), framed_camera(), memory_estimate(), output_size() (+20 more)

### Community 66 - "EnvironmentMap"
Cohesion: 0.11
Nodes (22): EnvironmentMap, An HDRI read and made ready for the renderer. Built off the thread., What the radiance is multiplied by so that :attr:`peak` comes out at one. One…, A turn about the vertical axis, as a 3x3 matrix., rotation_y(), environment_matrix(), light_rig(), LightRig (+14 more)

### Community 67 - "PrimaryForm"
Cohesion: 0.04
Nodes (84): FormLandmarkRef, PlacedLandmark, One anatomical point the artist put on the model during a guided run., build_form(), built_count(), form_mesh(), form_spec(), FormSettings (+76 more)

### Community 68 - "Preview"
Cohesion: 0.07
Nodes (28): API, ComPtr, DXGI_FORMAT, HRESULT, ID3D11Device, ID3D11DeviceContext, NVSDK_NGX_Handle, NVSDK_NGX_Parameter (+20 more)

### Community 69 - "test_objects.py"
Cohesion: 0.11
Nodes (36): Write a mesh out; only OBJ is written, whatever the suffix asked for., save_mesh(), Where an object stands relative to its parent: an affine placement. Held as the…, Transform, Moving, turning and scaling an object by taking hold of it in the view. One…, app(), _key(), _mouse() (+28 more)

### Community 70 - "_Target"
Cohesion: 0.07
Nodes (15): AccumTarget, ColorTarget, DepthTarget, GeometryTarget, A depth-only framebuffer, sampled afterwards as a texture., ``clamp_to_lit`` makes everything outside the map read as unshadowed., A single-channel colour framebuffer, used for the occlusion buffers., Depth plus view-space normals: the inputs the occlusion pass reads. Storing the… (+7 more)

### Community 71 - "test_plane_solids.py"
Cohesion: 0.03
Nodes (150): plane_regions(), Break the surface into patches and merge them back into planes., A stand-in for ``mesh`` blocked in out of ``planes``, worked from one side. The…, sculpt_mesh(), film_of(), parametrize, Scrubbing through the making of a form, rather than only arriving at it. The…, A cut takes material away, so no stage of a carving is larger than the one… (+142 more)

### Community 72 - "ObjectTool"
Cohesion: 0.12
Nodes (14): _axis_param(), Gizmo, _Grip, ObjectTool, ndarray, The three directions the arms run along, in world space. A move and a turn are…, Where the gizmo for an object at ``world`` falls on screen, or ``None`` if…, Which handle a screen point is over: ``"centre"``, ``"x"``, ``"y"``, ``"z"`` or… (+6 more)

### Community 73 - "PathTraceSettings"
Cohesion: 0.06
Nodes (36): _copy(), PathTraceSettings, Keep loaded settings finite and inside what the panel and the tracer allow., A deep copy of nested dataclasses, cheap enough for every render., _resolve(), jitter(), Halton (2, 3) offsets in input pixel units for one-sample frames., default_threads() (+28 more)

### Community 74 - "test_armature.py"
Cohesion: 0.07
Nodes (53): ArmatureSettings, How the armature is drawn, and how new nodes are placed., The nodes and bones an armature's landmarks now imply. A node's name and…, rebuild(), _at(), _derived(), The armature graph, the humanoid landmarks and the joints they infer., Every plane through a straight line is as good as every other. (+45 more)

### Community 75 - "test_skin_gl.py"
Cohesion: 0.14
Nodes (22): Draw one frame, then hand a neutral GL state back to the caller.…, _closed_patch(), gl_context(), _patch(), fixture, Real GL tests; skipped only when the test host cannot create a GL context., Nearest hits and shadow rays through a deep tree, pixel by pixel, against numpy., The tile wraps: the slope read just past the edge equals the one at the start. (+14 more)

### Community 76 - "load_matcap_pixels"
Cohesion: 0.15
Nodes (23): Color, Charcoal matcap, Terracotta clay matcap, Jade matcap, Steel matcap, Studio white matcap, Wax skin matcap, load_matcap_pixels() (+15 more)

### Community 77 - "test_custom_panels.py"
Cohesion: 0.06
Nodes (27): QMimeData, inside_caption(), The caption written inside ``widget``, or ``""`` if it has none., app(), custom(), _drop_on(), fixture, Panels the artist builds, and putting them back next time. A hand-built panel… (+19 more)

### Community 78 - "SectionSettings"
Cohesion: 0.08
Nodes (29): Enum, ndarray, str, Cutting the model open with planes. A section is described by one plane -- an…, Unit plane normal, honouring the flip toggle., The half-spaces the current mode cuts with; empty when disabled., Line segments where ``plane`` cuts ``mesh``, shape ``(n, 2, 3)``. Every…, The direction the section plane faces. (+21 more)

### Community 79 - "core/preferences.py"
Cohesion: 0.12
Nodes (18): _as_kind_of(), equal(), _fill(), FolderPreferences, InterfacePreferences, NavigationPreferences, Any, What the artist prefers, as distinct from what the document says. There are two… (+10 more)

### Community 80 - "core/environment.py"
Cohesion: 0.13
Nodes (29): direction_to_uv(), downsized(), EnvironmentLoadError, _exr_rgb(), _halve(), irradiance_sh(), load_environment(), ndarray (+21 more)

### Community 81 - "NavigationController"
Cohesion: 0.09
Nodes (14): DragMode, NavigationController, Enum, ndarray, Mouse-gesture to camera-motion mapping. Orbiting pivots on the point where the…, Orbit in whole increments of ``step`` degrees from the drag's start., Zoom by wheel notches, keeping the point under the cursor fixed. ``anchor`` is…, Degrees of yaw per pixel, signed by whether the drag is inverted. (+6 more)

### Community 82 - "caption.py"
Cohesion: 0.13
Nodes (26): can_carry(), caption_inside(), _caption_width(), _editor_of(), _fit(), _ink(), _inset_for(), _margin_neighbours() (+18 more)

### Community 83 - "ArmatureNode"
Cohesion: 0.10
Nodes (22): ArmatureNode, One joint of the wire: where it is, and how thick the form is there., ndarray, Drop a new node into the middle of a bone, taking its thickness from the ends., What the armature becomes when a picked point is dropped into it. Returns the…, Mirror what is missing, then rebuild the figure from the whole set. The…, _chain(), A straight run of nodes one unit apart along +X. (+14 more)

### Community 84 - "test_forms_panel.py"
Cohesion: 0.11
Nodes (30): app(), _click(), panel(), _pending(), _pick(), _place_all(), fixture, The Forms panel: the guided run it drives, and the document it writes. The… (+22 more)

### Community 85 - "ProgressCard"
Cohesion: 0.13
Nodes (9): _outcome(), ProgressCard, QPainter, QWidget, One task: its name, its message, its bar, and a cross to stop it. Painted by…, The word a finished card ends on., The cards for the window's tasks, floated over the bottom of the viewport. Told…, TaskBanner (+1 more)

### Community 86 - "GifWriter"
Cohesion: 0.16
Nodes (11): GifWriter, Path, An animated GIF, written a frame at a time. Frames are handed in as ``(height,…, Finish the file. A GIF with no frames in it is still a valid GIF., Give up, leaving no half-written file behind., frames(), ndarray, A little film: a bar that grows, over a vertical gradient. (+3 more)

### Community 87 - "ViewportRenderPreview"
Cohesion: 0.12
Nodes (12): quantize_region(), Display values to 8-bit RGBA, rounding to nearest., ndarray, QImage, QObject, Hold the preview still while a render runs, and pick it up again after., The picture to draw over a ``width`` by ``height`` view, or ``None`` for the GL…, The best picture there is: enhanced, denoised, or as it is. (+4 more)

### Community 88 - "MatcapPanel"
Cohesion: 0.10
Nodes (22): added_matcaps(), forget_matcap(), MatcapPanel, Path, QIcon, Matcap selection and colour grading. The grading is done on the matcap itself:…, The matcaps added from outside the folder that are still on disk, newest first.…, Keep ``path`` in the gallery from now on. (+14 more)

### Community 89 - "plane_volume.py"
Cohesion: 0.13
Nodes (21): _axes(), Bed, block_bounds(), coarse_bounds(), encloses(), lattice(), lay_bed(), nearest_surface() (+13 more)

### Community 90 - "watch_keys"
Cohesion: 0.19
Nodes (11): can_take_key(), is_hotkey_click(), KeyGesture, QObject, QWidget, The gesture that puts a key on a control: Ctrl/Cmd, Alt and a click. It sits…, Whether a mouse press is the assignment gesture rather than a click., Whether a widget is the kind a key can sensibly be put on. A button or a switch… (+3 more)

### Community 91 - "session.py"
Cohesion: 0.10
Nodes (23): Named camera positions the artist can jump between while sculpting., _coerce(), decode(), encode(), Any, T, Tolerant conversion between dataclasses and plain JSON structures. Sessions…, Convert dataclasses, enums, tuples and numpy arrays to JSON types. (+15 more)

### Community 92 - "RenderWindow"
Cohesion: 0.06
Nodes (39): _aces(), develop(), develop_image(), develop_region(), _encode(), linear_to_display(), _neutral(), ndarray (+31 more)

### Community 93 - "test_elements.py"
Cohesion: 0.07
Nodes (23): parametrize, Copies of controls: what they drive, and what keeps them honest. The contract a…, The original changed without saying so; the copy catches up anyway., A panel taken apart underneath a copy must not take the window with it., Controls that cannot be used take the room of controls that can., Folding is not a lock: switching it on again restores what was there., A matcap has no light to aim, so the Light group goes -- and its space. The…, Run the refresh the shared timer would have run. (+15 more)

### Community 94 - "PlaneSettings"
Cohesion: 0.04
Nodes (57): film_key(), What a film depends on. Everything that changes the shape of any stage, and…, Holds the working state between one turn of the sliders and the next.…, The fit these settings ask for, refitting only if it has gone stale. The fit is…, The stand-in these settings ask for, or ``None`` for the model itself., SculptCache, _along(), lattice_fineness() (+49 more)

### Community 95 - "RenderController"
Cohesion: 0.06
Nodes (34): exposure_scale(), Film, ndarray, The picture and its guides, as a film holds them., request_from_film(), available(), The CPU and CUDA path tracer: numpy and numba, never Qt and never OpenGL.…, Whether the path tracer can run here (numba loads). (+26 more)

### Community 96 - "ReflowLayout"
Cohesion: 0.14
Nodes (9): Orientations, QLayout, QLayoutItem, QRect, Put the items where the packing said, sharing out any room left. A panel is…, Whether an item asked to be given more height than it needs., Lays its items out in as many equal columns as the width allows., ReflowLayout (+1 more)

### Community 97 - "skin_detail.py"
Cohesion: 0.17
Nodes (20): burley_marginal(), burley_profile(), cellular(), diffusion_lut(), _fade(), fbm(), ndarray, Procedural skin micro-relief and the pre-integrated diffusion table. Reference… (+12 more)

### Community 98 - "windows"
Cohesion: 0.12
Nodes (16): app(), model(), fixture, One triangle, which is a mesh as far as any of this is concerned., Windows that clean up after themselves, and a settings file that does., A session is not the only thing worth carrying on from., Otherwise the marks from one piece of work arrive on top of another., One offscreen Qt application for the run; see test_film_recorder. (+8 more)

### Community 99 - "FormStore"
Cohesion: 0.18
Nodes (4): FormStore, An ordered, named collection of forms, like the other stores., A name for a new form of this recipe, numbered past any it already has. A form…, test_a_form_store_names_forms_past_the_ones_it_has()

### Community 100 - "clone.py"
Cohesion: 0.03
Nodes (101): QAbstractButton, QSlider, QSpinBox, _begin(), can_clone(), clone(), _clone_button(), _clone_check() (+93 more)

### Community 101 - "jit.py"
Cohesion: 0.19
Nodes (11): _pass(), The built-in denoiser: an edge-avoiding a-trous wavelet filter (Dammertz et al.…, available(), _install_frozen_locator(), kernel(), numba, and how the tracer's kernels are compiled. Every kernel in…, Whether the path tracer can run here., Why it cannot, in words for the Render panel, or ``None`` when it can. (+3 more)

### Community 102 - "Path"
Cohesion: 0.12
Nodes (12): A flat-shaded mesh, every triangle with its own three corners. Corners are not…, Path, Pick up whatever was last being worked on, if that was asked for. A session…, Write down the session just saved or loaded, for the next start., Write down the model just opened, for when there is no session. This also…, Load a model, reporting failures without tearing down the window. In the…, Read a model file off the window, then hand it to ``adopt`` here., Ask whether a rig that arrived with the model should be read as a figure. Only… (+4 more)

### Community 103 - "test_body_regions.py"
Cohesion: 0.19
Nodes (15): The bones a skeleton's humanoid roles describe, as ``(count, 7)`` rows. Each…, role_bones(), What the skin shader's body map is worked out from, or ``None`` for no map. The…, _column(), _figure_bones(), ndarray, Where on the body the skin is: bones, height bands, the map, and the settings., A thin column standing from the ground to ``height``. (+7 more)

### Community 104 - ".mouseReleaseEvent"
Cohesion: 0.09
Nodes (11): Record the finished drag as a single undo step., Record the turn as one undo step., Alt forces the camera gesture, whichever tool is armed., Record the finished drag as one step, or read a press as a selection., Track whatever the cursor is over, so the overlay can respond., Track the node and bone under the cursor; True when anything changed., Make the object under the cursor the active one., Record the finished pull as one step, or read a press as a selection. (+3 more)

### Community 105 - "test_environment.py"
Cohesion: 0.16
Nodes (20): Unit directions for panorama coordinates, ``u`` across and ``v`` down, both 0…, uv_to_direction(), gl_context(), _panorama(), fixture, ndarray, parametrize, HDRIs: reading them, what is made of them, the light rig, and lighting with… (+12 more)

### Community 106 - "test_spatial.py"
Cohesion: 0.26
Nodes (11): _grid(), The picking accelerator: it must be fast without changing any answer., A bumpy height field, so rays hit different triangles at different depths., The pruned candidate set must never miss the true intersection., Every parent must enclose its children, or a ray could slip past a leaf., test_a_batch_of_rays_gets_the_same_candidates_as_one_at_a_time(), test_a_ray_that_misses_the_model_is_pruned_away(), test_every_triangle_lands_in_exactly_one_leaf() (+3 more)

### Community 107 - "skeleton.py"
Cohesion: 0.12
Nodes (9): Buried, What becomes of the part of the armature the model is standing in front of. An…, Enum, A hierarchy of joints, the pose it is in, and the skin that moves with it.…, How auto-skinning decides the weights; see :mod:`refview.core.autoskin`., An ordered collection of skeletons, like the other document stores., The skeleton the model follows: the first one bound to its rig., SkeletonStore (+1 more)

### Community 108 - "test_tasks.py"
Cohesion: 0.15
Nodes (18): BodyMap, Region weights over the scene, as two RGBA volumes the shader samples by…, app(), fixture, Work run off the window, and the cards that show it running., Turn the event loop until ``until()`` says so, or give up., runner(), _spin() (+10 more)

### Community 109 - "materials.py"
Cohesion: 0.14
Nodes (25): ggx_d(), ggx_eval(), ggx_sample(), material_alpha(), principled_eval(), _principled_parts(), principled_sample(), Surface scattering: the GGX microfacet lobe, Lambert, and the principled blend… (+17 more)

### Community 110 - "DockTitle"
Cohesion: 0.09
Nodes (13): QToolButton, DockTitle, make_switch(), QCheckBox, QSize, QWidget, Put a show/hide switch at the left of the bar and return it., A square that is on or off, and is clickable all over. A check box decides… (+5 more)

### Community 111 - "test_reflow.py"
Cohesion: 0.18
Nodes (17): _block(), _panel(), QLabel, The layout that decides how many columns a panel is. A panel does not know…, A tree or a gallery is worth as much of the dock as is going spare., What the columns are for: the same groups, in less height., The scroll area sizes the panel from this, so it has to be the truth., A column of plain groups sits at the top of a tall panel. (+9 more)

### Community 112 - ".source_mesh"
Cohesion: 0.29
Nodes (5): setter, The active object turned and centred but not posed or placed., The active object exactly as its file stored it., Set the active object's file mesh; its rest mesh is turned from it as at a load., The active object, made on the spot when a mesh is handed to an empty scene.

### Community 113 - "Task"
Cohesion: 0.09
Nodes (17): Any, BaseException, QObject, T, Ask the work to stop. It stops at its next report, not before., Mark the task over. The runner does this; a begun task's driver does., The function itself, living on the worker thread., Runs work off the GUI thread and keeps the window told. :attr:`started` and… (+9 more)

### Community 114 - "History"
Cohesion: 0.13
Nodes (7): Camera motion is deliberately not undoable, Command, History, One reversible change, named for the undo menu., A bounded undo/redo stack., Record ``command``, applying it first unless it already ran. Interactive…, test_undo_and_redo_on_an_empty_stack_are_safe()

### Community 115 - "BookmarkStore"
Cohesion: 0.10
Nodes (11): BookmarkStore, CameraBookmark, A camera pose stored under a name., An ordered list of :class:`CameraBookmark` with cycling support., Index of the most recently recalled bookmark, or ``-1``., Mark a bookmark as the one cycling continues from., Return the pose at ``index`` and remember it as the current one., Step forwards or backwards through the list, wrapping around. (+3 more)

### Community 116 - "test_open_files.py"
Cohesion: 0.18
Nodes (9): app(), opened(), fixture, Files arriving from outside: the command line, a drop, or the desktop's "Open…, One offscreen Qt application for the run; see test_film_recorder., What the window was asked to open, by kind, without loading anything., Finder sends the launching file as an event, which can land before the window., test_a_file_the_desktop_hands_over_early_waits_for_the_window() (+1 more)

### Community 117 - "sampler.py"
Cohesion: 0.14
Nodes (23): bounce_set(), _direction_numbers(), hash32(), hash_combine(), hash_float(), _laine_karras(), nested_uniform_scramble(), pixel_seed() (+15 more)

### Community 118 - ".paintGL"
Cohesion: 0.17
Nodes (5): Use the same cached visibility test for bones and all point markers., Which part wears the line this frame, and how solid it is, or ``None``. Also…, Hand the renderer the depth grid, or take it away, before a frame., Whether a gesture in the view is moving something right now. What holds the…, The render's size in pixels, as the Render panel sets it for this view.

### Community 119 - "neural.py"
Cohesion: 0.10
Nodes (31): NeuralSettings, NVIDIA DLSS 5 Neural Rendering, run on the developed picture after denoising.…, _box_blur(), check_size(), composite(), data_dir(), feather(), masked() (+23 more)

### Community 120 - "ViewportOverlay"
Cohesion: 0.08
Nodes (33): QPointF, project_visible(), project_visible_many(), Handle, ndarray, QColor, QFont, QPainter (+25 more)

### Community 121 - "test_camera.py"
Cohesion: 0.10
Nodes (11): _distance_or_none(), A clipping distance as a file wrote it, or ``None`` for one left to the fit., camera(), fixture, parametrize, Camera behaviour: framing, projection round trips and the navigation gestures., A drag applies many small steps, and the pivot barely moves on screen. It is…, test_clip_planes_set_by_hand_override_the_fit_within_reason() (+3 more)

### Community 122 - "ArmatureStore"
Cohesion: 0.18
Nodes (4): ArmatureStore, An ordered, named collection of armatures, usually holding one. Deliberately…, The live list; the undo commands operate on it directly., Append an empty armature, auto-naming it when no name is supplied.

### Community 123 - "RenderSettings"
Cohesion: 0.05
Nodes (56): BucketOrder, ClaySettings, ColorSettings, DenoiserBackend, DenoiserDevice, DenoiserQuality, FilmSettings, LensSettings (+48 more)

### Community 124 - "compute_vertex_normals"
Cohesion: 0.04
Nodes (71): Shift-snapped orbiting (1.1.0), Pedestal (1.1.0), Every panel scrolls, Semantic versioning policy, Session format version 4, STL corner welding, compute_vertex_normals(), load_mesh() (+63 more)

### Community 125 - "test_trace_neural.py"
Cohesion: 0.10
Nodes (28): NeuralBridge, The engine, loaded once, and the calls into it. ``library`` stands in for the…, Neuroframe Engine (model 1.4.0)", from what the engine calls itself., Look for the engine in ``folder`` (from the preferences), or only where it…, set_engine_dir(), test_the_controller_enhances_after_denoising(), test_the_rendered_viewport_shows_the_enhanced_picture(), FakeEngine (+20 more)

### Community 126 - "forms.py"
Cohesion: 0.06
Nodes (45): One convex piece of a form: its hull vertices and outward-wound faces., The longest side of the box the solid sits in., Whether a point lies inside, or within ``slack`` of the surface., Solid, build_freeform(), _centre(), form_landmark_title(), FormFill (+37 more)

### Community 127 - "Cuda"
Cohesion: 0.11
Nodes (11): Make the CUDA primary context of device ``ordinal`` one the engine accepts. The…, share_cuda_context(), Cuda, CudaError, RuntimeError, The CUDA driver, as much of it as moving a picture to the GPU and back needs.…, The driver, and the primary context of one device., _Export (+3 more)

### Community 128 - "._upload_sculpt"
Cohesion: 0.12
Nodes (7): The armature the clay is to be built on, if one was chosen. Read here rather…, Rebuild the planar stand-in and hand it to the renderer. Cutting a form into…, Cut the stand-in on a thread; see :meth:`_upload_sculpt`., Show the recording as a task, its bar the stages landed so far., The cross on the recording's card: the film is dropped, the switch too., A stage landed: show it if it is the one being looked at., Draw whichever stage of ``film`` the scrub handle is on.

### Community 129 - "._sync_scene"
Cohesion: 0.09
Nodes (10): Cut the mesh with each section plane and expand the result to strokes., The wire changed: redraw it, and re-cut anything built on it. Not mid-drag,…, A skeleton changed: redraw it, and let the skin's body map follow its bones., What the renderer draws: each object as it stands, AutoSmoothed if asked., ``mesh`` shaded by the object's smoothing groups, found once and kept. The…, The whole scene as one mesh, as the planes and the skin tracer read it. The…, Tell the renderer what the skin's body map is made from now., Hand the renderer a re-posed model and nothing else. For the frames of a pose… (+2 more)

### Community 130 - "clay_lumps"
Cohesion: 0.14
Nodes (20): _box_facings(), clay_lumps(), clay_pieces(), fit_piece(), _frame(), grow_piece(), join_pieces(), piece_bounds() (+12 more)

### Community 131 - "AnnotationSettings"
Cohesion: 0.13
Nodes (12): AnnotateMode, AnnotationSettings, Enum, str, The annotate tool's brush, shared by every stroke it lays down., An empty stroke carrying the current brush., What the annotate tool does with a drag. The first three describe the shape a…, Add one freehand point, unless the cursor has barely moved. (+4 more)

### Community 132 - "ExportLook"
Cohesion: 0.08
Nodes (21): One moment in the making of a form. :attr:`solids` is how many blocks or lumps…, What to call this stage in the panel, under the scrub handle., Stage, ExportLook, What the frames are to look like, as against what they are of. Laid over the…, Which of the things drawn over the model belong in the frames., ``base`` with this export's choices laid over it., The line burned into the corner of the frame for ``stage``. Counted off the… (+13 more)

### Community 133 - "main_window.py"
Cohesion: 0.04
Nodes (67): Freehand annotations painted onto the model surface. A stroke is a polyline of…, AddItem, Command, The handful of undoable edits the whole application is built from.…, Append an item to a document list., Delete the item at ``index``, putting it back in place on undo., RemoveItem, Undo/redo stack. Every document edit is expressed as a :class:`Command` that… (+59 more)

### Community 134 - "MeshBuffers"
Cohesion: 0.12
Nodes (10): current_framebuffer(), The framebuffer object bound right now -- Qt's, in a widget., _ghost_depth_range(), MeshBuffers, Vertex/index buffers for one mesh, bound through a single VAO., Forget the contents without releasing the buffer objects., Where the form starts along the view, and how deep it is. The ghost weighs a…, Replace the model: the whole scene as one mesh, and the objects it is made of.… (+2 more)

### Community 135 - "RegionSource"
Cohesion: 0.18
Nodes (8): _default_profiles(), Enum, str, How much of each skin effect one region gets, relative to its slider., Starting values for skin effects across a generic body., Where the region map comes from., RegionProfile, RegionSource

### Community 136 - "test_skeleton.py"
Cohesion: 0.09
Nodes (39): quat_from_axis_angle(), The model as ``skeleton`` poses it, or ``rest`` itself when it cannot. Linear…, skinned_mesh(), test_a_skinned_mesh_stands_still_at_rest_and_bends_at_the_elbow(), A ribbon along +X with two joints, the far half held by the second., _skinned_strip(), test_a_session_saved_beside_a_rigged_model_keeps_the_pose(), test_posing_the_bound_skeleton_re_skins_the_model_and_undo_puts_it_back() (+31 more)

### Community 137 - "UpdateChecker"
Cohesion: 0.22
Nodes (7): QRunnable, _CheckTask, QObject, Runs :func:`check_for_update` off the UI thread and reports back., Begin a check, unless one is already in flight., Announce the outcome. Always called on the checker's own thread., UpdateChecker

### Community 138 - "RenderJob"
Cohesion: 0.05
Nodes (29): Film, ndarray, Linear radiance and coverage per pixel, ``(h, w, 4)`` float32, premultiplied., How much of each pixel the model covers, 0 to 1: the alpha without the…, World-space normals of the first surface, unit length where there is one., Distance of the first surface along the view, 0 where there is none., CudaRenderer, Reuse the scene cache's unchanged mesh and environment on camera moves. (+21 more)

### Community 139 - "SurfacePicker"
Cohesion: 0.04
Nodes (50): BoneRef, LandmarkRef, ArmatureTool, _project(), Handle, Where a click at ``(x, y)`` would put a node. With free placement the node…, Where a grabbed node should move to. Free placement -- and a drag that wanders…, The thickness a resize drag is asking for: the cursor's reach, in world units. (+42 more)

### Community 140 - "VideoError"
Cohesion: 0.11
Nodes (15): _FFmpegWriter, _no_window(), ndarray, RuntimeError, An export that could not be written, said in words for the artist., Keep a console window from flashing up on Windows for each ffmpeg call., What an export needs of whatever is doing the encoding., Offered the last frame before the first is written, if it helps. (+7 more)

### Community 141 - "abi.py"
Cohesion: 0.18
Nodes (9): FunctionTable, OptixDenoiserGuideLayer, OptixDenoiserLayer, OptixDenoiserOptions, OptixDenoiserParams, OptixDenoiserSizes, OptixDeviceContextOptions, OptixImage2D (+1 more)

### Community 142 - "vec.py"
Cohesion: 0.12
Nodes (9): ndarray, The parameter row and the region multipliers for…, skin_parameters(), linear3(), Three-vectors as tuples of floats, for the kernels. numba keeps a tuple of…, ``v`` mirrored about ``n``, both pointing away from the surface., reflect(), srgb_to_linear() (+1 more)

### Community 143 - "MatcapPreview"
Cohesion: 0.06
Nodes (27): _clone_preview(), MatcapPreview, _pull_preview(), _push_preview(), ndarray, Path, QImage, QMenu (+19 more)

### Community 144 - "._picker"
Cohesion: 0.08
Nodes (14): ndarray, Rub out the stroke points under the eraser, live., Turn the lights by how far the drag has come: across about the vertical, up in…, Take hold of a node, to move it, resize it, or just to select it. This works…, Apply the drag live, so the artist sees the wire bend as they pull it., Take hold of a landmark, to move it or just to say which one it is., Apply the drag live, so the figure re-forms under the cursor., Orbit increment while Shift is held, or 0 for a free orbit. (+6 more)

### Community 145 - "._carrying_a_copy"
Cohesion: 0.11
Nodes (10): opens_as(), Apply a matcap image, reporting unreadable files to the user., Whether the drag is a copy being moved out of a hand-built panel., Whether this drag is a copied control being let go over the model. Dragging a…, Whether a point in the window's own coordinates is on the model., Take a copied control out of whichever hand-built panel holds it., Open a file by what it is: a model, a session, a matcap or an HDRI. The one…, What a file opens as, by its suffix: a model, a session, a matcap or an HDRI. (+2 more)

### Community 146 - "shader_files.py"
Cohesion: 0.19
Nodes (9): _expand(), load_glsl(), Reading the GLSL out of :file:`render/glsl`. Each program's source lives in a…, The source of ``name`` with its includes, constants and defines worked in., _read(), GLSL sources for the viewport, read from :file:`render/glsl`. A handful of…, Skin BRDF and bounded-depth light transport, shared by preview and refinement.…, The GLSL on disk: its includes and constants, and that every program is whole. (+1 more)

### Community 147 - "OverlayParts"
Cohesion: 0.07
Nodes (20): DepthDrag, draw_rail(), draw_text(), MarkerVisibility, Shared marker appearance, visibility, and constrained depth gestures., A grid across the depth axis, at the depth the point has reached. Returns…, One marker object for endpoints, nodes, landmarks and tool previews., Cache surface occlusion by view and position for every kind of marker. The… (+12 more)

### Community 148 - "MeasureTool"
Cohesion: 0.12
Nodes (10): MeasureTool, Handle, ndarray, The nearest grabbable endpoint under the cursor, if any. Only unlocked, visible…, Consume a picked point; returns a measurement on the second click., Length of the rubber band currently being dragged out, if any., Picks points and turns pairs of them into measurements. The tool stays armed…, Drop the half-finished measurement and the hover preview. (+2 more)

### Community 149 - "viewport.py"
Cohesion: 0.05
Nodes (39): Projection, Enum, str, Interactive camera model driving both perspective and orthographic views., Projection used by :class:`Camera`., Measurement, MeasurementSettings, MeasurementStore (+31 more)

### Community 150 - "record"
Cohesion: 0.11
Nodes (23): Work the form stage by stage, handing each one back as it is finished. A…, record(), block_field(), carve(), _corner_facings(), facings(), fitted_facings(), point_support() (+15 more)

### Community 151 - "RenderView"
Cohesion: 0.20
Nodes (4): QPainter, QRectF, The picture, over a checkerboard where it is transparent, zoomed and moved at…, RenderView

### Community 152 - "DataTexture"
Cohesion: 0.06
Nodes (20): EnvironmentTextures, The map, the sampling tables, and the uniforms that describe them., Put a map on the card, or take it off; cheap when it is the one already there., Fill the shader's table with a level, if it is not already in it., Replace the annotation geometry; pass an empty list to hide it., DataTexture, default_matcap_pixels(), MatcapLoadError (+12 more)

### Community 153 - "OrientationSettings"
Cohesion: 0.08
Nodes (29): OrientationSettings, Enum, str, Putting an imported model the right way up. Formats disagree about which axis…, Which axis of the file points up., A rigid turn from the file's axes to the viewer's Y-up world., Whether the model is used exactly as the file stored it., UpAxis (+21 more)

### Community 154 - "NeuralService"
Cohesion: 0.15
Nodes (11): NeuralInfo, NeuralService, Future, Whether Neural Rendering can run here, and on what., The one thread Neural Rendering runs on, and the engine it has loaded. One…, Find out, on the service thread, whether the engine is here. The future holds a…, What the last probe found, or ``None`` before one has finished., Enhance ``display``, ``(h, w, 4)`` display values, off the calling thread.… (+3 more)

### Community 155 - "test_slider.py"
Cohesion: 0.19
Nodes (16): app(), form(), _open(), fixture, QLineEdit, The text box a slider puts up to have a number typed in. Double-clicking a…, One offscreen Qt application for the run; see test_film_recorder., A slider, a box that takes focus, and a patch that takes none. (+8 more)

### Community 156 - "theme.py"
Cohesion: 0.13
Nodes (14): css(), A colour as a style sheet function, for the parts Qt draws., QObject, Making the whole of a switch the part you can press. The theme turns every…, Turns a press anywhere on a switch into a click on it., WholeFaceToggles, apply_dark_theme(), QApplication (+6 more)

### Community 157 - "geometry.py"
Cohesion: 0.10
Nodes (32): _accept(), any_rays(), cast_rays(), clipped(), intersect(), new_stacks(), occluded(), offset_origin() (+24 more)

### Community 158 - ".stage_images"
Cohesion: 0.21
Nodes (7): QOpenGLFramebufferObject, QImage, Draw the scene into ``surface`` and read it back as an image., Lay the overlay -- and the caption, if it was asked for -- on a frame. Painted…, One stage, rendered as it would be exported. For the preview., Render each of ``stages`` offscreen, at the size and look asked for. A…, An offscreen target the frames are drawn into, made once per export.…

### Community 159 - "AnnotateTool"
Cohesion: 0.19
Nodes (6): AnnotateTool, ndarray, Centre and world radius of the eraser, or ``None`` when off the model., Turns drags into strokes, and reports what the eraser is touching., Abandon the stroke in progress., End the drag and return the strokes it produced.

### Community 160 - "Workspace"
Cohesion: 0.05
Nodes (31): QDockWidget, QScrollArea, QTabBar, PanelDock, A dock that can go anywhere, with :class:`DockTitle` across the top., Wrap a panel so it scrolls when it is taller than the dock. The controls keep…, scrollable(), _number_in() (+23 more)

### Community 161 - "wakelock.py"
Cohesion: 0.16
Nodes (9): _Backend, _platform_backend(), Keeping the machine awake while the viewer is the window in front. An artist…, The freedesktop screensaver service, which hands back a cookie., The backend for this machine, or a do-nothing one if it cannot be had., A way of asking one platform to stay awake., Ask for sleep to be held off., Withdraw the request. (+1 more)

### Community 162 - "test_workspace_layout.py"
Cohesion: 0.24
Nodes (7): app(), _Plain, fixture, QMainWindow, A layout saved before a panel existed still tabs that panel in with the rest., test_a_new_panel_joins_the_tab_strip_of_an_old_layout(), _window()

### Community 163 - "engine_dir"
Cohesion: 0.13
Nodes (12): _complete(), engine_dir(), missing_reason(), Path, Why no engine was found, in words that say what to do., Load the engine and check it speaks this module's ABI; binds no GPU yet., Give the engine's calls their C types, refusing an engine that lacks one., Free the engine's features, keeping NGX itself loaded (never shut down). (+4 more)

### Community 164 - "Human Skin renderer"
Cohesion: 0.17
Nodes (11): Assigning body regions, Human Skin renderer, Keeping the preview responsive, Marks and body regions, Material and transport, Placing a spot, Scheduling, precision and compatibility, Surface (+3 more)

### Community 165 - "OpenRequests"
Cohesion: 0.15
Nodes (8): Application, OpenRequests, Path, QApplication, The Qt application, listening for the desktop's way of handing over a file., Files the desktop asked the viewer to open, kept until there is a window. On…, Open ``path`` in the window, or hold it until there is one., Name the window files go to, and hand over any that came early.

### Community 166 - "._apply"
Cohesion: 0.21
Nodes (6): Slot that writes one field of the light settings., Slot that writes one field of the surface settings., Slot that writes one field of the high-quality settings., Slot that writes one field of the pedestal settings., Slot that writes one field of the contour shading settings., Slot that writes one field of the grid settings.

### Community 167 - "Wires"
Cohesion: 0.15
Nodes (9): kept_off(), An armature, as the clay reads it: where each length of wire runs. The order…, Which lengths of wire take a lump, in the order they take one., How many lumps the wire itself asks for., What a cache has to compare to know the wire has not moved., Which points lie in the sleeve a length of wire declares round itself. The wire…, Which material lies under a length of wire that is to take no clay. Turning a…, Wires (+1 more)

### Community 168 - "._place_armature_node"
Cohesion: 0.33
Nodes (3): Which armature an edit lands in, counting a guided run as binding., Drop a node, or record the landmark a guided run is asking for., A click on a length of wire lengthens the chain rather than branching off it.…

### Community 169 - "Hit"
Cohesion: 0.16
Nodes (11): Hit, Snap a hit onto the nearest corner of its triangle, when close enough.…, A point where a ray met the mesh surface., snap_to_vertex(), ndarray, Closest surface intersection under the cursor, or ``None``., Surface point under the cursor, optionally snapped to a vertex., Point on the camera-facing plane through ``anchor``. This is where free-… (+3 more)

### Community 170 - ".__init__"
Cohesion: 0.17
Nodes (5): Push the preferences that this window's own parts hold a copy of. The store has…, Put the docks and the hand-built panels back where they were. Unless the artist…, Give each panel a dock of its own, tabbed together on the right. Each panel can…, Single-key shortcuts, scoped so they never eat text input. They only fire while…, Say which panel buttons are the same thing as a menu entry. The button that…

### Community 171 - "test_trace_bvh.py"
Cohesion: 0.33
Nodes (12): _cast(), _geometry(), The path tracer's tree and rays, against brute force., _rays(), _soup(), _sphere_geometry(), test_a_ghost_is_hit_as_often_as_it_is_solid(), test_nearest_hit_matches_brute_force_on_a_soup() (+4 more)

### Community 172 - "Path tracer"
Cohesion: 0.08
Nodes (22): 1. Before you start, 2. Render on the GPU (CUDA), 3. DLSS Super Resolution (smoother preview), 4. DLSS 5 Neural Rendering, GPU rendering, DLSS and Neural Rendering on Windows, Running from source, Troubleshooting, Colour (+14 more)

### Community 173 - "spatial.py"
Cohesion: 0.19
Nodes (11): _morton_order(), ndarray, Spatial index that keeps picking fast on large meshes. Every click, every hover…, Box the leaves up, coarsest level first and the leaves themselves last., Indices that sort ``points`` along a Morton (Z-order) curve. Neighbours on the…, Interleave each 10-bit value with two zero bits, ready to be shifted., Build the index from expanded triangle corners, shape ``(T, 3, 3)``., Triangle indices worth intersecting for this ray, possibly empty. (+3 more)

### Community 174 - ".__init__"
Cohesion: 0.12
Nodes (8): BakeEdit, Command, QObject, Dressing an object in a skin made for a skeleton, or taking it off. One step…, Writing an object's turn and scale into its mesh -- Reset XForm -- or undoing…, Put ``rig`` on the object's file mesh, or take the one it wears off., _RenameObject, SkinEdit

### Community 175 - "_shifts"
Cohesion: 0.20
Nodes (10): block_labels(), blocks(), outside_points(), Where the model stops: the corners just outside ``room``. ``(n, 3)``. Only the…, The pair of slices that read a lattice ``span`` cells over along ``axis``., Which block each corner of the coarse lattice belongs to, spread outwards., Cut the model into nearly convex blocks. ``(coarse labels, stride, count)``.…, Hand a block's number to the corners just outside it. The blocks are cut on a… (+2 more)

### Community 176 - "raycast_mesh"
Cohesion: 0.17
Nodes (18): _cross(), intersects_bounds(), ndarray, Ray/mesh intersection used by the measuring and annotating tools. The test…, Row-wise cross product, without :func:`numpy.cross`'s axis shuffling., Slab test against an axis-aligned box; tolerant of axis-parallel rays., Return the closest front- or back-facing hit along the ray, or ``None``., The closest hit along each of a batch of rays, ``None`` where one misses. One… (+10 more)

### Community 177 - "MatcapSettings"
Cohesion: 0.29
Nodes (10): MatcapSettings, Post-processing applied to the sampled matcap texel., grade(), Draw the matcap onto a sphere of ``size`` pixels, graded. Returns ``(size,…, Apply the matcap grading to float RGB in 0-1, as the shader does. A…, sample(), The shader floors it at 0.01; a preview that raised here would crash., test_a_gamma_of_nothing_does_not_divide_by_nothing() (+2 more)

### Community 178 - "._start_update_check"
Cohesion: 0.31
Nodes (4): Ask GitHub for the newest release in the background. The startup check is…, QWidget, show_failure_dialog(), show_up_to_date_dialog()

### Community 179 - "write_exr"
Cohesion: 0.31
Nodes (8): ndarray, Path, Writing a render as OpenEXR: the light as it is, and its passes as layers. An…, Write ``layers`` -- ``"RGBA"`` first, then passes by name -- to ``path``.…, Every channel of an EXR by name, as the file groups them; for tests., read_exr_channels(), write_exr(), test_exr_layers_round_trip()

### Community 180 - "Reflow"
Cohesion: 0.30
Nodes (4): QWidget, A widget laid out by :class:`ReflowLayout`, sized to fit its columns. A scroll…, Add a widget at a position, rather than only at the end., Reflow

### Community 181 - "VideoSettings"
Cohesion: 0.08
Nodes (27): _encode_arguments(), _encoders(), ffmpeg_path(), open_writer(), Path, How long the film runs and what it is written as. Everything here is about time…, One stage's hold, in whole milliseconds. The encoders are driven off this…, How many input frames the stage at ``index`` of ``count`` takes. One, except… (+19 more)

### Community 182 - "prepare_environment"
Cohesion: 0.36
Nodes (8): dominant_light(), evaluate_sh(), prepare_environment(), Irradiance at unit ``directions`` from :func:`irradiance_sh` coefficients., The direction and colour of the one distant light that best explains band one.…, Everything :class:`EnvironmentMap` holds, from linear radiance ``(H, W, 3)``., test_a_uniform_sky_lights_every_way_alike(), test_the_dominant_light_points_at_the_window()

### Community 183 - "TriangleIndex"
Cohesion: 0.29
Nodes (6): Picking about a hundred times faster, Morton-curve leaf boxes for picking, Picking accelerator, built on first use and kept for the mesh's life., Leaf bounding boxes over a Morton-sorted triangle list., TriangleIndex, test_an_empty_index_returns_no_candidates()

### Community 184 - ".current"
Cohesion: 0.25
Nodes (4): The landmarks still to place, in order, the current one first., The landmark the artist is being asked for right now., Pass over the landmark being asked for; the figure loses what it fed., Un-skip or un-place the landmark before this one, and ask again. Returns the…

### Community 185 - "armature.py"
Cohesion: 0.33
Nodes (5): BoneLabels, Enum, str, A graph of named points under the form, and the wire it stands for. An armature…, When the length of a bone is written beside it.

### Community 186 - "ModelPanel"
Cohesion: 0.06
Nodes (18): ModelPanel, QPushButton, QTreeWidgetItem, QWidget, Bind the panel to the viewport's transform tool., Reflect the tool state without re-emitting the toggle., Choose the gesture, from the menu or a key., Rebuild the tree from the store, with the active object current. (+10 more)

### Community 187 - "ui/preferences.py"
Cohesion: 0.11
Nodes (16): current(), forget(), PreferenceStore, QObject, QSettings, _qcolor(), Where the preferences are kept, and what happens when one changes.…, Push the preferences that something in the process holds a copy of.… (+8 more)

### Community 188 - "ReplaceItems"
Cohesion: 0.12
Nodes (5): Swap the whole contents of a document list. Used for bulk edits -- clearing the…, ReplaceItems, AnnotatePanel, Arms the annotate tool and edits the brush it paints with., Reflect the tool state without re-emitting the toggle.

### Community 189 - "ThreadWakeLock"
Cohesion: 0.22
Nodes (4): Hold sleep off, or stop holding it, whichever is not already true., Drop the request, if one is out. Safe to call more than once., Holds sleep off from a thread of its own, for as long as some work runs. For a…, ThreadWakeLock

### Community 190 - "test_render_panel.py"
Cohesion: 0.13
Nodes (7): app(), panel(), fixture, The Render panel and the Render window, offscreen., test_dlss_restores_normal_preview_on_failure(), test_neural_rendering_controls_write_their_settings(), test_the_render_window_develops_and_saves_a_film()

### Community 191 - "ndarray"
Cohesion: 0.29
Nodes (3): ndarray, Every node position as ``(n, 3)``., The landmarks as a mapping a preset builder can read.

### Community 192 - "._menu_action"
Cohesion: 0.40
Nodes (4): _plain(), QAction, A menu entry's text as a name: no accelerator ampersand, no trailing dots., Add a menu entry, optionally with a window-wide shortcut. Given a ``command``…

### Community 193 - "ui/hotkeys.py"
Cohesion: 0.04
Nodes (68): QKeySequence, QKeySequenceEdit, QShortcut, lookup(), The control an id names, if the window still has it., ask_for(), assign(), command_for() (+60 more)

### Community 194 - "block_splits"
Cohesion: 0.33
Nodes (6): block_splits(), _cuts(), _hull_air(), The corners a hull round ``points`` holds that ``points`` do not fill. The hull…, Where a block might be cut in two: a direction, and a point to pass through.…, The greedy split, with every count along the way kept. The same walk…

### Community 195 - "._commit_node_drag"
Cohesion: 0.33
Nodes (3): Record the finished gesture: a move, a resize, or a plain click. A press that…, Run a bone between two nodes of the same armature., A node moved by hand stops following its landmarks. Recorded as its own step…

### Community 196 - "outline"
Cohesion: 0.40
Nodes (5): outline(), QColor, Draw the hairline that separates a control from the panel. One line, the same…, Change the one colour that is not grey, everywhere at once. The hand-painted…, set_accent()

### Community 197 - "armature_tool.py"
Cohesion: 0.08
Nodes (20): mirror_landmarks(), Preset, An ordered set of landmarks and the armature they build., The landmarks worth asking for under these choices. With mirroring on the…, The midline landmarks, which are what the median plane is fitted to., What to call a landmark in a menu or an undo step. The preset's own words when…, The landmark list with every paired landmark reflected into place. A point the…, The name with its side, for a prompt. (+12 more)

### Community 198 - "SamplingTables"
Cohesion: 0.50
Nodes (3): What the tracer needs to pick directions in proportion to the light.…, Two RGBA32F tables: radiance and density per texel, then the distributions. The…, SamplingTables

### Community 200 - "ViewportMenu"
Cohesion: 0.23
Nodes (5): MenuEditor, QDialog, QMenu, The viewport's ordered selection of existing menu actions., ViewportMenu

### Community 201 - "FormRun"
Cohesion: 0.40
Nodes (3): FormRun, Begin a run against a form already in the store., A guided form part-way through.

### Community 202 - "_wire_frame"
Cohesion: 0.50
Nodes (4): _perpendicular(), Two unit directions across ``along``, neither of them near it., Which three ways a lump laid along a wire runs. Columns, thinnest first. The…, _wire_frame()

### Community 203 - "ColorButton"
Cohesion: 0.09
Nodes (13): _clone_swatch(), _pull_swatch(), _push_swatch(), _AxisBox, ColorButton, QColor, QDoubleSpinBox, QSize (+5 more)

### Community 204 - ".matrix"
Cohesion: 0.50
Nodes (3): The 4x4 that carries the object's own coordinates into its parent's., _triple(), Vector

### Community 205 - "_WindowsBackend"
Cohesion: 0.25
Nodes (5): ``SetThreadExecutionState``: a flag on this thread, not a handle. The flags…, _WindowsBackend, skipif, The flag the viewer sets is the one Windows reports back afterwards., test_windows_really_sets_the_execution_state()

### Community 206 - "refview/__init__.py"
Cohesion: 0.50
Nodes (3): Reference Viewer 3D -- a matcap-shaded OBJ, STL and glTF viewer for sculpting., Read the version from ``pyproject.toml``, bundled or in the source checkout., _read_version()

### Community 207 - "_MacBackend"
Cohesion: 0.33
Nodes (3): c_void_p, _MacBackend, An IOKit power assertion, held by id until it is released.

### Community 209 - ".column_of"
Cohesion: 0.25
Nodes (3): How many columns this layout would break into at ``width``., Which column a widget currently sits in, or -1 if it is not laid out., How many columns the widget is currently broken into.

### Community 210 - "section"
Cohesion: 0.50
Nodes (4): app(), fixture, One offscreen Qt application for the run; see test_film_recorder., section()

### Community 212 - ".install"
Cohesion: 0.29
Nodes (6): QApplication, Put the rule in place for every switch in the application., The theme makes a check box a button; Qt still thinks it is a tick box. Left…, Alt and a drag copies a control; that gesture must reach its own filter., test_a_switch_answers_a_press_anywhere_on_its_face(), test_alt_is_left_alone_so_a_switch_can_still_be_copied()

### Community 213 - "box"
Cohesion: 0.50
Nodes (4): box(), A unit cube, shaded flat: six planes and twelve right angles., Every edge of a cube is a right angle, and no reading of AutoSmooth short of…, test_autosmooth_leaves_a_real_plane_change_hard()

### Community 214 - "sample_count"
Cohesion: 0.50
Nodes (3): How many samples the framebuffer bound right now is drawing with. One where…, sample_count(), How many samples this view is really drawing with, or ``None``. Asked of GL…

### Community 215 - "background_basis"
Cohesion: 0.67
Nodes (3): background_basis(), ndarray, Columns that turn a screen position (-1 to 1 each way, 1) into a world ray. An…

### Community 216 - "coarse_lattice"
Cohesion: 0.50
Nodes (4): coarse_lattice(), fixture, MonkeyPatch, Read every model on a small lattice, so the suite stays quick.

### Community 217 - "app"
Cohesion: 0.67
Nodes (3): app(), fixture, One offscreen Qt application for the run; see test_film_recorder.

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
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Mesh` connect `Mesh` to `state.py`, `ExportLook`, `MeshBuffers`, `RegionSource`, `test_skeleton.py`, `PoseTool`, `SceneRenderer`, `autoskin.py`, `trace/scene.py`, `main_window.py`, `SurfacePicker`, `ViewerState`, `Skeleton`, `viewport.py`, `record`, `DataTexture`, `OrientationSettings`, `test_skin.py`, `ndarray`, `FilmRecorder`, `FrameTarget`, `test_plane_clusters.py`, `Wires`, `convex.py`, `mesh.py`, `Hit`, `test_trace_bvh.py`, `Rig`, `ExportVideoDialog`, `.__init__`, `raycast_mesh`, `body_regions.py`, `core/__init__.py`, `TriangleIndex`, `PrimaryForm`, `test_objects.py`, `test_plane_solids.py`, `test_skin_gl.py`, `SectionSettings`, `box`, `plane_volume.py`, `quad`, `PlaneSettings`, `FormStore`, `Path`, `test_body_regions.py`, `test_environment.py`, `test_spatial.py`, `skeleton.py`, `test_tasks.py`, `.source_mesh`, `RenderSettings`, `compute_vertex_normals`, `forms.py`?**
  _High betweenness centrality (0.144) - this node is a cross-community bridge._
- **Why does `Viewport` connect `Viewport` to `._upload_sculpt`, `._sync_scene`, `test_preferences.py`, `ExportLook`, `main_window.py`, `MainWindow`, `trace/scene.py`, `PoseTool`, `SceneRenderer`, `SurfacePicker`, `ViewerState`, `._picker`, `OverlayParts`, `MeasureTool`, `viewport.py`, `.stage_images`, `AnnotateTool`, `FilmRecorder`, `film_export.py`, `._place_armature_node`, `.__init__`, `ExportVideoDialog`, `FilmExport`, `application.py`, `PrimaryForm`, `._commit_node_drag`, `test_objects.py`, `.film`, `ObjectTool`, `._place_joint`, `NavigationController`, `._place_form_landmark`, `sample_count`, `ViewportRenderPreview`, `.mouseReleaseEvent`, `.paintGL`, `ViewportOverlay`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Why does `ViewerState` connect `ViewerState` to `test_preferences.py`, `Viewport`, `state.py`, `main_window.py`, `MainWindow`, `test_skeleton.py`, `PoseTool`, `autoskin.py`, `SurfacePicker`, `Armature`, `Viewer tools`, `OverlayParts`, `MeasureTool`, `viewport.py`, `._commit_objects`, `RenderView`, `test_planes_panel.py`, `OrientationSettings`, `test_skin.py`, `CameraPanel`, `ShadingPanel`, `test_workspace_layout.py`, `.__init__`, `.__init__`, `test_matcap_preview.py`, `test_render_panel.py`, `application.py`, `PrimaryForm`, `test_objects.py`, `test_custom_panels.py`, `section`, `test_forms_panel.py`, `session.py`, `RenderWindow`, `test_elements.py`, `RenderController`, `test_body_regions.py`, `.source_mesh`, `Task`, `ViewportOverlay`, `test_trace_neural.py`?**
  _High betweenness centrality (0.069) - this node is a cross-community bridge._
- **Are the 60 inferred relationships involving `Mesh` (e.g. with `AutoSkin` and `AutoSkinError`) actually correct?**
  _`Mesh` has 60 INFERRED edges - model-reasoned connections that need verification._
- **Are the 14 inferred relationships involving `ViewerState` (e.g. with `MainWindow` and `OverlayParts`) actually correct?**
  _`ViewerState` has 14 INFERRED edges - model-reasoned connections that need verification._
- **Are the 21 inferred relationships involving `Viewport` (e.g. with `_Encoder` and `ExportLook`) actually correct?**
  _`Viewport` has 21 INFERRED edges - model-reasoned connections that need verification._
- **Are the 4 inferred relationships involving `Camera` (e.g. with `BookmarkStore` and `CameraBookmark`) actually correct?**
  _`Camera` has 4 INFERRED edges - model-reasoned connections that need verification._