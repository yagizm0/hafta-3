# Hafta 3 Notlarım

## Karşılaşılan Hatalar ve Çözümleri
- **Git repo hatası (`fatal: not a git repository`):** İlk başta üst klasörde (`Repo/`) git komutu çalıştırdığım için hata aldım. GitHub'da `hafta-3` reposunu açıp `/home/yagiz/Desktop/Repo/hafta-3` içinde `git init` ve `git push` yaparak çözdüm.
- **Görev 1 (`ValueError: could not convert string to float: '40#728367'`):** 141. satırdaki bozuk telemetri verisi yüzünden `float()` hata verdi; 88. satırda da sütun eksikliği vardı. `len(parcalar) != len(ALANLAR)` kontrolü ve `try/except ValueError` ekleyerek 2 bozuk satırı atladım.
- **Görev 2 (Sanal ortam dışı çalışma):** `kirmizi_hedef.py` betiğini sistemdeki OpenCV ile çalıştırdım; tüm test görüntülerinde doğru sonuç verdi.
- **Görev 3 (`colcon: command not found`):** `colcon` kurulu olmadığı için derleme başarısız oldu; `sudo apt install python3-colcon-common-extensions` kurup derleyerek çözdüm.
- **Görev 3 (`rqt_graph` boş/eksik görünmesi):** `turtlesim_node` kapalıyken ve `Nodes only` / `Dead sinks` seçiliyken grafik eksik göründü. Üç düğümü aynı anda açık tutup `Nodes/Topics (all)` seçerek ve `Dead sinks` işaretini kaldırarak düzelttim.
- **Görev 3 (Topic uyuşmazlığı arızası):** `/cmd_vel` ile `/turtle1/cmd_vel` uyuşmadığında ROS hata vermeden kaplumbağa durdu. `ros2 topic list` ve `ros2 topic info /cmd_vel` ile kontrol edip `--ros-args -r /cmd_vel:=/turtle1/cmd_vel` ile çözdüm.
- **Görev 4 (`Package 'fishida_egitim' not found`):** Yeni terminalde `source ~/ros2_ws/install/setup.bash` unutulduğu için çıktı; `source` yaparak çözdüm.
- **Görev 4 (`aci_sarma:=false` arızası):** WP3'te açı `±180°` sınırından geçerken hata `-10.4°`'den `+310.6°`'ye sıçradı ve kaplumbağa 8 çizerek takıldı.
- **Görev 5:** Klasör/dosya verilmediği için yapılmadı.

## Yapay Zekâ (Antigravity) Kullanımı
- Bölüm A ve B'deki formül kontrolleri ile `b_kontrol.py` betiğinin hazırlanmasında,
- `tel_ozet.py`, `kirmizi_hedef.py`, `kare_surucu.py`, `poz_kaydedici.py`, `pd_kontrol.py` ve `waypoint_pd.py` dosyalarındaki `# TODO` kısımlarının yazımında ve açıklamalarında,
- `git`, `colcon` ve `rqt_graph` hatalarının adım adım giderilmesinde Antigravity'den destek aldım; her adımı kendi bilgisayarımda çalıştırıp doğruladım.
