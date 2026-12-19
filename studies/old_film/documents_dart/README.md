# Documents inspected for DART (Study 4)

The publication and the two README files at the audited commits, searched for
any statement that the training target is transformed (`sharpen*`,
`unsharp*`, `USM`) and for how inputs and targets are produced.

- arXiv:2607.21219 (https://arxiv.org/abs/2607.21219): M. Jastrzębski,
  W. Kozłowski, K. Adamczewski, *DART: A Degradation-Aware Recurrent
  Transformer for Archival Film Restoration*. Neither the PDF nor the text
  extracted from it (`mutool draw -F txt`) is redistributed; the SHA-256 of
  both, `dart_arxiv_2607.21219.pdf` and `dart_arxiv_2607.21219.txt`, are in
  `SHA256SUMS`, so a copy downloaded from arXiv can be checked.
- `dart_README.md`: DART at commit e17b95cee2c2.
- `absolutedegradation_README.md`: AbsoluteDegradation v1.0.0 (da0ad0a59585).

Result: "sharpen" appears only for a perceptual loss and for other methods'
outputs; no document states that the target is sharpened. The
AbsoluteDegradation README states that "Inputs and targets are grayscale".
