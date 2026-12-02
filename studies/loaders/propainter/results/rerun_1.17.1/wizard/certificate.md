# DDC report: TrainDataset

**Files:** [certificate.json (the record)](certificate.json) · [certificate.checks.csv (one row per check)](certificate.checks.csv) · [certificate.trace.md (what DDC did, step by step)](certificate.trace.md)

DDC ran this project's data loader on pictures it made itself, whose content it knows, and compared what the loader delivered with what it should deliver. This page says what was required, where each requirement comes from, what DDC saw, and whether they agree. The last part describes everything the loader delivered.

## Result: ➖ INCONCLUSIVE

No check passed. 0 checks: .

## This run

- **DDC that wrote the record:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **DDC that wrote this report:** 1.17.1 (exact code: git commit `8885765c2a95`; a git commit identifies one exact version of DDC's code in its repository)
- **Step by step:** [certificate.trace.md](certificate.trace.md) records everything DDC did in this run, in order: every fixture, every call to the loader and what it returned (with a thumbnail), what DDC read, every change it made to the execution and every verdict.

### Can it be repeated?

DDC makes its own pictures the same way every time and, before each measurement, fixes the random generators of Python, NumPy and PyTorch with the same *seed* (the number that starts a random generator: the same seed gives the same sequence of random choices), here 0. On the same code, a run gives the same result.

**Same items twice:** DDC asked for the same 8 items twice, setting the same seed before each, and got exactly the same data (fingerprints `37211cbf21a34f0f` and `37211cbf21a34f0f`).

A *fingerprint* is a short code computed from every value delivered: the same code means exactly the same data, a different code means that something changed. Another run that gives the same fingerprints delivered the same data.

| Name in the record | Value | What it is |
|---|---|---|
| `window.digest` | `37211cbf21a34f0f` | fingerprint of everything delivered in the items asked for to read the frame window |


## Verdicts

One row per check. *Required by* is the file (and the key in it) that states the requirement: the project's configuration or a contract.

| Verdict | What is checked | Required | What DDC saw | Required by |
|---|---|---|---|---|

### Each verdict, step by step

Open one to follow it from the requirement to the verdict: where the requirement comes from, what DDC did, what it saw, and the values it recorded.


## What the loader delivered (profile)

### In short

|  | What DDC found |
|---|---|
| Frames per item | **16** |
| Same frames every time? | **no**: 8 different windows in 8 items: the window moves |
| Size of one frame | input 240 × 432; ground truth 240 × 432 |
| Values (from a pure black and a pure white) | input from -1 to 1; ground truth from -1 to 1: the −1…1 convention |
| Colour | input: 3 channels, each different: colour kept; ground truth: 3 channels, each different: colour kept |
| Degraded input | **made from the ground truth** while training |
| The picture | **stretched** (reshape): resized differently across and down |
| Turned | no picture arrived turned |
| Operations | 866 functions recorded; their order: **random** |
| Same items twice, same seed | **identical**: the run can be repeated |

### What the model receives

DDC stored a 512 × 512 picture with pure black and pure white pixels and a different pattern in each colour channel, asked the loader for one item, and read it.

|  | One frame (height × width × channels) | Frames per item | Values | Colour |
|---|---|---|---|---|
| input (`lq`) | 240 × 432 × 3 | 16 | -1 to 1 | 3 channels, each different: colour kept |
| ground truth (`gt`) | 240 × 432 × 3 | 16 | -1 to 1 | 3 channels, each different: colour kept |

### Which frames each item holds

DDC stored a clip of 128 frames in which every pixel of frame *i* has the value *i*, asked the loader for items and read the number of every frame it delivered.

16 frame(s) per item; 8 distinct windows over 8 draws.

| Item | Frames delivered |
|---|---|
| 1 | frames 86, 85, 84, 83, 82, 81, 80, 79, … |
| 2 | frames 27, 26, 25, 24, 23, 22, 21, 20, … |
| 3 | frames 21, 20, 19, 18, 17, 16, 15, 14, … |
| 4 | frames 36, 37, 38, 39, 40, 41, 42, 43, … |
| 5 | frames 19, 18, 17, 16, 15, 14, 13, 12, … |
| 6 | frames 40, 41, 42, 43, 44, 45, 46, 47, … |
| 7 | frames 55, 56, 57, 58, 59, 60, 61, 62, … |
| 8 | frames 94, 93, 92, 91, 90, 89, 88, 87, … |

### Where the degraded input comes from

DDC stored a checkerboard as the degraded input and a flat grey as the ground truth, and asked for items: if the checkerboard comes back, the input is read from disk; if not, the loader made it from the ground truth.

**manufactures its input**: the stored checkerboard was delivered in none of 8 draws.

| Item | Checkerboard came back? (1 = yes, 0 = no) |
|---|---|
| 1 | 0.0 |
| 2 | 0.0 |
| 3 | 0.0 |
| 4 | 0.0 |
| 5 | 0.0 |
| 6 | 0.0 |
| 7 | 0.0 |
| 8 | 0.0 |

### Is the picture cut, resized or stretched?

DDC drew bars of known width in pictures of five proportions and measured their width in what came back: unchanged both ways is a crop, changed equally a resize, changed unequally a stretch.

**reshape**: the loader reshapes the picture: its two axes are scaled differently, by 68.4% at source aspect 0.562, and the delivered proportions are the same whatever the source is, so they come from the loader and not from the data.

| Stored (height, width) | Delivered (height, width) | Bar width across (1 = unchanged) | Bar width down (1 = unchanged) | Turned |
|---|---|---|---|---|
| [480, 854] | [240, 432] | 0.507 | 0.5 | no |
| [480, 640] | [240, 432] | 0.678 | 0.5 | no |
| [480, 480] | [240, 432] | 0.9 | 0.5 | no |
| [640, 480] | [240, 432] | 0.9 | 0.375 | no |
| [854, 480] | [240, 432] | 0.9 | 0.2845 | no |

Item by item: every one of the 40 items read arrives with the same proportions, so the loader imposes them: reshape (8 items whose source already had those proportions were only rescaled).

### Operations

DDC asked for 12 items and noted, in each one, which functions ran and in what order (every call of the project's code). the calls made by 1 of 309 functions ran in different orders: matplotlib/transforms.py:CompositeGenericTransform.get_affine.

Order: **random**.

Functions whose calls changed order between items: `{"matplotlib/transforms.py:CompositeGenericTransform.get_affine": {"pairs": 2, "example": ["matplotlib/transforms.py:Affine2D.get_matrix", "matplotlib/transforms.py:BboxTransformTo.get_affine"], "calls": ["matplotlib/transforms.py:CompositeGenericTransform.<lambda>", "matplotlib/transforms.py:CompositeGenericTransform.get_affine", "matplotlib/transforms.py:Affine2D.get_matrix", "matplotlib/transforms.py:BlendedAffine2D.get_affine", "matplotlib/transforms.py:BlendedAffine2D.get_matrix", "numpy.core.multiarray.dot", "matplotlib/transforms.py:Affine2D.__init__"]}}`

<details><summary>The 866 functions: how many times each ran per delivered frame</summary>

| Function | Times per delivered frame | Items in which it ran (of 12) |
|---|---|---|
| `collections.abc.values` | 0.25 | 12 |
| `contextlib.helper` | 9.5 | 12 |
| `copy.copy` | 7.25 | 12 |
| `core/dataset.py:TrainDataset.__getitem__` | 0.062 | 12 |
| `core/dataset.py:TrainDataset.__len__` | 0.062 | 12 |
| `core/dataset.py:TrainDataset._sample_index` | 0.062 | 12 |
| `core/utils.py:<listcomp>` | 0.078 | 12 |
| `core/utils.py:create_random_shape_with_random_motion` | 0.062 | 12 |
| `core/utils.py:get_random_shape` | 0.062 | 12 |
| `core/utils.py:get_random_velocity` | 0.417 | 12 |
| `core/utils.py:GroupRandomHorizontalFlip.__call__` | 0.062 | 12 |
| `core/utils.py:random_accelerate` | 6.526 | 7 |
| `core/utils.py:random_move_control_points` | 6.526 | 7 |
| `core/utils.py:Stack.__call__` | 0.125 | 12 |
| `core/utils.py:ToTorchFormatTensor.__call__` | 0.125 | 12 |
| `cycler.by_key` | 0.312 | 12 |
| `enum.__call__` | 6.125 | 12 |
| `math.cos` | 1.0 | 12 |
| `math.factorial` | 5.438 | 12 |
| `math.isfinite` | 0.25 | 12 |
| `math.radians` | 1.0 | 12 |
| `math.sin` | 1.0 | 12 |
| `matplotlib/__init__.py:_val_or_rc` | 4.0 | 12 |
| `matplotlib/__init__.py:is_interactive` | 1.312 | 12 |
| `matplotlib/__init__.py:RcParams.__getitem__` | 56.438 | 12 |
| `matplotlib/__init__.py:RcParams._get` | 56.438 | 12 |
| `matplotlib/__init__.py:wrapper` | 0.125 | 12 |
| `matplotlib/_api/__init__.py:<genexpr>` | 3.188 | 12 |
| `matplotlib/_api/__init__.py:check_getitem` | 0.25 | 12 |
| `matplotlib/_api/__init__.py:check_in_list` | 31.562 | 12 |
| `matplotlib/_api/__init__.py:check_isinstance` | 6.125 | 12 |
| `matplotlib/_api/__init__.py:check_shape` | 0.75 | 12 |
| `matplotlib/_api/__init__.py:classproperty.__get__` | 0.125 | 12 |
| `matplotlib/_api/__init__.py:PathPatch.method` | 0.062 | 12 |
| `matplotlib/_api/__init__.py:warn_external` | 0.125 | 12 |
| `matplotlib/_api/deprecation.py:_generate_deprecation_warning` | 0.125 | 12 |
| `matplotlib/_api/deprecation.py:emit_warning` | 0.125 | 12 |
| `matplotlib/_api/deprecation.py:warn_deprecated` | 0.125 | 12 |
| `matplotlib/_api/deprecation.py:wrapper` | 1.688 | 12 |
| `matplotlib/_pylab_helpers.py:<genexpr>` | 0.25 | 12 |
| `matplotlib/_pylab_helpers.py:_set_new_active_manager` | 0.062 | 12 |
| `matplotlib/_pylab_helpers.py:destroy` | 0.062 | 12 |
| `matplotlib/_pylab_helpers.py:destroy_fig` | 0.062 | 12 |
| `matplotlib/_pylab_helpers.py:get_fig_manager` | 0.062 | 12 |
| `matplotlib/_pylab_helpers.py:set_active` | 0.062 | 12 |
| `matplotlib/artist.py:Axes.__init__` | 0.062 | 12 |
| `matplotlib/artist.py:Axes._internal_update` | 0.062 | 12 |
| `matplotlib/artist.py:Axes._update_props` | 0.062 | 12 |
| `matplotlib/artist.py:Axes.axes` | 0.125 | 12 |
| `matplotlib/artist.py:Axes.get_agg_filter` | 0.125 | 12 |
| `matplotlib/artist.py:Axes.get_animated` | 0.062 | 12 |
| `matplotlib/artist.py:Axes.get_gid` | 0.062 | 12 |
| `matplotlib/artist.py:Axes.get_rasterized` | 0.125 | 12 |
| `matplotlib/artist.py:Axes.get_visible` | 0.062 | 12 |
| `matplotlib/artist.py:Axes.get_zorder` | 0.062 | 12 |
| `matplotlib/artist.py:Axes.pchanged` | 0.062 | 12 |
| `matplotlib/artist.py:Axes.set_figure` | 0.062 | 12 |
| `matplotlib/artist.py:Axes.set_label` | 0.062 | 12 |
| `matplotlib/artist.py:Axes.stale` | 7.312 | 12 |
| `matplotlib/artist.py:draw_wrapper` | 0.5 | 12 |
| `matplotlib/artist.py:Figure.<lambda>` | 0.062 | 12 |
| `matplotlib/artist.py:Figure.__init__` | 0.062 | 12 |
| `matplotlib/artist.py:Figure._internal_update` | 0.062 | 12 |
| `matplotlib/artist.py:Figure._update_props` | 0.062 | 12 |
| `matplotlib/artist.py:Figure.get_agg_filter` | 0.125 | 12 |
| `matplotlib/artist.py:Figure.get_gid` | 0.062 | 12 |
| `matplotlib/artist.py:Figure.get_label` | 0.062 | 12 |
| `matplotlib/artist.py:Figure.get_rasterized` | 0.125 | 12 |
| `matplotlib/artist.py:Figure.get_visible` | 0.062 | 12 |
| `matplotlib/artist.py:Figure.set` | 0.062 | 12 |
| `matplotlib/artist.py:Figure.stale` | 1.625 | 12 |
| `matplotlib/artist.py:Line2D.<lambda>` | 3.75 | 12 |
| `matplotlib/artist.py:Line2D.__init__` | 1.125 | 12 |
| `matplotlib/artist.py:Line2D._internal_update` | 4.875 | 12 |
| `matplotlib/artist.py:Line2D._update_props` | 4.875 | 12 |
| `matplotlib/artist.py:Line2D.axes` | 2.25 | 12 |
| `matplotlib/artist.py:Line2D.convert_xunits` | 0.375 | 12 |
| `matplotlib/artist.py:Line2D.convert_yunits` | 0.375 | 12 |
| `matplotlib/artist.py:Line2D.get_visible` | 0.75 | 12 |
| `matplotlib/artist.py:Line2D.pchanged` | 6.5 | 12 |
| `matplotlib/artist.py:Line2D.set` | 3.75 | 12 |
| `matplotlib/artist.py:Line2D.set_alpha` | 0.375 | 12 |
| `matplotlib/artist.py:Line2D.set_clip_path` | 0.375 | 12 |
| `matplotlib/artist.py:Line2D.set_figure` | 1.125 | 12 |
| `matplotlib/artist.py:Line2D.set_transform` | 1.125 | 12 |
| `matplotlib/artist.py:Line2D.set_visible` | 2.375 | 12 |
| `matplotlib/artist.py:Line2D.set_zorder` | 0.75 | 12 |
| `matplotlib/artist.py:Line2D.stale` | 29.75 | 12 |
| `matplotlib/artist.py:PathPatch.__init__` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch._internal_update` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch._set_gc_clip` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch._stale_axes_callback` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch._update_props` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch.axes` | 0.25 | 12 |
| `matplotlib/artist.py:PathPatch.get_agg_filter` | 0.125 | 12 |
| `matplotlib/artist.py:PathPatch.get_animated` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch.get_clip_path` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch.get_gid` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch.get_mouseover` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch.get_path_effects` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch.get_rasterized` | 0.125 | 12 |
| `matplotlib/artist.py:PathPatch.get_sketch_params` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch.get_snap` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch.get_transform` | 0.125 | 12 |
| `matplotlib/artist.py:PathPatch.get_visible` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch.is_transform_set` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch.pchanged` | 0.25 | 12 |
| `matplotlib/artist.py:PathPatch.set_clip_path` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch.set_figure` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch.set_transform` | 0.062 | 12 |
| `matplotlib/artist.py:PathPatch.stale` | 0.875 | 12 |
| `matplotlib/artist.py:Rectangle.__init__` | 0.125 | 12 |
| `matplotlib/artist.py:Rectangle._internal_update` | 0.062 | 12 |
| `matplotlib/artist.py:Rectangle._set_gc_clip` | 0.062 | 12 |
| `matplotlib/artist.py:Rectangle._update_props` | 0.062 | 12 |
| `matplotlib/artist.py:Rectangle.axes` | 4.625 | 12 |
| `matplotlib/artist.py:Rectangle.convert_xunits` | 2.25 | 12 |
| `matplotlib/artist.py:Rectangle.convert_yunits` | 2.25 | 12 |
| `matplotlib/artist.py:Rectangle.get_agg_filter` | 0.125 | 12 |
| `matplotlib/artist.py:Rectangle.get_gid` | 0.062 | 12 |
| `matplotlib/artist.py:Rectangle.get_path_effects` | 0.062 | 12 |
| `matplotlib/artist.py:Rectangle.get_rasterized` | 0.125 | 12 |
| `matplotlib/artist.py:Rectangle.get_sketch_params` | 0.062 | 12 |
| `matplotlib/artist.py:Rectangle.get_snap` | 0.062 | 12 |
| `matplotlib/artist.py:Rectangle.get_transform` | 1.0 | 12 |
| `matplotlib/artist.py:Rectangle.get_visible` | 0.062 | 12 |
| `matplotlib/artist.py:Rectangle.pchanged` | 0.312 | 12 |
| `matplotlib/artist.py:Rectangle.set_figure` | 0.125 | 12 |
| `matplotlib/artist.py:Rectangle.set_in_layout` | 0.062 | 12 |
| `matplotlib/artist.py:Rectangle.set_transform` | 0.125 | 12 |
| `matplotlib/artist.py:Rectangle.set_visible` | 0.062 | 12 |
| `matplotlib/artist.py:Rectangle.stale` | 1.625 | 12 |
| `matplotlib/artist.py:Spine.__init__` | 0.25 | 12 |
| `matplotlib/artist.py:Spine._stale_axes_callback` | 2.5 | 12 |
| `matplotlib/artist.py:Spine.axes` | 7.75 | 12 |
| `matplotlib/artist.py:Spine.pchanged` | 1.0 | 12 |
| `matplotlib/artist.py:Spine.set_figure` | 0.25 | 12 |
| `matplotlib/artist.py:Spine.set_transform` | 0.5 | 12 |
| `matplotlib/artist.py:Spine.set_visible` | 0.25 | 12 |
| `matplotlib/artist.py:Spine.set_zorder` | 0.25 | 12 |
| `matplotlib/artist.py:Spine.stale` | 4.5 | 12 |
| `matplotlib/artist.py:Text.<lambda>` | 3.0 | 12 |
| `matplotlib/artist.py:Text.__init__` | 1.188 | 12 |
| `matplotlib/artist.py:Text._internal_update` | 3.0 | 12 |
| `matplotlib/artist.py:Text._stale_axes_callback` | 0.75 | 12 |
| `matplotlib/artist.py:Text._update_props` | 4.188 | 12 |
| `matplotlib/artist.py:Text.axes` | 3.25 | 12 |
| `matplotlib/artist.py:Text.convert_xunits` | 0.188 | 12 |
| `matplotlib/artist.py:Text.convert_yunits` | 0.188 | 12 |
| `matplotlib/artist.py:Text.get_agg_filter` | 0.375 | 12 |
| `matplotlib/artist.py:Text.get_animated` | 0.188 | 12 |
| `matplotlib/artist.py:Text.get_mouseover` | 0.188 | 12 |
| `matplotlib/artist.py:Text.get_rasterized` | 0.375 | 12 |
| `matplotlib/artist.py:Text.get_transform` | 0.188 | 12 |
| `matplotlib/artist.py:Text.get_visible` | 1.125 | 12 |
| `matplotlib/artist.py:Text.is_transform_set` | 0.188 | 12 |
| `matplotlib/artist.py:Text.pchanged` | 5.375 | 12 |
| `matplotlib/artist.py:Text.set` | 3.0 | 12 |
| `matplotlib/artist.py:Text.set_clip_box` | 0.188 | 12 |
| `matplotlib/artist.py:Text.set_figure` | 1.188 | 12 |
| `matplotlib/artist.py:Text.set_transform` | 1.438 | 12 |
| `matplotlib/artist.py:Text.set_visible` | 1.75 | 12 |
| `matplotlib/artist.py:Text.stale` | 27.688 | 12 |
| `matplotlib/artist.py:Text.update` | 1.188 | 12 |
| `matplotlib/artist.py:XAxis.__init__` | 0.062 | 12 |
| `matplotlib/artist.py:XAxis._stale_axes_callback` | 1.125 | 12 |
| `matplotlib/artist.py:XAxis.axes` | 4.875 | 12 |
| `matplotlib/artist.py:XAxis.get_visible` | 0.062 | 12 |
| `matplotlib/artist.py:XAxis.pchanged` | 0.188 | 12 |
| `matplotlib/artist.py:XAxis.set_clip_path` | 0.062 | 12 |
| `matplotlib/artist.py:XAxis.set_figure` | 0.062 | 12 |
| `matplotlib/artist.py:XAxis.set_zorder` | 0.062 | 12 |
| `matplotlib/artist.py:XAxis.stale` | 1.188 | 12 |
| `matplotlib/artist.py:XTick.__init__` | 0.188 | 12 |
| `matplotlib/artist.py:XTick._stale_axes_callback` | 0.562 | 12 |
| `matplotlib/artist.py:XTick.axes` | 2.062 | 12 |
| `matplotlib/artist.py:XTick.pchanged` | 0.375 | 12 |
| `matplotlib/artist.py:XTick.set_clip_path` | 0.188 | 12 |
| `matplotlib/artist.py:XTick.set_figure` | 0.188 | 12 |
| `matplotlib/artist.py:XTick.stale` | 0.75 | 12 |
| `matplotlib/artist.py:YAxis.__init__` | 0.062 | 12 |
| `matplotlib/artist.py:YAxis._stale_axes_callback` | 1.125 | 12 |
| `matplotlib/artist.py:YAxis.axes` | 4.875 | 12 |
| `matplotlib/artist.py:YAxis.get_visible` | 0.062 | 12 |
| `matplotlib/artist.py:YAxis.pchanged` | 0.188 | 12 |
| `matplotlib/artist.py:YAxis.set_clip_path` | 0.062 | 12 |
| `matplotlib/artist.py:YAxis.set_figure` | 0.062 | 12 |
| `matplotlib/artist.py:YAxis.set_zorder` | 0.062 | 12 |
| `matplotlib/artist.py:YAxis.stale` | 1.188 | 12 |
| `matplotlib/artist.py:YTick.__init__` | 0.188 | 12 |
| `matplotlib/artist.py:YTick._stale_axes_callback` | 0.562 | 12 |
| `matplotlib/artist.py:YTick.axes` | 2.062 | 12 |
| `matplotlib/artist.py:YTick.pchanged` | 0.375 | 12 |
| `matplotlib/artist.py:YTick.set_clip_path` | 0.188 | 12 |
| `matplotlib/artist.py:YTick.set_figure` | 0.188 | 12 |
| `matplotlib/artist.py:YTick.stale` | 0.75 | 12 |
| `matplotlib/axes/_base.py:<dictcomp>` | 0.062 | 12 |
| `matplotlib/axes/_base.py:<genexpr>` | 2.0 | 12 |
| `matplotlib/axes/_base.py:<listcomp>` | 0.312 | 12 |
| `matplotlib/axes/_base.py:_process_plot_var_args.__init__` | 0.125 | 12 |
| `matplotlib/axes/_base.py:_process_plot_var_args.set_prop_cycle` | 0.125 | 12 |
| `matplotlib/axes/_base.py:Axes.<dictcomp>` | 1.938 | 12 |
| `matplotlib/axes/_base.py:Axes.__clear` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.__init__` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes._axis_map` | 1.438 | 12 |
| `matplotlib/axes/_base.py:Axes._gen_axes_patch` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes._gen_axes_spines` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes._init_axis` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes._process_unit_info` | 0.25 | 12 |
| `matplotlib/axes/_base.py:Axes._set_artist_props` | 0.25 | 12 |
| `matplotlib/axes/_base.py:Axes._set_lim_and_transforms` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes._set_position` | 0.188 | 12 |
| `matplotlib/axes/_base.py:Axes._set_title_offset_trans` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes._unit_change_handler` | 0.125 | 12 |
| `matplotlib/axes/_base.py:Axes._unstale_viewLim` | 0.438 | 12 |
| `matplotlib/axes/_base.py:Axes._update_patch_limits` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes._update_title_position` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes._update_transScale` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes._validate_converted_limits` | 0.5 | 12 |
| `matplotlib/axes/_base.py:Axes.add_patch` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.apply_aspect` | 0.125 | 12 |
| `matplotlib/axes/_base.py:Axes.axis` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.clear` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.draw` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.get_aspect` | 0.125 | 12 |
| `matplotlib/axes/_base.py:Axes.get_axes_locator` | 0.125 | 12 |
| `matplotlib/axes/_base.py:Axes.get_children` | 0.125 | 12 |
| `matplotlib/axes/_base.py:Axes.get_position` | 0.125 | 12 |
| `matplotlib/axes/_base.py:Axes.get_window_extent` | 0.188 | 12 |
| `matplotlib/axes/_base.py:Axes.get_xaxis_text1_transform` | 0.188 | 12 |
| `matplotlib/axes/_base.py:Axes.get_xaxis_text2_transform` | 0.188 | 12 |
| `matplotlib/axes/_base.py:Axes.get_xaxis_transform` | 1.812 | 12 |
| `matplotlib/axes/_base.py:Axes.get_xlim` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.get_yaxis_text1_transform` | 0.188 | 12 |
| `matplotlib/axes/_base.py:Axes.get_yaxis_text2_transform` | 0.188 | 12 |
| `matplotlib/axes/_base.py:Axes.get_yaxis_transform` | 1.812 | 12 |
| `matplotlib/axes/_base.py:Axes.get_ylim` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.grid` | 0.125 | 12 |
| `matplotlib/axes/_base.py:Axes.set_axis_off` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.set_axis_on` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.set_axisbelow` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.set_box_aspect` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.set_figure` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.set_navigate` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.set_navigate_mode` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.set_subplotspec` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.set_xlim` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.set_ylim` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.tick_params` | 0.125 | 12 |
| `matplotlib/axes/_base.py:Axes.update_datalim` | 0.062 | 12 |
| `matplotlib/axes/_base.py:Axes.viewLim` | 0.375 | 12 |
| `matplotlib/axis.py:<dictcomp>` | 3.75 | 12 |
| `matplotlib/axis.py:<genexpr>` | 4.938 | 12 |
| `matplotlib/axis.py:_LazyTickList.__get__` | 0.375 | 12 |
| `matplotlib/axis.py:_translate_tick_params` | 0.5 | 12 |
| `matplotlib/axis.py:Ticker.__init__` | 0.25 | 12 |
| `matplotlib/axis.py:Ticker.formatter` | 0.625 | 12 |
| `matplotlib/axis.py:Ticker.locator` | 0.5 | 12 |
| `matplotlib/axis.py:XAxis.<listcomp>` | 0.375 | 12 |
| `matplotlib/axis.py:XAxis.__init__` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis._get_axis_name` | 0.375 | 12 |
| `matplotlib/axis.py:XAxis._get_shared_axes` | 0.25 | 12 |
| `matplotlib/axis.py:XAxis._get_tick` | 0.188 | 12 |
| `matplotlib/axis.py:XAxis._get_ticks_position` | 0.188 | 12 |
| `matplotlib/axis.py:XAxis._init` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis._set_artist_props` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis._set_autoscale_on` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis._set_formatter` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis._set_lim` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis._set_scale` | 0.062 | 12 |
| `matplotlib/axis.py:XAxis.clear` | 0.062 | 12 |
| `matplotlib/axis.py:XAxis.convert_units` | 0.438 | 12 |
| `matplotlib/axis.py:XAxis.get_label_position` | 0.188 | 12 |
| `matplotlib/axis.py:XAxis.get_major_locator` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis.get_minpos` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis.get_scale` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis.get_ticks_position` | 0.188 | 12 |
| `matplotlib/axis.py:XAxis.get_transform` | 0.062 | 12 |
| `matplotlib/axis.py:XAxis.grid` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis.have_units` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis.isDefault_majfmt` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis.isDefault_majloc` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis.isDefault_minfmt` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis.isDefault_minloc` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis.limit_range_for_scale` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis.reset_ticks` | 0.188 | 12 |
| `matplotlib/axis.py:XAxis.set_clip_path` | 0.062 | 12 |
| `matplotlib/axis.py:XAxis.set_major_formatter` | 0.062 | 12 |
| `matplotlib/axis.py:XAxis.set_major_locator` | 0.062 | 12 |
| `matplotlib/axis.py:XAxis.set_minor_formatter` | 0.062 | 12 |
| `matplotlib/axis.py:XAxis.set_minor_locator` | 0.062 | 12 |
| `matplotlib/axis.py:XAxis.set_pickradius` | 0.062 | 12 |
| `matplotlib/axis.py:XAxis.set_tick_params` | 0.25 | 12 |
| `matplotlib/axis.py:XAxis.setter` | 0.125 | 12 |
| `matplotlib/axis.py:XAxis.update_units` | 0.125 | 12 |
| `matplotlib/axis.py:XTick.__init__` | 0.375 | 12 |
| `matplotlib/axis.py:XTick._apply_params` | 0.438 | 12 |
| `matplotlib/axis.py:XTick._apply_tickdir` | 0.375 | 12 |
| `matplotlib/axis.py:XTick._get_text1_transform` | 0.188 | 12 |
| `matplotlib/axis.py:XTick._get_text2_transform` | 0.188 | 12 |
| `matplotlib/axis.py:XTick._pad` | 0.375 | 12 |
| `matplotlib/axis.py:XTick._set_artist_props` | 0.938 | 12 |
| `matplotlib/axis.py:XTick._set_labelrotation` | 0.188 | 12 |
| `matplotlib/axis.py:XTick.get_tick_padding` | 0.375 | 12 |
| `matplotlib/axis.py:XTick.set_clip_path` | 0.188 | 12 |
| `matplotlib/axis.py:XTick.update_position` | 0.188 | 12 |
| `matplotlib/axis.py:YAxis.<listcomp>` | 0.375 | 12 |
| `matplotlib/axis.py:YAxis.__init__` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis._get_axis_name` | 0.375 | 12 |
| `matplotlib/axis.py:YAxis._get_shared_axes` | 0.25 | 12 |
| `matplotlib/axis.py:YAxis._get_tick` | 0.188 | 12 |
| `matplotlib/axis.py:YAxis._init` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis._set_artist_props` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis._set_autoscale_on` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis._set_formatter` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis._set_lim` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis._set_scale` | 0.062 | 12 |
| `matplotlib/axis.py:YAxis.clear` | 0.062 | 12 |
| `matplotlib/axis.py:YAxis.convert_units` | 0.438 | 12 |
| `matplotlib/axis.py:YAxis.get_major_locator` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis.get_minpos` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis.get_scale` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis.get_transform` | 0.062 | 12 |
| `matplotlib/axis.py:YAxis.grid` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis.have_units` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis.isDefault_majfmt` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis.isDefault_majloc` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis.isDefault_minfmt` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis.isDefault_minloc` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis.limit_range_for_scale` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis.reset_ticks` | 0.188 | 12 |
| `matplotlib/axis.py:YAxis.set_clip_path` | 0.062 | 12 |
| `matplotlib/axis.py:YAxis.set_major_formatter` | 0.062 | 12 |
| `matplotlib/axis.py:YAxis.set_major_locator` | 0.062 | 12 |
| `matplotlib/axis.py:YAxis.set_minor_formatter` | 0.062 | 12 |
| `matplotlib/axis.py:YAxis.set_minor_locator` | 0.062 | 12 |
| `matplotlib/axis.py:YAxis.set_pickradius` | 0.062 | 12 |
| `matplotlib/axis.py:YAxis.set_tick_params` | 0.25 | 12 |
| `matplotlib/axis.py:YAxis.setter` | 0.125 | 12 |
| `matplotlib/axis.py:YAxis.update_units` | 0.125 | 12 |
| `matplotlib/axis.py:YTick.__init__` | 0.375 | 12 |
| `matplotlib/axis.py:YTick._apply_params` | 0.438 | 12 |
| `matplotlib/axis.py:YTick._apply_tickdir` | 0.375 | 12 |
| `matplotlib/axis.py:YTick._get_text1_transform` | 0.188 | 12 |
| `matplotlib/axis.py:YTick._get_text2_transform` | 0.188 | 12 |
| `matplotlib/axis.py:YTick._pad` | 0.375 | 12 |
| `matplotlib/axis.py:YTick._set_artist_props` | 0.938 | 12 |
| `matplotlib/axis.py:YTick._set_labelrotation` | 0.188 | 12 |
| `matplotlib/axis.py:YTick.get_tick_padding` | 0.375 | 12 |
| `matplotlib/axis.py:YTick.set_clip_path` | 0.188 | 12 |
| `matplotlib/axis.py:YTick.update_position` | 0.188 | 12 |
| `matplotlib/backend_bases.py:<lambda>` | 0.125 | 12 |
| `matplotlib/backend_bases.py:create_with_canvas` | 0.062 | 12 |
| `matplotlib/backend_bases.py:draw_if_interactive` | 0.062 | 12 |
| `matplotlib/backend_bases.py:DrawEvent.__init__` | 0.125 | 12 |
| `matplotlib/backend_bases.py:DrawEvent._process` | 0.062 | 12 |
| `matplotlib/backend_bases.py:FigureCanvasAgg.<genexpr>` | 0.188 | 12 |
| `matplotlib/backend_bases.py:FigureCanvasAgg.<lambda>` | 0.312 | 12 |
| `matplotlib/backend_bases.py:FigureCanvasAgg.__init__` | 0.062 | 12 |
| `matplotlib/backend_bases.py:FigureCanvasAgg.device_pixel_ratio` | 0.125 | 12 |
| `matplotlib/backend_bases.py:FigureCanvasAgg.draw` | 0.062 | 12 |
| `matplotlib/backend_bases.py:FigureCanvasAgg.get_width_height` | 0.062 | 12 |
| `matplotlib/backend_bases.py:FigureCanvasAgg.is_saving` | 0.062 | 12 |
| `matplotlib/backend_bases.py:FigureCanvasAgg.mpl_connect` | 0.188 | 12 |
| `matplotlib/backend_bases.py:FigureCanvasAgg.mpl_disconnect` | 0.062 | 12 |
| `matplotlib/backend_bases.py:FigureCanvasBase.__init__` | 0.062 | 12 |
| `matplotlib/backend_bases.py:FigureManagerBase.__init__` | 0.062 | 12 |
| `matplotlib/backend_bases.py:FigureManagerBase.destroy` | 0.062 | 12 |
| `matplotlib/backend_bases.py:FigureManagerBase.notify_axes_change` | 0.062 | 12 |
| `matplotlib/backend_bases.py:FigureManagerBase.set_window_title` | 0.062 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.__init__` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.get_clip_path` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.get_dashes` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.get_hatch` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.get_hatch_color` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.get_hatch_linewidth` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.get_hatch_path` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.get_sketch_params` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.get_snap` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.restore` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.set_alpha` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.set_antialiased` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.set_capstyle` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.set_clip_path` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.set_clip_rectangle` | 0.062 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.set_dashes` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.set_foreground` | 0.25 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.set_joinstyle` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.set_linewidth` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.set_snap` | 0.125 | 12 |
| `matplotlib/backend_bases.py:GraphicsContextBase.set_url` | 0.125 | 12 |
| `matplotlib/backend_bases.py:new_figure_manager` | 0.062 | 12 |
| `matplotlib/backend_bases.py:new_figure_manager_given_figure` | 0.062 | 12 |
| `matplotlib/backend_bases.py:new_manager` | 0.062 | 12 |
| `matplotlib/backend_bases.py:RendererAgg.__init__` | 0.062 | 12 |
| `matplotlib/backend_bases.py:RendererAgg.close_group` | 0.25 | 12 |
| `matplotlib/backend_bases.py:RendererAgg.new_gc` | 0.125 | 12 |
| `matplotlib/backend_bases.py:RendererAgg.open_group` | 0.25 | 12 |
| `matplotlib/backends/backend_agg.py:FigureCanvasAgg.draw` | 0.062 | 12 |
| `matplotlib/backends/backend_agg.py:FigureCanvasAgg.get_renderer` | 0.062 | 12 |
| `matplotlib/backends/backend_agg.py:FigureCanvasAgg.tostring_rgb` | 0.062 | 12 |
| `matplotlib/backends/backend_agg.py:RendererAgg.__init__` | 0.062 | 12 |
| `matplotlib/backends/backend_agg.py:RendererAgg._update_methods` | 0.062 | 12 |
| `matplotlib/backends/backend_agg.py:RendererAgg.clear` | 0.062 | 12 |
| `matplotlib/backends/backend_agg.py:RendererAgg.draw_path` | 0.125 | 12 |
| `matplotlib/backends/backend_agg.py:RendererAgg.option_image_nocomposite` | 0.125 | 12 |
| `matplotlib/backends/backend_agg.py:RendererAgg.tostring_rgb` | 0.062 | 12 |
| `matplotlib/bezier.py:BezierSegment.<listcomp>` | 0.5 | 12 |
| `matplotlib/bezier.py:BezierSegment.__call__` | 0.5 | 12 |
| `matplotlib/bezier.py:BezierSegment.__init__` | 0.5 | 12 |
| `matplotlib/bezier.py:BezierSegment.axis_aligned_extrema` | 0.5 | 12 |
| `matplotlib/bezier.py:BezierSegment.control_points` | 0.438 | 12 |
| `matplotlib/bezier.py:BezierSegment.degree` | 0.938 | 12 |
| `matplotlib/bezier.py:BezierSegment.polynomial_coefficients` | 0.438 | 12 |
| `matplotlib/cbook.py:<dictcomp>` | 8.188 | 12 |
| `matplotlib/cbook.py:<lambda>` | 0.375 | 12 |
| `matplotlib/cbook.py:_get_data_path` | 0.125 | 12 |
| `matplotlib/cbook.py:_is_jax_array` | 0.5 | 12 |
| `matplotlib/cbook.py:_is_torch_array` | 0.5 | 12 |
| `matplotlib/cbook.py:_OrderedSet.__init__` | 0.062 | 12 |
| `matplotlib/cbook.py:_safe_first_finite` | 0.5 | 12 |
| `matplotlib/cbook.py:_setattr_cm` | 19.0 | 12 |
| `matplotlib/cbook.py:_str_equal` | 3.125 | 12 |
| `matplotlib/cbook.py:_StrongRef.__call__` | 0.062 | 12 |
| `matplotlib/cbook.py:_StrongRef.__eq__` | 0.125 | 12 |
| `matplotlib/cbook.py:_StrongRef.__hash__` | 1.688 | 12 |
| `matplotlib/cbook.py:_StrongRef.__init__` | 0.812 | 12 |
| `matplotlib/cbook.py:_to_unmasked_float_array` | 1.562 | 12 |
| `matplotlib/cbook.py:_unpack_to_numpy` | 0.5 | 12 |
| `matplotlib/cbook.py:_weak_or_strong_ref` | 0.938 | 12 |
| `matplotlib/cbook.py:CallbackRegistry.__init__` | 3.812 | 12 |
| `matplotlib/cbook.py:CallbackRegistry._connect_picklable` | 0.688 | 12 |
| `matplotlib/cbook.py:CallbackRegistry.connect` | 0.938 | 12 |
| `matplotlib/cbook.py:CallbackRegistry.disconnect` | 0.062 | 12 |
| `matplotlib/cbook.py:CallbackRegistry.process` | 15.0 | 12 |
| `matplotlib/cbook.py:Grouper.__init__` | 0.188 | 12 |
| `matplotlib/cbook.py:Grouper.get_siblings` | 1.812 | 12 |
| `matplotlib/cbook.py:is_math_text` | 1.125 | 12 |
| `matplotlib/cbook.py:normalize_kwargs` | 8.0 | 12 |
| `matplotlib/cbook.py:safe_isfinite` | 0.25 | 12 |
| `matplotlib/colors.py:_check_color_like` | 2.938 | 12 |
| `matplotlib/colors.py:_has_alpha_channel` | 0.375 | 12 |
| `matplotlib/colors.py:_is_nth_color` | 7.938 | 12 |
| `matplotlib/colors.py:is_color_like` | 2.938 | 12 |
| `matplotlib/colors.py:to_rgba` | 5.0 | 12 |
| `matplotlib/figure.py:<genexpr>` | 0.125 | 12 |
| `matplotlib/figure.py:<lambda>` | 0.125 | 12 |
| `matplotlib/figure.py:_AxesStack.__init__` | 0.062 | 12 |
| `matplotlib/figure.py:_AxesStack.add` | 0.062 | 12 |
| `matplotlib/figure.py:_AxesStack.as_list` | 0.188 | 12 |
| `matplotlib/figure.py:_AxesStack.bubble` | 0.062 | 12 |
| `matplotlib/figure.py:Axes._stale_figure_callback` | 1.25 | 12 |
| `matplotlib/figure.py:Figure.__init__` | 0.125 | 12 |
| `matplotlib/figure.py:Figure._add_axes_internal` | 0.062 | 12 |
| `matplotlib/figure.py:Figure._get_dpi` | 0.625 | 12 |
| `matplotlib/figure.py:Figure._get_draw_artists` | 0.062 | 12 |
| `matplotlib/figure.py:Figure._process_projection_requirements` | 0.062 | 12 |
| `matplotlib/figure.py:Figure._set_artist_props` | 0.062 | 12 |
| `matplotlib/figure.py:Figure._set_dpi` | 0.375 | 12 |
| `matplotlib/figure.py:Figure.add_axobserver` | 0.062 | 12 |
| `matplotlib/figure.py:Figure.add_subplot` | 0.062 | 12 |
| `matplotlib/figure.py:Figure.axes` | 0.188 | 12 |
| `matplotlib/figure.py:Figure.clear` | 0.125 | 12 |
| `matplotlib/figure.py:Figure.draw` | 0.062 | 12 |
| `matplotlib/figure.py:Figure.get_children` | 0.062 | 12 |
| `matplotlib/figure.py:Figure.get_layout_engine` | 0.062 | 12 |
| `matplotlib/figure.py:Figure.sca` | 0.062 | 12 |
| `matplotlib/figure.py:Figure.set_canvas` | 0.125 | 12 |
| `matplotlib/figure.py:Figure.set_layout_engine` | 0.062 | 12 |
| `matplotlib/figure.py:Rectangle._stale_figure_callback` | 0.125 | 12 |
| `matplotlib/font_manager.py:<genexpr>` | 0.75 | 12 |
| `matplotlib/font_manager.py:_from_any` | 1.438 | 12 |
| `matplotlib/font_manager.py:FontManager.findfont` | 0.125 | 12 |
| `matplotlib/font_manager.py:FontProperties.__eq__` | 0.125 | 12 |
| `matplotlib/font_manager.py:FontProperties.__hash__` | 0.375 | 12 |
| `matplotlib/font_manager.py:FontProperties.__init__` | 1.438 | 12 |
| `matplotlib/font_manager.py:FontProperties.copy` | 1.562 | 12 |
| `matplotlib/font_manager.py:FontProperties.get_family` | 0.375 | 12 |
| `matplotlib/font_manager.py:FontProperties.get_file` | 0.375 | 12 |
| `matplotlib/font_manager.py:FontProperties.get_math_fontfamily` | 0.375 | 12 |
| `matplotlib/font_manager.py:FontProperties.get_size` | 0.375 | 12 |
| `matplotlib/font_manager.py:FontProperties.get_stretch` | 0.375 | 12 |
| `matplotlib/font_manager.py:FontProperties.get_style` | 0.375 | 12 |
| `matplotlib/font_manager.py:FontProperties.get_variant` | 0.375 | 12 |
| `matplotlib/font_manager.py:FontProperties.get_weight` | 0.375 | 12 |
| `matplotlib/font_manager.py:FontProperties.set_family` | 2.188 | 12 |
| `matplotlib/font_manager.py:FontProperties.set_file` | 1.438 | 12 |
| `matplotlib/font_manager.py:FontProperties.set_math_fontfamily` | 1.438 | 12 |
| `matplotlib/font_manager.py:FontProperties.set_size` | 2.688 | 12 |
| `matplotlib/font_manager.py:FontProperties.set_stretch` | 1.438 | 12 |
| `matplotlib/font_manager.py:FontProperties.set_style` | 1.438 | 12 |
| `matplotlib/font_manager.py:FontProperties.set_variant` | 1.438 | 12 |
| `matplotlib/font_manager.py:FontProperties.set_weight` | 1.688 | 12 |
| `matplotlib/font_manager.py:get_default_size` | 1.312 | 12 |
| `matplotlib/gridspec.py:<listcomp>` | 0.125 | 12 |
| `matplotlib/gridspec.py:_check_gridspec_exists` | 0.062 | 12 |
| `matplotlib/gridspec.py:_from_subplot_args` | 0.062 | 12 |
| `matplotlib/gridspec.py:_normalize` | 0.062 | 12 |
| `matplotlib/gridspec.py:GridSpec.<dictcomp>` | 0.062 | 12 |
| `matplotlib/gridspec.py:GridSpec.__getitem__` | 0.062 | 12 |
| `matplotlib/gridspec.py:GridSpec.__init__` | 0.125 | 12 |
| `matplotlib/gridspec.py:GridSpec.get_geometry` | 0.188 | 12 |
| `matplotlib/gridspec.py:GridSpec.get_grid_positions` | 0.062 | 12 |
| `matplotlib/gridspec.py:GridSpec.get_subplot_params` | 0.062 | 12 |
| `matplotlib/gridspec.py:GridSpec.set_height_ratios` | 0.062 | 12 |
| `matplotlib/gridspec.py:GridSpec.set_width_ratios` | 0.062 | 12 |
| `matplotlib/gridspec.py:SubplotParams.__init__` | 0.062 | 12 |
| `matplotlib/gridspec.py:SubplotParams.update` | 0.125 | 12 |
| `matplotlib/gridspec.py:SubplotSpec.__init__` | 0.062 | 12 |
| `matplotlib/gridspec.py:SubplotSpec.get_gridspec` | 0.062 | 12 |
| `matplotlib/gridspec.py:SubplotSpec.get_position` | 0.062 | 12 |
| `matplotlib/gridspec.py:SubplotSpec.num2` | 0.125 | 12 |
| `matplotlib/hatch.py:_validate_hatch_pattern` | 0.438 | 12 |
| `matplotlib/image.py:<genexpr>` | 0.438 | 12 |
| `matplotlib/image.py:_draw_list_compositing_images` | 0.125 | 12 |
| `matplotlib/lines.py:_get_dash_pattern` | 1.562 | 12 |
| `matplotlib/lines.py:_scale_dashes` | 3.5 | 12 |
| `matplotlib/lines.py:Line2D.__init__` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D._set_markercolor` | 3.375 | 12 |
| `matplotlib/lines.py:Line2D.get_path` | 0.375 | 12 |
| `matplotlib/lines.py:Line2D.recache` | 0.375 | 12 |
| `matplotlib/lines.py:Line2D.set_antialiased` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_color` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_dash_capstyle` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_dash_joinstyle` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_data` | 2.25 | 12 |
| `matplotlib/lines.py:Line2D.set_drawstyle` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_gapcolor` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_linestyle` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_linewidth` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_marker` | 0.75 | 12 |
| `matplotlib/lines.py:Line2D.set_markeredgecolor` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_markeredgewidth` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_markerfacecolor` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_markerfacecoloralt` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_markersize` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_markevery` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_pickradius` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_solid_capstyle` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_solid_joinstyle` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_transform` | 1.125 | 12 |
| `matplotlib/lines.py:Line2D.set_xdata` | 2.812 | 12 |
| `matplotlib/lines.py:Line2D.set_ydata` | 2.812 | 12 |
| `matplotlib/markers.py:MarkerStyle.__init__` | 1.875 | 12 |
| `matplotlib/markers.py:MarkerStyle._recache` | 1.875 | 12 |
| `matplotlib/markers.py:MarkerStyle._set_fillstyle` | 1.875 | 12 |
| `matplotlib/markers.py:MarkerStyle._set_marker` | 1.875 | 12 |
| `matplotlib/markers.py:MarkerStyle._set_nothing` | 1.125 | 12 |
| `matplotlib/markers.py:MarkerStyle._set_tickdown` | 0.188 | 12 |
| `matplotlib/markers.py:MarkerStyle._set_tickleft` | 0.188 | 12 |
| `matplotlib/markers.py:MarkerStyle._set_tickright` | 0.188 | 12 |
| `matplotlib/markers.py:MarkerStyle._set_tickup` | 0.188 | 12 |
| `matplotlib/markers.py:MarkerStyle.get_fillstyle` | 0.75 | 12 |
| `matplotlib/mathtext.py:MathTextParser.__init__` | 0.125 | 12 |
| `matplotlib/patches.py:PathPatch.__init__` | 0.125 | 12 |
| `matplotlib/patches.py:PathPatch._draw_paths_with_artist_properties` | 0.062 | 12 |
| `matplotlib/patches.py:PathPatch._set_edgecolor` | 0.062 | 12 |
| `matplotlib/patches.py:PathPatch._set_facecolor` | 0.062 | 12 |
| `matplotlib/patches.py:PathPatch.draw` | 0.062 | 12 |
| `matplotlib/patches.py:PathPatch.get_patch_transform` | 0.125 | 12 |
| `matplotlib/patches.py:PathPatch.get_path` | 0.125 | 12 |
| `matplotlib/patches.py:PathPatch.get_transform` | 0.125 | 12 |
| `matplotlib/patches.py:PathPatch.set_antialiased` | 0.062 | 12 |
| `matplotlib/patches.py:PathPatch.set_capstyle` | 0.062 | 12 |
| `matplotlib/patches.py:PathPatch.set_edgecolor` | 0.062 | 12 |
| `matplotlib/patches.py:PathPatch.set_facecolor` | 0.062 | 12 |
| `matplotlib/patches.py:PathPatch.set_hatch` | 0.062 | 12 |
| `matplotlib/patches.py:PathPatch.set_joinstyle` | 0.062 | 12 |
| `matplotlib/patches.py:PathPatch.set_linestyle` | 0.062 | 12 |
| `matplotlib/patches.py:PathPatch.set_linewidth` | 0.125 | 12 |
| `matplotlib/patches.py:Rectangle.__init__` | 0.25 | 12 |
| `matplotlib/patches.py:Rectangle._convert_units` | 1.125 | 12 |
| `matplotlib/patches.py:Rectangle._draw_paths_with_artist_properties` | 0.062 | 12 |
| `matplotlib/patches.py:Rectangle._set_edgecolor` | 0.188 | 12 |
| `matplotlib/patches.py:Rectangle._set_facecolor` | 0.188 | 12 |
| `matplotlib/patches.py:Rectangle.draw` | 0.062 | 12 |
| `matplotlib/patches.py:Rectangle.get_bbox` | 1.0 | 12 |
| `matplotlib/patches.py:Rectangle.get_patch_transform` | 1.0 | 12 |
| `matplotlib/patches.py:Rectangle.get_path` | 0.062 | 12 |
| `matplotlib/patches.py:Rectangle.get_transform` | 1.0 | 12 |
| `matplotlib/patches.py:Rectangle.rotation_point` | 2.125 | 12 |
| `matplotlib/patches.py:Rectangle.set_antialiased` | 0.188 | 12 |
| `matplotlib/patches.py:Rectangle.set_capstyle` | 0.125 | 12 |
| `matplotlib/patches.py:Rectangle.set_edgecolor` | 0.188 | 12 |
| `matplotlib/patches.py:Rectangle.set_facecolor` | 0.188 | 12 |
| `matplotlib/patches.py:Rectangle.set_hatch` | 0.125 | 12 |
| `matplotlib/patches.py:Rectangle.set_joinstyle` | 0.125 | 12 |
| `matplotlib/patches.py:Rectangle.set_linestyle` | 0.125 | 12 |
| `matplotlib/patches.py:Rectangle.set_linewidth` | 0.188 | 12 |
| `matplotlib/patches.py:Spine.__init__` | 0.25 | 12 |
| `matplotlib/patches.py:Spine._set_edgecolor` | 0.5 | 12 |
| `matplotlib/patches.py:Spine._set_facecolor` | 0.5 | 12 |
| `matplotlib/patches.py:Spine.set_antialiased` | 0.25 | 12 |
| `matplotlib/patches.py:Spine.set_capstyle` | 0.5 | 12 |
| `matplotlib/patches.py:Spine.set_edgecolor` | 0.5 | 12 |
| `matplotlib/patches.py:Spine.set_facecolor` | 0.5 | 12 |
| `matplotlib/patches.py:Spine.set_hatch` | 0.25 | 12 |
| `matplotlib/patches.py:Spine.set_joinstyle` | 0.25 | 12 |
| `matplotlib/patches.py:Spine.set_linestyle` | 0.25 | 12 |
| `matplotlib/patches.py:Spine.set_linewidth` | 0.5 | 12 |
| `matplotlib/path.py:_fast_from_codes_and_verts` | 0.062 | 12 |
| `matplotlib/path.py:Path.__init__` | 0.75 | 12 |
| `matplotlib/path.py:Path.__len__` | 0.062 | 12 |
| `matplotlib/path.py:Path._update_values` | 0.75 | 12 |
| `matplotlib/path.py:Path.cleaned` | 0.062 | 12 |
| `matplotlib/path.py:Path.codes` | 0.312 | 12 |
| `matplotlib/path.py:Path.iter_bezier` | 0.562 | 12 |
| `matplotlib/path.py:Path.iter_segments` | 0.562 | 12 |
| `matplotlib/path.py:Path.should_simplify` | 0.25 | 12 |
| `matplotlib/path.py:Path.simplify_threshold` | 0.25 | 12 |
| `matplotlib/path.py:Path.vertices` | 0.562 | 12 |
| `matplotlib/path.py:unit_rectangle` | 0.062 | 12 |
| `matplotlib/projections/__init__.py:get_projection_class` | 0.062 | 12 |
| `matplotlib/projections/__init__.py:ProjectionRegistry.get_projection_class` | 0.062 | 12 |
| `matplotlib/pyplot.py:_auto_draw_if_interactive` | 1.312 | 12 |
| `matplotlib/pyplot.py:_get_backend_mod` | 0.188 | 12 |
| `matplotlib/pyplot.py:_warn_if_gui_out_of_main_thread` | 0.062 | 12 |
| `matplotlib/pyplot.py:close` | 0.062 | 12 |
| `matplotlib/pyplot.py:draw_if_interactive` | 0.062 | 12 |
| `matplotlib/pyplot.py:figure` | 0.062 | 12 |
| `matplotlib/pyplot.py:get_fignums` | 0.062 | 12 |
| `matplotlib/pyplot.py:new_figure_manager` | 0.062 | 12 |
| `matplotlib/rcsetup.py:validate_axisbelow` | 0.062 | 12 |
| `matplotlib/rcsetup.py:validate_bool` | 0.062 | 12 |
| `matplotlib/scale.py:LinearScale.__init__` | 0.125 | 12 |
| `matplotlib/scale.py:LinearScale.get_transform` | 0.125 | 12 |
| `matplotlib/scale.py:LinearScale.limit_range_for_scale` | 0.25 | 12 |
| `matplotlib/scale.py:LinearScale.set_default_locators_and_formatters` | 0.125 | 12 |
| `matplotlib/scale.py:scale_factory` | 0.125 | 12 |
| `matplotlib/spines.py:from_dict` | 0.062 | 12 |
| `matplotlib/spines.py:linear_spine` | 0.25 | 12 |
| `matplotlib/spines.py:Spine.__init__` | 0.25 | 12 |
| `matplotlib/spines.py:Spine._clear` | 0.25 | 12 |
| `matplotlib/spines.py:Spine._ensure_position_is_set` | 1.75 | 12 |
| `matplotlib/spines.py:Spine.get_spine_transform` | 1.75 | 12 |
| `matplotlib/spines.py:Spine.register_axis` | 0.25 | 12 |
| `matplotlib/spines.py:Spine.set_position` | 0.25 | 12 |
| `matplotlib/spines.py:Spines.__getattr__` | 1.75 | 12 |
| `matplotlib/spines.py:Spines.__getitem__` | 1.188 | 12 |
| `matplotlib/spines.py:Spines.__init__` | 0.062 | 12 |
| `matplotlib/spines.py:Spines.__iter__` | 0.25 | 12 |
| `matplotlib/spines.py:Spines.__len__` | 0.125 | 12 |
| `matplotlib/text.py:Text.__init__` | 1.188 | 12 |
| `matplotlib/text.py:Text._get_xy_display` | 0.188 | 12 |
| `matplotlib/text.py:Text._reset_visual_defaults` | 1.438 | 12 |
| `matplotlib/text.py:Text._update_clip_properties` | 0.188 | 12 |
| `matplotlib/text.py:Text.draw` | 0.188 | 12 |
| `matplotlib/text.py:Text.get_position` | 0.562 | 12 |
| `matplotlib/text.py:Text.get_text` | 0.562 | 12 |
| `matplotlib/text.py:Text.get_unitless_position` | 0.188 | 12 |
| `matplotlib/text.py:Text.get_window_extent` | 0.188 | 12 |
| `matplotlib/text.py:Text.set_antialiased` | 1.438 | 12 |
| `matplotlib/text.py:Text.set_clip_box` | 0.188 | 12 |
| `matplotlib/text.py:Text.set_color` | 1.812 | 12 |
| `matplotlib/text.py:Text.set_fontfamily` | 0.75 | 12 |
| `matplotlib/text.py:Text.set_fontproperties` | 1.438 | 12 |
| `matplotlib/text.py:Text.set_fontsize` | 1.25 | 12 |
| `matplotlib/text.py:Text.set_fontweight` | 0.25 | 12 |
| `matplotlib/text.py:Text.set_horizontalalignment` | 2.688 | 12 |
| `matplotlib/text.py:Text.set_linespacing` | 1.438 | 12 |
| `matplotlib/text.py:Text.set_parse_math` | 1.438 | 12 |
| `matplotlib/text.py:Text.set_position` | 0.375 | 12 |
| `matplotlib/text.py:Text.set_rotation` | 1.562 | 12 |
| `matplotlib/text.py:Text.set_rotation_mode` | 1.562 | 12 |
| `matplotlib/text.py:Text.set_text` | 1.438 | 12 |
| `matplotlib/text.py:Text.set_usetex` | 1.438 | 12 |
| `matplotlib/text.py:Text.set_verticalalignment` | 2.688 | 12 |
| `matplotlib/text.py:Text.set_wrap` | 1.438 | 12 |
| `matplotlib/text.py:Text.set_x` | 2.0 | 12 |
| `matplotlib/text.py:Text.set_y` | 2.0 | 12 |
| `matplotlib/text.py:Text.update` | 1.188 | 12 |
| `matplotlib/textpath.py:TextToPath.__init__` | 0.062 | 12 |
| `matplotlib/ticker.py:_staircase` | 0.125 | 12 |
| `matplotlib/ticker.py:_validate_steps` | 0.125 | 12 |
| `matplotlib/ticker.py:AutoLocator.__init__` | 0.25 | 12 |
| `matplotlib/ticker.py:AutoLocator.nonsingular` | 0.25 | 12 |
| `matplotlib/ticker.py:AutoLocator.set_axis` | 0.125 | 12 |
| `matplotlib/ticker.py:AutoLocator.set_params` | 0.125 | 12 |
| `matplotlib/ticker.py:NullFormatter._set_locator` | 0.125 | 12 |
| `matplotlib/ticker.py:NullFormatter.set_axis` | 0.125 | 12 |
| `matplotlib/ticker.py:NullLocator.set_axis` | 0.125 | 12 |
| `matplotlib/ticker.py:ScalarFormatter.__init__` | 0.125 | 12 |
| `matplotlib/ticker.py:ScalarFormatter.set_axis` | 0.125 | 12 |
| `matplotlib/ticker.py:ScalarFormatter.set_useLocale` | 0.125 | 12 |
| `matplotlib/ticker.py:ScalarFormatter.set_useMathText` | 0.125 | 12 |
| `matplotlib/ticker.py:ScalarFormatter.set_useOffset` | 0.125 | 12 |
| `matplotlib/transforms.py:<lambda>` | 1.0 | 12 |
| `matplotlib/transforms.py:Affine2D.__array__` | 0.125 | 12 |
| `matplotlib/transforms.py:Affine2D.__init__` | 7.125 | 12 |
| `matplotlib/transforms.py:Affine2D._invalidate_internal` | 5.812 | 12 |
| `matplotlib/transforms.py:Affine2D.get_affine` | 0.125 | 12 |
| `matplotlib/transforms.py:Affine2D.get_matrix` | 0.812 | 12 |
| `matplotlib/transforms.py:Affine2D.invalidate` | 5.812 | 12 |
| `matplotlib/transforms.py:Affine2D.rotate` | 1.0 | 12 |
| `matplotlib/transforms.py:Affine2D.rotate_deg` | 1.0 | 12 |
| `matplotlib/transforms.py:Affine2D.scale` | 2.812 | 12 |
| `matplotlib/transforms.py:Affine2D.transform` | 0.375 | 12 |
| `matplotlib/transforms.py:Affine2D.transform_affine` | 0.375 | 12 |
| `matplotlib/transforms.py:Affine2D.translate` | 2.0 | 12 |
| `matplotlib/transforms.py:Bbox.__init__` | 5.375 | 12 |
| `matplotlib/transforms.py:Bbox._invalidate_internal` | 0.438 | 12 |
| `matplotlib/transforms.py:Bbox.bounds` | 0.125 | 12 |
| `matplotlib/transforms.py:Bbox.frozen` | 0.375 | 12 |
| `matplotlib/transforms.py:Bbox.get_points` | 3.375 | 12 |
| `matplotlib/transforms.py:Bbox.height` | 0.062 | 12 |
| `matplotlib/transforms.py:Bbox.intervalx` | 0.188 | 12 |
| `matplotlib/transforms.py:Bbox.intervaly` | 0.188 | 12 |
| `matplotlib/transforms.py:Bbox.invalidate` | 0.438 | 12 |
| `matplotlib/transforms.py:Bbox.minpos` | 0.188 | 12 |
| `matplotlib/transforms.py:Bbox.minposx` | 0.125 | 12 |
| `matplotlib/transforms.py:Bbox.minposy` | 0.125 | 12 |
| `matplotlib/transforms.py:Bbox.set` | 0.25 | 12 |
| `matplotlib/transforms.py:Bbox.update_from_data_xy` | 0.062 | 12 |
| `matplotlib/transforms.py:Bbox.update_from_path` | 0.062 | 12 |
| `matplotlib/transforms.py:Bbox.width` | 0.062 | 12 |
| `matplotlib/transforms.py:Bbox.x0` | 1.0 | 12 |
| `matplotlib/transforms.py:Bbox.y0` | 1.0 | 12 |
| `matplotlib/transforms.py:Bbox.ymin` | 0.188 | 12 |
| `matplotlib/transforms.py:BboxTransformFrom.__add__` | 0.062 | 12 |
| `matplotlib/transforms.py:BboxTransformFrom.__init__` | 0.188 | 12 |
| `matplotlib/transforms.py:BboxTransformFrom.get_affine` | 0.062 | 12 |
| `matplotlib/transforms.py:BboxTransformFrom.get_matrix` | 0.062 | 12 |
| `matplotlib/transforms.py:BboxTransformFrom.set_children` | 0.062 | 12 |
| `matplotlib/transforms.py:BboxTransformTo.__add__` | 1.188 | 12 |
| `matplotlib/transforms.py:BboxTransformTo.__init__` | 3.375 | 12 |
| `matplotlib/transforms.py:BboxTransformTo.get_affine` | 0.5 | 12 |
| `matplotlib/transforms.py:BboxTransformTo.get_matrix` | 0.562 | 12 |
| `matplotlib/transforms.py:BboxTransformTo.set_children` | 1.125 | 12 |
| `matplotlib/transforms.py:BboxTransformTo.transform` | 0.062 | 12 |
| `matplotlib/transforms.py:BboxTransformTo.transform_affine` | 0.062 | 12 |
| `matplotlib/transforms.py:blended_transform_factory` | 0.688 | 12 |
| `matplotlib/transforms.py:BlendedAffine2D.__eq__` | 0.062 | 12 |
| `matplotlib/transforms.py:BlendedAffine2D.__init__` | 2.25 | 12 |
| `matplotlib/transforms.py:BlendedAffine2D.get_affine` | 0.062 | 12 |
| `matplotlib/transforms.py:BlendedAffine2D.get_matrix` | 0.188 | 12 |
| `matplotlib/transforms.py:BlendedAffine2D.set_children` | 0.562 | 12 |
| `matplotlib/transforms.py:BlendedAffine2D.transform` | 0.062 | 12 |
| `matplotlib/transforms.py:BlendedAffine2D.transform_affine` | 0.062 | 12 |
| `matplotlib/transforms.py:BlendedGenericTransform.__add__` | 0.75 | 12 |
| `matplotlib/transforms.py:BlendedGenericTransform.__init__` | 0.25 | 12 |
| `matplotlib/transforms.py:BlendedGenericTransform._invalidate_internal` | 0.25 | 12 |
| `matplotlib/transforms.py:BlendedGenericTransform.set_children` | 0.125 | 12 |
| `matplotlib/transforms.py:composite_transform_factory` | 3.25 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform.<lambda>` | 0.375 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform.__add__` | 1.0 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform.__eq__` | 0.188 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform.__init__` | 6.25 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform.__sub__` | 0.062 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform._invalidate_internal` | 3.25 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform._iter_break_from_left_to_right` | 0.125 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform.contains_branch_seperately` | 0.062 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform.get_affine` | 0.562 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform.set_children` | 3.125 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform.transform` | 0.25 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform.transform_affine` | 0.25 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform.transform_non_affine` | 0.25 | 12 |
| `matplotlib/transforms.py:CompositeGenericTransform.transform_path_non_affine` | 0.125 | 12 |
| `matplotlib/transforms.py:from_bounds` | 0.312 | 12 |
| `matplotlib/transforms.py:from_extents` | 1.375 | 12 |
| `matplotlib/transforms.py:IdentityTransform.__add__` | 0.125 | 12 |
| `matplotlib/transforms.py:IdentityTransform.__eq__` | 0.188 | 12 |
| `matplotlib/transforms.py:IdentityTransform.__init__` | 6.125 | 12 |
| `matplotlib/transforms.py:IdentityTransform.get_matrix` | 1.0 | 12 |
| `matplotlib/transforms.py:IdentityTransform.is_separable` | 0.625 | 12 |
| `matplotlib/transforms.py:IdentityTransform.transform` | 0.062 | 12 |
| `matplotlib/transforms.py:nonsingular` | 0.25 | 12 |
| `matplotlib/transforms.py:null` | 0.062 | 12 |
| `matplotlib/transforms.py:ScaledTranslation.__init__` | 2.438 | 12 |
| `matplotlib/transforms.py:ScaledTranslation.get_affine` | 0.188 | 12 |
| `matplotlib/transforms.py:ScaledTranslation.get_matrix` | 0.188 | 12 |
| `matplotlib/transforms.py:ScaledTranslation.set_children` | 0.812 | 12 |
| `matplotlib/transforms.py:TransformedBbox.__array__` | 0.062 | 12 |
| `matplotlib/transforms.py:TransformedBbox.__init__` | 2.25 | 12 |
| `matplotlib/transforms.py:TransformedBbox._invalidate_internal` | 0.188 | 12 |
| `matplotlib/transforms.py:TransformedBbox.bounds` | 0.188 | 12 |
| `matplotlib/transforms.py:TransformedBbox.get_points` | 0.562 | 12 |
| `matplotlib/transforms.py:TransformedBbox.max` | 0.062 | 12 |
| `matplotlib/transforms.py:TransformedBbox.set_children` | 1.125 | 12 |
| `matplotlib/transforms.py:TransformedBbox.size` | 0.062 | 12 |
| `matplotlib/transforms.py:TransformedBbox.ymax` | 0.188 | 12 |
| `matplotlib/transforms.py:TransformWrapper.<lambda>` | 0.75 | 12 |
| `matplotlib/transforms.py:TransformWrapper.__add__` | 0.125 | 12 |
| `matplotlib/transforms.py:TransformWrapper.__eq__` | 0.062 | 12 |
| `matplotlib/transforms.py:TransformWrapper.__init__` | 0.25 | 12 |
| `matplotlib/transforms.py:TransformWrapper._invalidate_internal` | 0.25 | 12 |
| `matplotlib/transforms.py:TransformWrapper._iter_break_from_left_to_right` | 0.125 | 12 |
| `matplotlib/transforms.py:TransformWrapper.invalidate` | 0.25 | 12 |
| `matplotlib/transforms.py:TransformWrapper.set` | 0.188 | 12 |
| `matplotlib/transforms.py:TransformWrapper.set_children` | 0.188 | 12 |
| `matplotlib/transforms.py:unit` | 1.062 | 12 |
| `matplotlib/units.py:_is_natively_supported` | 0.875 | 12 |
| `matplotlib/units.py:Registry.get_converter` | 0.5 | 12 |
| `matplotlib/widgets.py:LockDraw.__init__` | 0.125 | 12 |
| `namedtuple__XYPair.<lambda>` | 3.375 | 12 |
| `numpy.any` | 0.438 | 12 |
| `numpy.append` | 0.875 | 12 |
| `numpy.arange` | 1.812 | 12 |
| `numpy.array` | 1.312 | 12 |
| `numpy.asanyarray` | 0.312 | 12 |
| `numpy.asarray` | 8.188 | 12 |
| `numpy.broadcast_arrays` | 0.375 | 12 |
| `numpy.clip` | 13.052 | 7 |
| `numpy.column_stack` | 0.5 | 12 |
| `numpy.core.getlimits.tiny` | 0.25 | 12 |
| `numpy.core.multiarray.concatenate` | 1.0 | 12 |
| `numpy.core.multiarray.dot` | 0.562 | 12 |
| `numpy.core.multiarray.unravel_index` | 0.062 | 12 |
| `numpy.core.multiarray.where` | 0.062 | 12 |
| `numpy.cumsum` | 0.125 | 12 |
| `numpy.diff` | 0.125 | 12 |
| `numpy.expand_dims` | 1.0 | 12 |
| `numpy.frombuffer` | 1.062 | 12 |
| `numpy.full` | 0.062 | 12 |
| `numpy.full_like` | 0.875 | 12 |
| `numpy.isreal` | 0.438 | 12 |
| `numpy.iterable` | 8.875 | 12 |
| `numpy.lib.function_base.__call__` | 0.875 | 12 |
| `numpy.linspace` | 0.062 | 12 |
| `numpy.ma.core.filled` | 0.25 | 12 |
| `numpy.max` | 0.5 | 12 |
| `numpy.min` | 0.438 | 12 |
| `numpy.ndarray.all` | 0.25 | 12 |
| `numpy.ndarray.any` | 0.062 | 12 |
| `numpy.ndarray.astype` | 7.026 | 12 |
| `numpy.ndarray.copy` | 8.188 | 12 |
| `numpy.ndarray.max` | 0.125 | 12 |
| `numpy.ndarray.min` | 0.125 | 12 |
| `numpy.ndarray.ravel` | 0.75 | 12 |
| `numpy.ndarray.reshape` | 0.625 | 12 |
| `numpy.ndarray.take` | 0.062 | 12 |
| `numpy.ndarray.tobytes` | 0.062 | 12 |
| `numpy.ndarray.tolist` | 1.0 | 12 |
| `numpy.random.mtrand.RandomState.normal` | 13.406 | 7 |
| `numpy.random.mtrand.RandomState.random` | 0.062 | 12 |
| `numpy.random.mtrand.RandomState.uniform` | 0.479 | 12 |
| `numpy.real` | 0.438 | 12 |
| `numpy.reshape` | 1.375 | 12 |
| `numpy.roots` | 0.875 | 12 |
| `numpy.stack` | 0.188 | 12 |
| `numpy.ufunc.outer` | 1.0 | 12 |
| `numpy.vstack` | 0.062 | 12 |
| `numpy.zeros` | 6.589 | 12 |
| `PIL.Image.convert` | 6.589 | 12 |
| `PIL.Image.crop` | 0.062 | 12 |
| `PIL.Image.fromarray` | 7.651 | 12 |
| `PIL.Image.paste` | 6.589 | 12 |
| `PIL.Image.size` | 19.766 | 12 |
| `PIL.Image.transpose` | 0.25 | 3 |
| `posixpath.join` | 1.0 | 12 |
| `random.randint` | 0.438 | 12 |
| `random.Random.random` | 0.125 | 12 |
| `random.sample` | 0.062 | 12 |
| `random.uniform` | 0.062 | 12 |
| `re.match` | 0.75 | 12 |
| `re.Pattern.match` | 7.938 | 12 |
| `torch.from_numpy` | 0.125 | 12 |
| `torch.Tensor.contiguous` | 0.125 | 12 |
| `torch.Tensor.div` | 0.125 | 12 |
| `torch.Tensor.float` | 0.125 | 12 |
| `torch.Tensor.permute` | 0.125 | 12 |
| `torchvision.transforms.transforms.__call__` | 0.125 | 12 |
| `typing.cast` | 0.25 | 12 |
| `utils/file_client.py:FileClient.get` | 1.0 | 12 |
| `utils/file_client.py:HardDiskBackend.get` | 1.0 | 12 |
| `utils/img_util.py:imfrombytes` | 1.0 | 12 |
| `weakref.get` | 3.625 | 12 |

</details>

### How the profile was taken

|  | Value | Name in the record |
|---|---|---|
| random seed DDC fixed | 0 | `probe.seed` |
| frames per item DDC asked for | 5 | `probe.requested_frames` |
| items asked for, to read the frame window | 8 | `probe.window_draws` |
| items asked for, to record the operations | 12 | `probe.operator_draws` |
| items asked for, to see where the input comes from | 8 | `probe.input_source_draws` |
| picture used to read sizes, values and colour | 100 frames, 512x512 signature | `probe.stream_fixture` |
| proportions of the pictures used to see crop, resize or stretch | ["480x854", "480x640", "480x480", "640x480", "854x480"] | `probe.content_sources` |

## About this record

|  | Value | What it is |
|---|---|---|
| Requirements judged | the requirements of the project's configuration | where the requirements come from |
| Written on | 2026-12-02T14:11:26.892624+00:00 | date and time of the run, in universal time (UTC) |
| Record format | treatment-certificate/1.3 | the name of the format of the JSON record, so that programs can read it |
| Note 1 | command: python -m treatment_identity.wizard --cwd /path/to/zProPainter --answers /home/laura/02ImproveData/git… | the command that wrote this record |
| Note 2 | run from: /path/to/zProPainter | the folder it was run from |

## The computer it ran on

The versions of Python and of the packages that read the pictures. A computer with other versions may read some pictures differently.

|  |  |
|---|---|
| Python | 3.10.14 |
| system | Linux-7.0.0-38-generic-x86_64-with-glibc2.43 |
| numpy | 1.26.4 |
| torch | 2.1.2 |
| torchvision | 0.16.2 |
| opencv-python | 4.10.0.84 |
| albumentations | 2.0.8 |
| scipy | 1.14.1 |
| Pillow | 9.5.0 |
| scikit-image | 0.24.0 |
| treatment-identity | 1.17.1 (git 8885765c2a95) |

## How to run this again

From the folder `/path/to/zProPainter`:

```bash
python -m treatment_identity.wizard --cwd /path/to/zProPainter --answers /home/laura/02ImproveData/github/treatment-identity/studies/loaders/propainter/results/rerun_1.17.1/wizard/answers.json --out /home/laura/02ImproveData/github/treatment-identity/studies/loaders/propainter/results/rerun_1.17.1/wizard --follow-config -- python train.py -c configs/train_propainter.json
```

With the same version of DDC: `pip install "git+https://github.com/uselessai/treatment-identity.git@v1.17.1"`.
Every command has `--help` with examples (`python -m treatment_identity --help`).

## How to read the statuses

| Status | Meaning |
|---|---|
| ✅ PASS | the delivery met the declared requirement |
| ❌ FAIL | the delivery contradicts the declared requirement |
| ⚠️ UNDECL | no requirement was declared: the observation is reported without a verdict |
| ➖ N/A | the contract states that this check does not apply to this loader |
| ⏭️ SKIP | a requirement was declared, but DDC could not obtain the observation it needs |
