# CaptchaOCR-500K

A large-scale CAPTCHA OCR dataset containing 500,000 CAPTCHA images for Optical Character Recognition (OCR) research and model training.

## Dataset Statistics

| Split      | Samples |
| ---------- | ------: |
| Train      | 450,000 |
| Validation |  25,000 |
| Test       |  25,000 |
| Total      | 500,000 |

## Features

* CAPTCHA image
* Ground truth text label

## Hugging Face Dataset

https://huggingface.co/datasets/AvinashRicky/CaptchaOCR-500K

## Quick Start

```python
from datasets import load_dataset

ds = load_dataset("AvinashRicky/CaptchaOCR-500K")

print(ds)
print(ds["train"][0])
```

## Example

```python
{
    "text": "n89nf",
    "image": <PIL.Image>
}
```

## Applications

* OCR
* CAPTCHA Recognition
* Computer Vision
* Image-to-Text Models

## License

MIT
