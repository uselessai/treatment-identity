# One folder per architecture

Each folder holds everything about one loader of the article's studies:

```
<loader>/
  README.md             its page: what it must deliver, how DDC was connected, the commands, the results
  contract.yml          what it must deliver (when a contract was written)
  answers.wizard.json   the answers the wizard used
  results/              what DDC wrote: profiles and certificates (JSON), with their reports (.md, .checks.csv)
```

How to write a contract: [docs/CONTRACTS.md](../../docs/CONTRACTS.md).

| Loader | Project | Study | Task | Contract | Study 4 | Study 5 |
|---|---|---|---|---|---|---|
| [kair_video](kair_video/README.md) | KAIR | 3 | Video super-resolution | — | — | ✅ PASS |
| [kair_blindsr](kair_blindsr/README.md) | KAIR | 3, 4 | Blind image super-resolution | [✅](kair_blindsr/contract.yml) | — | ❌ FAIL |
| [uformer](uformer/README.md) | Uformer | 3 | Image restoration | — | — | ✅ PASS |
| [mprnet](mprnet/README.md) | MPRNet | 3 | Image restoration | — | — | ✅ PASS |
| [zerodce](zerodce/README.md) | Zero-DCE | 3, 4 | Low-light enhancement | — | — | ➖ INCONCLUSIVE |
| [mmagic](mmagic/README.md) | MMagic | 3 | Video super-resolution | — | — | ✅ PASS |
| [pix2pix_colorization](pix2pix_colorization/README.md) | pix2pix | 3 | Colourisation | — | — | ➖ INCONCLUSIVE |
| [restormer](restormer/README.md) | Restormer | 3 | Image restoration | — | — | ✅ PASS |
| [ddcolor_lab](ddcolor_lab/README.md) | DDColor | 3, 4 | Colourisation | — | — | ❌ FAIL |
| [basicsr_reds](basicsr_reds/README.md) | BasicSR | 3 | Video super-resolution | — | — | ✅ PASS |
| [diffueraser](diffueraser/README.md) | DiffuEraser | 3 | Video inpainting | — | — | ✅ PASS |
| [e2fgvi](e2fgvi/README.md) | E2FGVI | 3 | Video inpainting | — | — | ➖ INCONCLUSIVE |
| [gfpgan](gfpgan/README.md) | GFPGAN | 3, 4 | Face restoration | [✅](gfpgan/contract.yml) | — | ❌ FAIL |
| [lama](lama/README.md) | LaMa | 3, 4 | Image inpainting | [✅](lama/contract.yml) | — | ❌ FAIL |
| [propainter](propainter/README.md) | ProPainter | 3 | Video inpainting | — | — | ➖ INCONCLUSIVE |
| [vrt](vrt/README.md) | VRT | 3 | Video super-resolution (KAIR's loader) | — | — | ✅ PASS |
| [rtn](rtn/README.md) | RTN | 4 | Old-film restoration | [✅](rtn/contract.yml) | ❌ FAIL | ❌ FAIL |
| [rrtn](rrtn/README.md) | RRTN | 4 | Old-film restoration | [✅](rrtn/contract.yml) | ❌ FAIL | ❌ FAIL |
| [mambaofr](mambaofr/README.md) | MambaOFR | 4 | Old-film restoration | [✅](mambaofr/contract.yml) | ❌ FAIL | ❌ FAIL |
| [mgfrofr](mgfrofr/README.md) | MgfrOFR | 4 | Old-film restoration | [✅](mgfrofr/contract.yml) | ❌ FAIL | — |
| [nafnet](nafnet/README.md) | NAFNet | 5 (held out) | Image restoration | — | — | ✅ PASS |
| [realesrgan](realesrgan/README.md) | Real-ESRGAN | 5 (held out) | Blind super-resolution | — | — | ❌ FAIL |
| [codeformer](codeformer/README.md) | CodeFormer | 5 (held out) | Face restoration | — | — | ❌ FAIL |
| [retinexformer](retinexformer/README.md) | Retinexformer | 5 (held out) | Low-light enhancement | — | — | ✅ PASS |
| [hat](hat/README.md) | HAT | 5 (held out) | Image super-resolution | — | — | ✅ PASS |
| [edsr](edsr/README.md) | EDSR | 5 (held out) | Image super-resolution | — | — | ❌ FAIL |
| [edsr_img](edsr_img/README.md) | EDSR | 5 (held out) | Image super-resolution, images read on demand | — | — | ⏭️ PARTIAL |
| [mimounet](mimounet/README.md) | MIMO-UNet | 5 (held out) | Deblurring | — | — | ➖ INCONCLUSIVE |
| [srcnn](srcnn/README.md) | SRCNN | 5 (held out) | Image super-resolution | — | — | — |
