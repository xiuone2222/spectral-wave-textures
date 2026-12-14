# Generate periodic wave textures with Fourier filtering

White noise is filtered in Fourier space to favour longer directional crests. The output is a texture, not a fluid simulation. The checked-in PNG is a display conversion of the PPM.

![Generated preview](sample.png)

## Run

Python 3.10+; no GPU or external model weights required.

```sh
python -m pip install -r requirements.txt
python generate.py --seed 42 --output waves.ppm
python -m unittest -v
```

This educational implementation was prepared with AI assistance and uses no private training data. MIT licensed.
