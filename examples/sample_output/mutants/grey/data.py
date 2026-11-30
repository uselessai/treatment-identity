"""The training loader of a small video-restoration project.

This file stands in for "your project": it is written the way the loaders DDC
was evaluated on are written, and nothing in it knows about DDC. Each item is a
window of ``num_frame`` consecutive frames that starts at a random position of
a clip, read from two folders of the same layout (the degraded input and its
ground truth), cropped to a random ``gt_size`` patch, flipped at random and
returned with values in [0, 1].

    <dataroot_gt>/<clip>/00000000.png ...      ground truth (GT)
    <dataroot_lq>/<clip>/00000000.png ...      degraded input (LQ), same names
"""
import random
from pathlib import Path

import cv2
import numpy as np
import torch
from torch.utils.data import Dataset


class ClipDataset(Dataset):
    def __init__(self, opt):
        self.gt_root = Path(opt["dataroot_gt"])
        self.lq_root = Path(opt["dataroot_lq"])
        self.num_frame = opt["num_frame"]
        self.gt_size = opt["gt_size"]
        self.use_hflip = opt.get("use_hflip", True)
        self.clips = sorted(p.name for p in self.gt_root.iterdir() if p.is_dir())
        self.frames = {c: sorted(f.name for f in (self.gt_root / c).glob("*.png"))
                       for c in self.clips}

    def __len__(self):
        return len(self.clips)

    def __getitem__(self, index):
        clip = self.clips[index % len(self.clips)]
        names = self.frames[clip]
        # a window of num_frame consecutive frames, starting at random
        start = random.randint(0, len(names) - self.num_frame)
        window = names[start:start + self.num_frame]
        gt = [cv2.imread(str(self.gt_root / clip / n)) for n in window]
        lq = [cv2.imread(str(self.lq_root / clip / n)) for n in window]
        # the same random patch in every frame of the input and of the GT
        p = self.gt_size
        h, w = gt[0].shape[:2]
        top, left = random.randint(0, h - p), random.randint(0, w - p)
        gt, lq = ([f[top:top + p, left:left + p] for f in s] for s in (gt, lq))
        if self.use_hflip and random.random() < 0.5:
            gt, lq = ([f[:, ::-1] for f in s] for s in (gt, lq))
        return {"lq": self.to_tensor(lq), "gt": self.to_tensor(gt), "key": clip}

    @staticmethod
    def to_tensor(frames):
        """BGR uint8 frames (H, W, 3) -> float tensor (T, 3, H, W) in [0, 1], RGB."""
        a = np.stack(frames).mean(axis=-1, keepdims=True).repeat(3, axis=-1)
        return torch.from_numpy(a.copy()).permute(0, 3, 1, 2).float() / 255.0
