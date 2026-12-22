import io
import os
import sys

import cv2
import numpy as np
import pytest
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import app as chart_app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setitem(chart_app.app.config, 'UPLOAD_FOLDER', str(tmp_path))
    monkeypatch.setitem(chart_app.app.config, 'VIDEO_FOLDER', str(tmp_path))
    return chart_app.app.test_client()


def chart_png(line_color=(200, 110, 40)):
    """Koyu zemin üzerinde, alt yarıda tek çizgi olan küçük bir grafik (BGR)."""
    img = np.full((200, 240, 3), 28, np.uint8)
    cv2.line(img, (20, 180), (220, 110), line_color, 3)
    return cv2.imencode('.png', img)[1].tobytes()


def upload(client, data, name='grafik.png'):
    return client.post('/upload', data={'file': (io.BytesIO(data), name)})


def test_mavi_cizgi_animasyonlu_gife_donusur(client, tmp_path):
    res = upload(client, chart_png())
    assert res.status_code == 200
    assert res.get_json()['video_url'] == '/static/videos/animated_grafik.gif'
    with Image.open(tmp_path / 'animated_grafik.gif') as gif:
        assert gif.size == (240, 200)
        assert gif.n_frames > 10


def test_cizgi_soldan_saga_acilir(client, tmp_path):
    upload(client, chart_png())
    with Image.open(tmp_path / 'animated_grafik.gif') as gif:
        def blue_pixels(frame):
            gif.seek(frame)
            rgb = np.asarray(gif.convert('RGB')).astype(int)
            return int(((rgb[..., 2] - rgb[..., 0]) > 60).sum())
        assert blue_pixels(0) < blue_pixels(gif.n_frames // 2) < blue_pixels(gif.n_frames - 1)


def test_mavi_cizgi_yoksa_hata_doner(client):
    res = upload(client, chart_png(line_color=(40, 40, 200)))
    assert res.status_code == 400
    assert 'tespit edilemedi' in res.get_json()['error']


def test_gorsel_olmayan_dosya_hata_doner(client):
    assert upload(client, b'bu bir gorsel degil', 'not.png').status_code == 400


def test_dosya_gonderilmezse_hata_doner(client):
    assert client.post('/upload').status_code == 400
