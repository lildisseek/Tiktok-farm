# WinDrop Drops 3D (22.12.2026)
Баннер 1080×1920, 60 к/с, 408 кадров, Blender 4.5.18 (Cycles, процессор). Всё моделируется и анимируется кодом.
- `film.py` — постановка по кадрам (камера, лягушка, кепка, буквы, огни); `world.py`, `portal.py`, `splash.py`, `frog.py`, `cap3d.py`, `gifts3d.py`, `logo3d.py` — модели.
- Один кадр: `blender -b --factory-startup -P render.py -- OUT 1.0 40 379`. Все кадры: пуш в ветку `render/wd3d-*` (параметры в `job.json`), кадры — в артефактах запуска.
- Дальше: `post.py КАДРЫ OUT` (свечение, цвет, край под ключ) → `mix.py` (джингл + тихие эффекты) → `final/build.sh OUT` (Key MP4 и Alpha MOV) → `final/check_key.py 0.25`.
- Пути в `mix.py` и `build.sh` указаны для рабочей папки /home/claude/b3d.
