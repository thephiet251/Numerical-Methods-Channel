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


def dung(ma, nhap):
    sys.path.insert(0, str(GOC))
    from manim import tempconfig
    m, f = nap(ma)
    tt, lop = m.THONG_TIN, getattr(m, "Bai" + ma.replace(".", "_"))
    tam = GOC / "media/tam" / ma
    chung = dict(media_dir=str(tam), progress_bar="none", verbosity="ERROR", background_color="#FBFAF4")
    co = dict(pixel_width=854, pixel_height=480, frame_rate=10) if nhap else dict(pixel_width=1920, pixel_height=1080, frame_rate=30)
    RA.mkdir(parents=True, exist_ok=True)
    with tempconfig({**chung, **co}):
        s = lop()
        s.render()
        shutil.copy(s.renderer.file_writer.movie_file_path, RA / f"{ma}.mp4")
        shutil.copy(tam / f"phu_de/{lop.__name__}.en.srt", RA / f"{ma}.srt")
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
