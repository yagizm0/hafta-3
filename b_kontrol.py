import math

# B1: Haversine ve Bearing
R = 6_371_000.0
phi1, lam1 = math.radians(40.72800), math.radians(29.82000)
phi2, lam2 = math.radians(40.72860), math.radians(29.82090)
dphi, dlam = phi2 - phi1, lam2 - lam1

a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlam / 2) ** 2
c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
dist = R * c

y = math.sin(dlam) * math.cos(phi2)
x = math.cos(phi1) * math.sin(phi2) - math.sin(phi1) * math.cos(phi2) * math.cos(dlam)
bearing = (math.degrees(math.atan2(y, x)) + 360) % 360

dnorth, deast = R * dphi, R * dlam * math.cos(phi1)
dist_flat = math.hypot(dnorth, deast)
print(f"B1: d={dist:.2f} m, yon={bearing:.2f} deg | Saglama={dist_flat:.2f} m")

# B2: Aci sarma
for ad, h, t in [("a", 350, 10), ("b", 10, 350), ("c", 90, 300)]:
    e_raw = h - t
    e_wrap = (e_raw + 180) % 360 - 180
    yon = "SAGA" if e_wrap > 0 else "SOLA"
    print(f"B2({ad}): sarmasiz={e_raw:+d} deg, sarmali={e_wrap:+d} deg -> {yon} {abs(e_wrap)} deg")

# B3: Kontrol yasasi
kp, kd, u_max = 0.07, 0.08, 0.8
for ad, e, wz, d in [("a", 25.0, 0.10, 30.0), ("b", 8.0, 0.20, 6.0), ("c", -12.0, -0.05, 9.0)]:
    df = min(1.0, d / 15.0)
    u_raw = kp * df * e - kd * wz
    u = max(-u_max, min(u_max, u_raw))
    print(f"B3({ad}): df={df:.1f}, u_ham={u_raw:.3f}, u={u:.3f} rad/s")
print(f"B3(d): |e| > {u_max / kp:.2f} deg")

# B4: Pikselden donus
W, Xc = 1920, 1300
ex = Xc - W / 2
print(f"B4: ex={ex:.0f} px, norm={ex / (W / 2):.4f}, angular.z negatif (-)")

# B5: Alan esigi
esik = 0.003 * (W * 1080)
r_esik = math.sqrt(esik / math.pi)
print(f"B5: esik={esik:.1f} px^2, r={r_esik:.2f} px, r=80 gecer mi: {math.pi * 80**2 >= esik}")

# B6: Turtlesim olcegi
print(f"B6: varis={2/5:.2f} birim, df={15/5:.2f} birim, v={0.3*5:.2f} m/s, r={0.3/0.8:.3f} birim (<0.40: {0.3/0.8 < 2/5})")
