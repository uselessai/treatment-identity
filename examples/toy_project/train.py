"""Training script of the toy project:  python train.py -opt options.yml

It reads its configuration, builds the training loader, a tiny model and an
optimiser, and trains for a few steps on the CPU. The DDC wizard runs exactly
this command and stops it when the training DataLoader is created, before any
step; run it yourself to see that the project works on its own.
"""
import argparse

import torch
import yaml
from torch.utils.data import DataLoader

from data import ClipDataset


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-opt", required=True, help="path to the YAML options")
    args = ap.parse_args()
    with open(args.opt) as f:
        opt = yaml.safe_load(f)

    train_set = ClipDataset(opt["datasets"]["train"])
    train_loader = DataLoader(train_set, batch_size=opt["train"]["batch_size"], shuffle=True)

    # a model that maps every frame of the input to a restored frame
    model = torch.nn.Sequential(torch.nn.Conv2d(3, 16, 3, padding=1), torch.nn.ReLU(),
                                torch.nn.Conv2d(16, 3, 3, padding=1))
    optim = torch.optim.Adam(model.parameters(), lr=opt["train"]["lr"])
    for step in range(opt["train"]["steps"]):
        for batch in train_loader:
            lq, gt = batch["lq"].flatten(0, 1), batch["gt"].flatten(0, 1)
            loss = torch.nn.functional.l1_loss(model(lq), gt)
            optim.zero_grad()
            loss.backward()
            optim.step()
        print(f"step {step}: L1 {loss.item():.4f}")


if __name__ == "__main__":
    main()
