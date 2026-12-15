# Human Skin renderer

Human Skin gives an untextured mesh a skin material you can adjust by eye.
The shape tells the shader where to draw the surface. You choose the
pigmentation, pore size, flush and regional variations. The palettes are
editable colour examples, with no population data behind them.

## Surface

Choose **Human Skin** in the **Shading** panel. Start with a preset, then
adjust **Skin colour** and **Roughness** under the same light.

<img src="images/skin.png" width="396" alt="Human Skin controls for colour, scattering, pore size, surface detail and refinement">

You can try the material on a scan without unwrapping it first. The shader
looks up surface detail by world position, so it needs no UVs. There's a
trade-off when posing or sculpting. As a vertex moves through the field,
the pattern at that vertex changes.

At startup, `core/skin_detail.py` builds a tileable 64³ RGBA16F volume
with NumPy. Gaussian pits at Worley cell points form pores. Furrows follow
the Voronoi edges between them. Low-frequency noise varies their depth,
and two octaves of value noise add grain.

The volume stores slope in units of height per cell width. One lookup
gives the shader a bump direction without a tangent frame, and changing
pore size preserves the shape of the relief. A second, rotated lookup
breaks up the repetition. Smooth noise in the alpha channel supplies
larger patches of pigment and flush.

Look at a highlight as you turn up `Surface detail`. The specular normal
uses the full relief, so you'll see individual pores in the reflection.
The diffuse normal uses about a third of that relief. Diffusion, the
pre-integrated wrap and curvature all use the smooth geometric normal.

Once a pore spans only a few pixels, the shader fades the relief to avoid
aliasing. The volume's mip chain averages the remaining detail.

Albedo is not uniform. `Tone variation` lightens and darkens patches of pigment
and `Blood / flush` pulls patches, cavities and transmitted light towards a
haemoglobin tint. `Peach fuzz` is a grazing-angle sheen standing in for vellus
hair, lit from the light's side and a little from behind.

`Subtle veins` draws a narrow, warped contour from two coarse samples of the
same volume. It leaves a faint cool trace in reflected light and adds local
absorption when light travels through the tissue. Its footprint fades below a
pixel, and setting it to zero skips both extra volume reads. The pattern is a
procedural visual cue, not an inferred vascular map. Existing tone and flush
samples introduce small changes in the width and intensity along each vein,
without adding a third vessel texture lookup.

## Marks and body regions

All four mark controls start at zero. `Freckles` adds small, flat,
light-brown dots. `Moles` produces fewer spots, each a few pores across
and slightly raised. Most are dark, with an occasional lighter one.
`Acne` raises red bumps and strengthens the oily highlight on each dome.
Some have a pale centre.

Compare the same patch of the vase under the same light. **Pore size**
stays at 0.008 × radius in both views. Look just beside the brightest
highlight to see the freckles against the finer pore texture.

| Freckles at 0 | Freckles at 0.80 |
| --- | --- |
| <img src="images/clear.png" width="290" alt="Close-up of the skin material showing pores with freckles turned off"> | <img src="images/freckles.png" width="290" alt="The same surface with scattered brown freckles"> |

`Blemishes` works on a larger scale. The shader samples the relief
volume's tone channel at two scales with no common period. That produces
patches of redness and areas that look dry because they reflect less
light and have a rougher surface.

### Placing a spot

Freckles, moles and acne use separate grids with cells 4, 10 and 6 pores
wide, respectively. Changing `Pore size` scales all three. Each cell can
hold one spot. Both the displacement from the centre and the spot radius
stay within a quarter of the cell width. A spot therefore fits inside its
own cell, so the shader only needs one hash of the cell index to decide
whether a spot exists and to choose its position, size and type.

A 3D grid of small spheres would put most of them above or below the
surface. Instead, the shader projects a 2D grid onto each of the three
axis planes and blends the results according to surface orientation.
This triplanar projection keeps the spots round on a curved surface.
A spot can fade as the normal crosses a 45° blend zone.

The grids fade out when a cell covers only a few pixels, before individual
spots start to flicker. Moles and papules add their own slopes to the
surface, so they stay raised even at zero `Surface detail`.

### Assigning body regions

Expand **Body Regions** and pick a **Region**. The sliders multiply the
settings above. In this example, **Head and face** gets 1.5 times the
base freckle setting. If **Freckles** is zero in **Human Skin**, raise it
there first.

<img src="images/regions.png" width="396" alt="Body Regions with Head and face selected and Freckles at 1.50 ×">

For a bust or a single hand, choose **The whole model is one region**.
For a full figure, `core/body_regions.py` uses the following cues.

- A humanoid skeleton gives the most detail. It can come from the preset,
  recognised joint names or a guided armature. Each joint with a known
  role connects to its nearest ancestor with a role, skipping helper joints.
  Vertices take the region of the nearest bone. Weights blend over a few
  percent of the figure's height.
- Without a skeleton, the viewer uses the proportions of an eight-head
  standing figure. Height separates the feet, legs, torso, neck and head.
  It can't reliably distinguish arms and hands from the torso.

