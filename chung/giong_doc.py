"""Giọng đọc tiếng Anh chạy ngay trên máy (mô hình Kokoro, giọng nam am_michael)."""
import hashlib
import os
import re
from pathlib import Path

import soundfile as sf
from kokoro_onnx import Kokoro

GOC = Path(__file__).resolve().parent.parent
MODEL = Path(os.environ.get("GIONG_DOC", GOC / "assets/kokoro"))
CACHE = GOC / "media/giong_doc"
GIONG = os.environ.get("GIONG", "am_michael")  # đổi giọng: am_* là giọng Mỹ, bm_* là giọng Anh
_may = None


# Kokoro đọc chữ "a" đứng riêng thành "uh". Khi nó là tên ẩn số hoặc ma trận thì đổi thành "eigh" để đọc đúng /eɪ/.
_TEN_A = re.compile(
    r"(?<![.?!:] )(?<!^)\bA\b"  # A viết hoa giữa câu: ma trận A
    r"|\bA\b(?=[,.?!]| (?:is|times|squared|cubed|minus|plus|inverse|transpose|to the|keeps|drops|x)\b)"
    r"|\ba\b(?=[,.?!:]| (?:equals|is|plus|changes|squared|cubed|times|and b|b\b|inside|into|back|to the)\b| minus (?!sign))"
    r"|(?<=\btwo )a\b|(?<=\breal )a\b(?= is)")


def ten_a(loi: str) -> str:
    return _TEN_A.sub("eigh", loi)


def doc(loi: str, toc_do: float = 0.95) -> tuple[str, float]:
    """Trả về (đường dẫn file wav, số giây). Câu đã đọc rồi thì lấy lại từ cache."""
    loi = ten_a(loi)
    global _may
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / (hashlib.sha1(f"{GIONG}|{toc_do}|{loi}".encode()).hexdigest()[:16] + ".wav")
    if not f.exists():
        _may = _may or Kokoro(str(MODEL / "kokoro-v1.0.onnx"), str(MODEL / "voices-v1.0.bin"))
        am, tan_so = _may.create(loi, voice=GIONG, speed=toc_do, lang="en-us" if GIONG[0] == "a" else "en-gb")
        tam = f.with_suffix(f".{os.getpid()}.wav")
        sf.write(tam, am, tan_so)
        tam.rename(f)
    return str(f), sf.info(str(f)).duration
