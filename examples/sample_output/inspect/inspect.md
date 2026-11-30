# What `toy_project.ClipDataset` delivered, and what DDC read

Each section runs the loader on one DDC fixture, with the seed the profile uses, saves the delivered images and shows next to them the value DDC reads with its own functions. Images are only scaled for display; the numbers are read from the delivered arrays.

## 1. Frame window

Fixture: a clip of 128 frames where every pixel of frame *i* has value *i* (shown here 2x brighter). DDC reads each delivered frame back to its number.

| Draw | Delivered ground-truth frames | Frame numbers DDC reads |
|---|---|---|
| 1 | ![draw 1](window_0.png) | `[108, 109, 110, 111, 112]` |
| 2 | ![draw 2](window_1.png) | `[123, 124, 125, 126, 127]` |
| 3 | ![draw 3](window_2.png) | `[106, 107, 108, 109, 110]` |
| 4 | ![draw 4](window_3.png) | `[114, 115, 116, 117, 118]` |
| 5 | ![draw 5](window_4.png) | `[96, 97, 98, 99, 100]` |
| 6 | ![draw 6](window_5.png) | `[68, 69, 70, 71, 72]` |
| 7 | ![draw 7](window_6.png) | `[9, 10, 11, 12, 13]` |
| 8 | ![draw 8](window_7.png) | `[45, 46, 47, 48, 49]` |

Distinct windows in 8 draws: **8**. The profile says: *5 frame(s) per item; 8 distinct windows over 8 draws*.

## 2. Input source: read from disk, or made by the loader?

Fixture: a checkerboard stored as the degraded input, a flat grey stored as the ground truth. No degradation of the grey can produce the checkerboard, so if it comes back, the loader read the stored input.

| Stored input | Stored ground truth | Input delivered (draw 1) |
|---|---|---|
| ![](input_stored_lq.png) | ![](input_stored_gt.png) | ![](input_delivered.png) |

Checkerboard score DDC reads in each of the 8 draws (share of pure black plus pure white pixels; 1 = the checkerboard came back): `[1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0]`. The profile says: *the stored checkerboard was delivered in all 8 draws*.

## 3. Content scale: crop, rescale, reshape or turn?

Fixture: bars that repeat with a known period across and down, drawn at five proportions and four bar sizes (6/10, 12/20, 24/40 and 40/60 pixels). As the profile does, the smallest size whose pattern can be measured in the delivery is used. DDC divides the period it measures by the one drawn: 1 and 1 is a crop, equal values a rescale, different values a reshape.

| Stored (H × W) | Stored | Delivered | Delivered (H × W) | Bars used | Scale across | Scale down | Turned | Profile reading |
|---|---|---|---|---|---|---|---|---|
| 480 × 854 | ![](content_w169_stored.png) | ![](content_w169_delivered.png) | 128 × 128 | 6 / 10 px | 1.00 | 1.00 | 0° | 1.0106 / 0.9861 |
| 480 × 640 | ![](content_w43_stored.png) | ![](content_w43_delivered.png) | 128 × 128 | 6 / 10 px | 1.00 | 1.00 | 0° | 1.0106 / 0.9861 |
| 480 × 480 | ![](content_w11_stored.png) | ![](content_w11_delivered.png) | 128 × 128 | 6 / 10 px | 1.00 | 1.00 | 0° | 1.0113 / 0.9861 |
| 640 × 480 | ![](content_w34_stored.png) | ![](content_w34_delivered.png) | 128 × 128 | 6 / 10 px | 1.00 | 1.00 | 0° | 1.0113 / 0.9861 |
| 854 × 480 | ![](content_w916_stored.png) | ![](content_w916_delivered.png) | 128 × 128 | 6 / 10 px | 1.00 | 1.00 | 0° | 1.0106 / 0.9861 |

The profile says: **crop**, *the content arrives at its original scale: the loader crops it or passes it through whole*.

## 4. Values and channels

Fixture: every crop holds pure 0 and pure 255 pixels, and each channel carries its own pattern. The range is read on the raw delivered values; the channels are compared pairwise.

| Delivered ground truth | Channel 1 | Channel 2 | Channel 3 |
|---|---|---|---|
| ![](stream_delivered.png) | ![](stream_channel_1.png) | ![](stream_channel_2.png) | ![](stream_channel_3.png) |

Raw values delivered: from **0** to **1**. Mean difference between channels (0-255 scale): `[48.0, 63.8, 103.8]` (0 = identical channels). The profile says: `{'full_shape': [5, 3, 128, 128], 'shape': [128, 128, 3], 'frames': 5, 'range': [0.0, 1.0], 'channels': 3, 'identical_channels': False}`.