Each of the seven regions has a `RegionProfile` with multipliers for
acne, moles, freckles, blemishes, oiliness, flush and veins. By default,
veins show more strongly on the hands, feet and arms than on the torso.
Old profiles without a vein setting get a multiplier of one, preserving
the global strength saved in the session.

### Updating the body map

Two RGBA textures hold a 64³ grid over the scene bounds. Seven channels
store region weights. The eighth records how much of each voxel has an
assignment. The builder deposits weights at vertices and triangle centres
of visible objects, then averages neighbouring values out to six voxels.
This fills gaps on coarse meshes. Unassigned voxels deeper inside a solid
give a neutral multiplier of one.

`ViewerState.body_source` snapshots the parts, bones and settings.
When the snapshot key changes, `SkinRefinement.prepare_body` waits for
the drag to end and builds the map on the shared worker. A new map
increments the serial in the accumulation key. Adjusting a multiplier is
cheaper. It updates one of fourteen `vec4` uniforms and redraws the frame.

## Material and transport

Colours are sRGB controls, decoded before lighting. The surface is dielectric
(index of refraction approximately 1.4, normal reflectance 0.0278), with two GGX
lobes: adjustable broad roughness and a narrower 0.18-roughness oil lobe. Oiliness
mixes the lobes; reflection strength scales Fresnel and removes that energy from
the diffuse term. Skin is never metallic. The hemispherical ambient also reflects
glossily off the specular normal. The studio key and fill are directional disks
sampled uniformly over their solid angle; intensity stays constant as angular
radius changes.

Diffusion follows Burley's normalised profile, `(e^{-r/d} + e^{-r/3d}) / (8πdr)`,
with `d` per channel from the scattering depth, scattering colour and albedo via
Burley's fit. Its sharp centre keeps the shading crisp while its long tail lets
red bleed across the terminator, which is the difference between skin and wax.

