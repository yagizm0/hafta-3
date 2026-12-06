"""FISHIDA Hafta 3 - Gorev 1: $TEL kaydinin ozeti.
Kullanim: python3 tel_ozet.py tel_ornek.csv"""
import sys
import math

ALANLAR = ['t_s', 'enlem', 'boylam', 'fix', 'uydu', 'hiz_mps', 'heading_deg', 'hedef_yon_deg',
           'hedef_mesafe_m', 'wp', 'bat_V', 'cmd_v', 'cmd_w', 'mod', 'gorev', 'durum',
           'pwm_sol', 'pwm_sag', 'lidar_min_m', 'jetson_C', 'hata']
METIN_ALANLAR = {'mod', 'durum'}      # bunlar sayiya cevrilmez
R_DUNYA = 6371000.0                   # m


def satir_ayristir(satir):
    """'$TEL,...' satirini {alan_adi: deger} sozlugune cevirir. Bozuk satirda None dondurur."""
    satir = satir.strip()
    if not satir.startswith('$TEL,'):
        return None
    parcalar = satir.split(',')[1:]
    # TODO 1
    if len(parcalar) != len(ALANLAR):
        return None
    kayit = {}
    # TODO 2
    try:
        for ad, deger in zip(ALANLAR, parcalar):
            kayit[ad] = deger if ad in METIN_ALANLAR else float(deger)
    except ValueError:
        return None
    return kayit


def haversine_m(lat1, lon1, lat2, lon2):
    """Iki GPS noktasi arasindaki mesafe (m). Acilar derece gelir; math.radians ile cevirin."""
    # TODO 3
    phi1, lam1 = math.radians(lat1), math.radians(lon1)
    phi2, lam2 = math.radians(lat2), math.radians(lon2)
    dphi = phi2 - phi1
    dlam = lam2 - lam1
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlam / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R_DUNYA * c


def istatistik(degerler):
    """(en kucuk, en buyuk, ortalama) dondurur."""
    # TODO 4
    if not degerler:
        return 0.0, 0.0, 0.0
    return min(degerler), max(degerler), sum(degerler) / len(degerler)


def main(dosya):
    kayitlar, bozuk = [], []
    with open(dosya) as f:
        for no, satir in enumerate(f, 1):
            k = satir_ayristir(satir)
            if k is None:
                bozuk.append(no)
            else:
                kayitlar.append(k)
    print(f'Gecerli satir: {len(kayitlar)}   bozuk satir: {len(bozuk)} -> satir no {bozuk}')
    print(f"{'alan':<16}{'min':>10}{'maks':>10}{'ort':>10}")
    for ad in ['hiz_mps', 'heading_deg', 'hedef_mesafe_m', 'bat_V', 'cmd_w', 'pwm_sol', 'pwm_sag', 'lidar_min_m', 'jetson_C']:
        mn, mx, ort = istatistik([k[ad] for k in kayitlar])
        print(f'{ad:<16}{mn:>10.2f}{mx:>10.2f}{ort:>10.2f}')
    yol = 0.0
    # TODO 5
    for a, b in zip(kayitlar, kayitlar[1:]):
        yol += haversine_m(a['enlem'], a['boylam'], b['enlem'], b['boylam'])
    sure = kayitlar[-1]['t_s'] - kayitlar[0]['t_s']
    print(f'Toplam yol: {yol:.1f} m   sure: {sure:.0f} s')
    # TODO 6
    _, _, hiz_ort = istatistik([k['hiz_mps'] for k in kayitlar])
    hiz_yol = hiz_ort * sure
    print(f'Ortalama hiz x sure: {hiz_yol:.1f} m   fark: {yol - hiz_yol:+.1f} m')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'tel_ornek.csv')
