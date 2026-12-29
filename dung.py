"""Dựng một hay nhiều bài: python dung.py 1.1 3.2   (thêm --nhap để xem thử nhanh)

Kết quả trong media/ra/: video .mp4, phụ đề .srt, ảnh bìa .png, nội dung YouTube .md
"""
import importlib.util
import os
import shutil
import subprocess
import sys
from pathlib import Path

GOC = Path(__file__).resolve().parent
RA = GOC / "media/ra"


def nap(ma):
    c, b = ma.split(".")
    f = GOC / f"chuong{c}/bai{c}_{b}.py"
    spec = importlib.util.spec_from_file_location(f.stem, f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m, f


def soat_tieng(ma, s):
    """Báo khi video có đoạn câm dài hoặc tiếng hết sớm hơn phụ đề."""
    f = RA / f"{ma}.mp4"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-vn", "-i", str(f), "-af",
                        "silencedetect=n=-50dB:d=2.5", "-f", "null", "-"], capture_output=True, text=True).stderr
    for d in r.splitlines():
        if "silence_duration" in d:
            print(f"!! {ma}: đoạn câm {d.split(']')[-1].strip()}")
    a = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=duration",
                        "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout
    if abs(float(a) - max(c[1] for c in s.phu_de)) > 1:
        print(f"!! {ma}: tiếng dài {float(a):.1f}s, phụ đề hết ở {max(c[1] for c in s.phu_de):.1f}s")


def dung(ma, nhap):
    sys.path.insert(0, str(GOC))
    from manim import tempconfig
    m, f = nap(ma)
    tt, lop = m.THONG_TIN, getattr(m, "Bai" + ma.replace(".", "_"))
    tam = GOC / "media/tam" / ma
    chung = dict(media_dir=str(tam), progress_bar="none", verbosity="ERROR", background_color="#FBFAF4")
    # Không dùng cache: cảnh lấy lại từ cache làm Manim bỏ qua add_sound, video bị câm ở cảnh đó
    co = dict(pixel_width=1920, pixel_height=1080, frame_rate=30, disable_caching=True)
    RA.mkdir(parents=True, exist_ok=True)
    if nhap:  # không đọc, không quay: chỉ chụp khung cuối của mỗi cảnh thành một tờ ảnh
        from PIL import Image
        with tempconfig({**chung, "pixel_width": 854, "pixel_height": 480, "frame_rate": 2, "dry_run": True}):
            s = lop()
            s.chup, s.doc = [], lambda c: (None, len(c) / 15.5)
            s.renderer.skip_animations = s.renderer._original_skipping_status = True
            s.render()
        n = len(s.chup)
        to = Image.new("RGB", (3 * 640, -(-n // 3) * 360))
        for k, a in enumerate(s.chup):
            to.paste(a.convert("RGB").resize((640, 360)), (k % 3 * 640, k // 3 * 360))
        to.save(RA / f"{ma}.soat.png")
        print(f"{ma} nháp, khoảng {s.time:.0f} giây")
        return
    with tempconfig({**chung, **co}):
        s = lop()
        s.render()
        shutil.copy(s.renderer.file_writer.movie_file_path, RA / f"{ma}.mp4")
        shutil.copy(tam / f"phu_de/{lop.__name__}.en.srt", RA / f"{ma}.srt")
    soat_tieng(ma, s)
    from chung.bia import Bia
    with tempconfig({**chung, "pixel_width": 1280, "pixel_height": 720, "save_last_frame": True}):
        b = Bia(tt)
        b.render()
        shutil.copy(b.renderer.file_writer.image_file_path, RA / f"{ma}.png")
    moc, cuoi = [], -99
    for t, ten in s.moc:  # YouTube cần mỗi chương ít nhất 10 giây
        if t - cuoi >= 10 and s.time - t >= 10:
            moc.append(f"{int(t) // 60}:{int(t) % 60:02} {ten}")
            cuoi = t
    (f.with_suffix(".md")).write_text(f"""# Lesson {ma}: YouTube text

## Title

{tt['ten']} | Numerical Methods {ma}

## Description

{tt['mo_ta']}

{chr(10).join(moc) if len(moc) > 2 else ''}

Practice: {tt['luyen']} Leave your answer in the comments!

#numericalmethods #math

## Tags

numerical methods, numerical analysis, {tt['the']}, worked example, math animation, manim

## Pinned comment (post after a few days)

Practice answer: {tt['dap_an']}
""", encoding="utf-8")
    shutil.copy(f.with_suffix(".md"), RA / f"{ma}.md")
    print(f"{ma} xong, {s.time:.0f} giây")


if __name__ == "__main__":
    nhap = "--nhap" in sys.argv
    ds = [a for a in sys.argv[1:] if a[0] != "-"]
    if len(ds) == 1:
        dung(ds[0], nhap)
    for ma in ds if len(ds) > 1 else []:  # mỗi bài một tiến trình riêng
        subprocess.run([sys.executable, __file__, ma, *(["--nhap"] if nhap else [])], env=os.environ)
