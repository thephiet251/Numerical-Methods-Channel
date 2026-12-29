# Numerical Methods, Step by Step

Source code for the YouTube channel **Numerical Methods, Step by Step**. Each video works through one problem and shows what every step does. Finished videos are stored under [Releases](../../releases).

## Lessons

### Chapter 1: Nonlinear equations

| Lesson | Topic | Source | YouTube text |
|---|---|---|---|
| 1.7 | Newton's method: which end do you start from? | [bai1_7.py](chuong1/bai1_7.py) | [bai1_7.md](chuong1/bai1_7.md) |

## Rendering

You need Python 3.11 or later, [Manim](https://docs.manim.community/en/stable/installation.html) and LaTeX.

```bash
pip install -r requirements.txt

# Download the English voice (about 350 MB)
G=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
mkdir -p assets/kokoro
curl -L -o assets/kokoro/kokoro-v1.0.onnx $G/kokoro-v1.0.onnx
curl -L -o assets/kokoro/voices-v1.0.bin $G/voices-v1.0.bin

python dung.py 1.7            # video, subtitles, thumbnail, YouTube text
python dung.py 1.7 --nhap     # quick 480p preview
```

Output goes to `media/ra/`.

## Credits

- Voice: [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M), voice am_michael, Apache 2.0
- Font: Be Vietnam Pro, [OFL](assets/fonts/OFL.txt)