Navigation shades with shadow-map visibility, screen-space occlusion, a
pre-integrated diffusion wrap and cheap backlighting. The wrap is a 64×64 table
of the Burley profile integrated around a sphere (Penner's approach), indexed by
`cos θ` and `log2(sphere radius / d)`; the shader estimates the sphere radius from
screen derivatives and reads the table once per channel. Occlusion is coloured,
absorbing blue before red so cavities flush rather than grey. Idle samples
replace those approximations with:

- Full scene triangle visibility for each light, including offscreen occluders.
- One cosine-sampled diffuse bounce, terminated at direct illumination on the
  next surface or the hemispherical environment on a miss.
- A tangent-disk Burley diffusion sample projected onto nearby skin with a ray:
  a quarter of the radii come from the short exponential, three quarters from
  the one three times longer, and a mixture of the three channel PDFs weights
  the result. Red's default diffusion length is longer than green's and blue's.
  Scattering colour controls these relative distances, not a surface colour.
- Beer attenuation through the measured distance to the next outward-facing
  skin surface along a backlight ray, followed by a visibility ray from that
  exit to the light. Local blood and vessel strength increase the extinction;
  a thin shell therefore carries more warm light than a thick one.

This bounded transport is **not** a full volumetric random walk, spectral skin
model, or unlimited-bounce path tracer. Secondary glossy paths are not traced;
the ambient hemisphere stands in for them. Diffusion uses one projection axis
and falls back to local illumination when the projected sample misses or finds
incompatible geometry. Transmission assumes a closed, consistently oriented skin
shell; overlapping shells, open scans and cut surfaces can violate that
assumption. Section planes clip ray intersections, but the display's synthetic
section caps are not part of the ray geometry. There is no anatomical thickness
map or texture requirement. Navigation still uses a constant-cost backlight
approximation; thickness-dependent transmission appears after idle refinement.

The design follows the separation of surface reflection and subsurface transport
described in [GPU Gems 3's skin rendering chapter](https://developer.nvidia.com/gpugems/gpugems3/part-iii-rendering/chapter-14-advanced-techniques-realistic-real-time-skin),
the per-normal blurring and coloured occlusion of Jimenez et al.'s separable
subsurface work, Penner's pre-integrated skin shading, Burley's
[normalised diffusion profile](https://graphics.pixar.com/library/ApproxBSSRDF/)
and surface-projection sampling discussed in
[PBRT's BSSRDF sampling chapter](https://www.pbr-book.org/3ed-2018/Light_Transport_II_Volume_Rendering/Sampling_Subsurface_Reflection_Functions).

## Scheduling, precision and compatibility

After 200 ms with no image changes and no mouse button held, a worker
builds the BVH. It never calls OpenGL. If the scene changes while it
works, the viewer discards the obsolete result.

Mesh uploads, posing, sculpting, forms and pedestal colour update the trace
scene. Changes to the camera, material, lights, section, overlays, output
size or anti-aliasing clear the image history. During refinement, the
viewer waits for each sample and starts another while the frame has time
left in its 24 ms budget (`SAMPLE_BUDGET`). Once preparation and refinement
finish, the viewport stops requesting frames.

Rasterisation finds the first surface. For secondary rays, GLSL 330
traverses a binary BVH (`render/skin_bvh.py`). NumPy builds it one level
at a time using a binned surface-area heuristic. Example build times
were about a quarter of a second for 60,000 triangles and four seconds
for a million.

Each interior node packs both child boxes into four texels. The shader
tests them together, visits the nearer child first and pushes the farther
one onto a short stack. A close hit can rule out the farther box entirely.
Shadow rays stop at the first hit.

Each triangle uses one corner and two edges, with a scale-dependent
threshold for degeneracy. A separate table holds normals and the colours
of scene props. Only the nearest hit needs that lookup. Power-of-two
table widths let the shader address texels with a shift and a mask.
The tables must fit both the driver's texture limits and the range of
integers that float32 represents exactly. If they don't fit, the caption
explains why and the preview stays available. Turning off idle refinement
skips geometry preparation.

### Keeping the preview responsive

Inlined ray queries can push up register use across the whole shader.
A single traversal loop handles the light, backlight, diffusion, bounce
and HDRI rays in sequence. Later queries reuse earlier results, such as
the exit point of a backlight ray. The viewer compiles two variants of
the mesh shader, `MESH_FRAGMENT` and `MESH_TRACE_FRAGMENT`, with a fixed
`uSkinTrace` in each. Only the tracing variant pays that register cost.

Each pixel starts at a different random point in a low-discrepancy
sequence. The first pair of dimensions uses R2. The remaining pairs use
Kronecker lattices based on square roots of primes. Even the first few
samples spread across the key light's disc, diffusion radii and bounce
hemisphere. In earlier visual comparisons, 16 stratified samples looked
about as clean as 128 white-noise samples. The current default is 64.

## The HDRI

In the preview, nine spherical-harmonic coefficients from
`core/environment.py` describe the map's irradiance. Local curvature
and each colour channel's diffusion length determine how much to soften
the higher bands. Where the shadow map shows an obstruction, the shader
subtracts the dominant light's contribution. For reflections it chooses
the mip level whose texels span the width of the lobe,
`log2(width * alpha / 2 pi)`.

During refinement the HDRI becomes a third light. A 256-pixel-wide copy
of the map supplies marginal and conditional distributions for choosing
a direction. Brighter parts of the room get more samples. The same
direction supplies backlighting through thin parts of the mesh.

A single direction gives a noisy estimate of the entire room's diffuse
light. We already have the harmonic irradiance, so we use the rays to
estimate how much light reaches the surface. One ray samples the map by
brightness and a second follows a cosine distribution. Their weights
reflect how much light each would contribute. The fraction that gets
through scales the harmonic irradiance. A bounce that misses sees the
studio sky, avoiding a second contribution from the HDRI.

Two RGBA32F histories alternate; a separate float frame supplies the next sample.
Samples are averaged in linear radiance with an online mean. Skin uses an
invertible Reinhard/sRGB display transform before composition with the existing
display-space renderer. Accumulation reverses that transform and presentation
reapplies it, preserving static backgrounds and annotations. FXAA runs after
presentation; SSAA multiplies the requested refinement resolution. No preview
samples enter the accumulated image. There is no denoiser, so a low sample count
shows noise; raising samples reduces it.

Ghost transparency and form-stage video exports use preview shading. Screenshots
capture the displayed result. Existing material modes retain their display-space
lighting. Sessions without skin settings receive defaults; every skin parameter
is persisted by the existing dataclass serializer.

## Where to change it

- `core/skin.py`: parameters, safe ranges, and tone presets.
- `core/body_regions.py`: the regions, their profiles, the bones and bands that
  place a vertex, and the body map the shader samples.
- `core/skin_detail.py`: the relief volume and the pre-integrated diffusion table.
- `render/glsl/skin.glsl`: BRDF, relief, marks and regions, diffusion, ray
  queries and the job loop; `skin_accumulate.frag` and `skin_present.frag`:
  accumulation and display. `render/skin_shader.py` loads them.
- `render/glsl/environment.glsl` and `render/environment.py`: the HDRI's
  lookups, sampling and textures, and the light rig; `core/environment.py`:
  reading maps and preparing them.
- `render/skin_bvh.py`: CPU acceleration layout and texture packing.
- `render/skin_refinement.py`: idle state, worker lifetime, skin tables, history targets.
- `render/mesh_renderer.py`: drawn geometry and uniform integration.
- `ui/panels/shading_panel.py`: artist controls; `ui/viewport.py`: repaint scheduling.

Run `python -m pytest tests/test_skin.py tests/test_skin_gl.py
tests/test_body_regions.py tests/test_environment.py` in the `refview` environment. GL tests verify actual compiled ray queries and image history;
they skip only when the host cannot create an OpenGL context. The supplied
`resources/models/Pose_02.obj` is useful for visual testing of concavities,
ear/finger backlighting, and cast shadows from the raised arm.
