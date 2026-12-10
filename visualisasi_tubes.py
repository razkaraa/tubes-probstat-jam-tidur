"""
Visualisasi Tugas Besar Probabilitas dan Statistika
Analisis Pengaruh Jam Awal Tidur (X) terhadap Durasi Tidur Harian (Y)
serta Perbandingan Variansi antar Kelompok Jam Tidur

Cara menjalankan:
    pip install -r requirements.txt
    python visualisasi_tubes.py

Data X dan Y diambil dari sheet "Perhitungan" (kolom F dan G).
Nilai tabel dan hasil perhitungan inferensial disesuaikan dengan laporan.
Gambar disimpan di folder gambar/ (300 dpi).
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator
from scipy import stats

# ---------------------------------------------------------------------------
# 1. Konfigurasi umum
# ---------------------------------------------------------------------------
FILE_DATA = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("data_analisa_tubes.xlsx")
FOLDER_OUT = Path(__file__).with_name("gambar")
FOLDER_OUT.mkdir(exist_ok=True)

# Palet warna (mengikuti gaya referensi: biru data, oranye/biru muda untuk area interval, merah untuk daerah tolak)
BIRU = "#5B9BD5"
BIRU_TUA = "#2E6DA4"
BIRU_MUDA = "#A9CCE3"
ORANYE = "#F0A35E"
MERAH = "#C0392B"
HIJAU = "#1E8449"
UNGU = "#7D3C98"
ABU = "#7F8C8D"
KUNING = "#F7DC6F"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 11,
    "axes.titlesize": 13,
    "axes.titleweight": "bold",
    "axes.labelsize": 11,
    "axes.grid": True,
    "grid.alpha": 0.3,
    "grid.linestyle": "--",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "legend.fontsize": 9,
    "legend.framealpha": 0.95,
})

# Angka dari laporan (BAB III)
LAPORAN = {
    "n": 57,
    # 3.1 Statistik deskriptif (Tabel 3.1.1, subbab 3.1.1 & 3.1.2)
    "mean_X": 23.3326, "median_X": 23.0, "modus_X": 22.0, "min_X": 21.0, "max_X": 27.0,
    "var_X": 2.3961, "s_X": 1.5479,
    "mean_Y": 6.5714, "median_Y": 7.0, "modus_Y": 7.0, "min_Y": 2.5, "max_Y": 9.0,
    "var_Y": 1.6878, "s_Y": 1.2992,
    # 3.2.1 Selang kepercayaan rata-rata (distribusi t, df = 56)
    "t_90": 1.673, "t_95": 2.003,
    "SE_X": 0.2050, "SE_Y": 0.1721,
    "CI_X_90": (22.990, 23.676), "CI_X_95": (22.922, 23.743),
    "CI_Y_90": (6.283, 6.859), "CI_Y_95": (6.226, 6.916),
    "e_X_90": 0.343, "e_X_95": 0.411, "e_Y_90": 0.288, "e_Y_95": 0.345,
    # 3.2.2 Selang kepercayaan variansi (chi-kuadrat, df = 56)
    "chi_90": (39.818, 74.451), "chi_95": (37.232, 78.547),
    "CIvar_Y_90": (1.270, 2.374), "CIvar_Y_95": (1.203, 2.539),
    "CIvar_X_90": (1.802, 3.370), "CIvar_X_95": (1.708, 3.604),
    # 3.3 Uji hipotesis rata-rata (mu0 = 7,0 jam)
    "mu0": 7.0, "t_hitung": -2.490, "t_kiri": -1.673, "t_dua": 2.003,
    # 3.4 Uji F (v1 = 19, v2 = 36)
    "v1": 19, "v2": 36, "F_hitung": 3.701, "F_005": 2.16, "F_001": 2.76,
    "n1": 37, "n2": 20, "sumY1": 261.07, "sumY2": 113.50,
    "s2_1": 0.6562, "s2_2": 2.4283, "s_1": 0.8101, "s_2": 1.5583, "ybar_1": 7.0559, "ybar_2": 5.6750,
    # 3.5 Regresi linier sederhana
    "a": 17.789, "b": -0.481, "r": -0.573, "R2": 32.8,
    "t_slope": -5.183, "t_slope_kritis": 2.004,
    "X_interp": 23.00, "Y_interp": 6.726,
    "X_ekstra": 28.00, "Y_ekstra": 4.321,
}


# ---------------------------------------------------------------------------
# 2. Fungsi bantu
# ---------------------------------------------------------------------------
def koma(nilai, desimal=2):
    """Format angka gaya Indonesia (koma desimal)."""
    return f"{nilai:.{desimal}f}".replace(".", ",").replace("-", "\u2212")


def sumbu_koma(ax, sumbu="both"):
    """Ubah label tick sumbu menjadi koma desimal."""
    fmt = FuncFormatter(lambda v, _: f"{v:g}".replace(".", ",").replace("-", "\u2212"))
    if sumbu in ("x", "both"):
        ax.xaxis.set_major_formatter(fmt)
    if sumbu in ("y", "both"):
        ax.yaxis.set_major_formatter(fmt)


def label_jam(nilai):
    """Ubah skala kontinu (21-28) menjadi label jam dinding, mis. 25 -> "01:00"."""
    jam = int(nilai) % 24
    menit = int(round((nilai - int(nilai)) * 60))
    return f"{jam:02d}:{menit:02d}"


def sumbu_jam(ax, ticks):
    """Tick sumbu X berisi nilai desimal + jam dinding di bawahnya."""
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{koma(t, 0) if float(t).is_integer() else koma(t, 1)}\n({label_jam(t)})" for t in ticks])


def label_frekuensi(ax, jumlah, bar):
    """Tulis frekuensi di atas tiap batang histogram (dengan latar putih agar tidak tertutup garis)."""
    for j, patch in zip(jumlah, bar):
        if j > 0:
            ax.text(patch.get_x() + patch.get_width() / 2, j + 0.35, f"{int(j)}",
                    ha="center", va="bottom", fontsize=10, fontweight="bold", color="#333", zorder=6,
                    bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.9))
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))


def simpan(fig, nama_file):
    fig.tight_layout()
    path = FOLDER_OUT / nama_file
    plt.savefig(path, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"  [OK] {path}")


# ---------------------------------------------------------------------------
# 3. Baca data
# ---------------------------------------------------------------------------
def baca_data(path):
    """Ambil kolom X (konversi jam tidur) dan Y (durasi tidur) dari sheet 'Perhitungan'."""
    df = pd.read_excel(path, sheet_name="Perhitungan", usecols="A:G", nrows=57)
    df = df.rename(columns={df.columns[5]: "X", df.columns[6]: "Y"})
    df = df[["X", "Y"]].astype(float)
    assert len(df) == 57 and df.notna().all().all(), "Data harus 57 baris tanpa nilai kosong"
    return df


def cek_konsistensi(df):
    """Hitung ulang semua statistik dari data, bandingkan dengan angka laporan
    (dibulatkan ke jumlah desimal yang sama seperti di laporan). Program berhenti jika ada yang beda."""
    X, Y, n = df["X"].to_numpy(), df["Y"].to_numpy(), len(df)
    g1, g2 = Y[X < 24], Y[X >= 24]
    sx, sy = X.std(ddof=1), Y.std(ddof=1)
    b = (n * (X * Y).sum() - X.sum() * Y.sum()) / (n * (X ** 2).sum() - X.sum() ** 2)
    r = (n * (X * Y).sum() - X.sum() * Y.sum()) / np.sqrt(
        (n * (X ** 2).sum() - X.sum() ** 2) * (n * (Y ** 2).sum() - Y.sum() ** 2))
    a = Y.mean() - b * X.mean()
    L = LAPORAN
    baris = [
        ("n", n, L["n"], 0),
        ("Rata-rata X", X.mean(), L["mean_X"], 4), ("Median X", np.median(X), L["median_X"], 2),
        ("Modus X", pd.Series(X).mode().iloc[0], L["modus_X"], 2),
        ("Min X", X.min(), L["min_X"], 2), ("Maks X", X.max(), L["max_X"], 2),
        ("Variansi X", X.var(ddof=1), L["var_X"], 4), ("Simp. baku X", sx, L["s_X"], 4),
        ("Rata-rata Y", Y.mean(), L["mean_Y"], 4), ("Median Y", np.median(Y), L["median_Y"], 2),
        ("Modus Y", pd.Series(Y).mode().iloc[0], L["modus_Y"], 2),
        ("Min Y", Y.min(), L["min_Y"], 2), ("Maks Y", Y.max(), L["max_Y"], 2),
        ("Variansi Y", Y.var(ddof=1), L["var_Y"], 4), ("Simp. baku Y", sy, L["s_Y"], 4),
        ("SE X", sx / np.sqrt(n), L["SE_X"], 4), ("SE Y", sy / np.sqrt(n), L["SE_Y"], 4),
        ("(n-1)s2 Y", (n - 1) * Y.var(ddof=1), 94.518, 3), ("(n-1)s2 X", (n - 1) * X.var(ddof=1), 134.182, 3),
        # laporan menghitung t dari nilai yang sudah dibulatkan: (6,5714 - 7,0) / 0,1721
        ("t hitung", (round(Y.mean(), 4) - L["mu0"]) / round(sy / np.sqrt(n), 4), L["t_hitung"], 3),
        ("n1 (X<24)", len(g1), L["n1"], 0), ("n2 (X>=24)", len(g2), L["n2"], 0),
        ("Jumlah Y1", g1.sum(), L["sumY1"], 2), ("Jumlah Y2", g2.sum(), L["sumY2"], 2),
        ("Rata-rata Y1", g1.mean(), L["ybar_1"], 4), ("Rata-rata Y2", g2.mean(), L["ybar_2"], 4),
        ("s1^2", g1.var(ddof=1), L["s2_1"], 4), ("s2^2", g2.var(ddof=1), L["s2_2"], 4),
        ("F hitung", g2.var(ddof=1) / g1.var(ddof=1), L["F_hitung"], 3),
        ("Slope b", b, L["b"], 3), ("Intersep a", a, L["a"], 3),
        ("Korelasi r", r, L["r"], 3), ("R2 (%)", r ** 2 * 100, L["R2"], 1),
        ("Interpolasi X=23", L["a"] + L["b"] * L["X_interp"], L["Y_interp"], 3),
        ("Ekstrapolasi X=28", L["a"] + L["b"] * L["X_ekstra"], L["Y_ekstra"], 3),
    ]
    print("\nCek konsistensi (hitung ulang dari data vs angka laporan):")
    gagal = []
    for nama, hitung, lap, d in baris:
        cocok = round(float(hitung), d) == round(float(lap), d)
        print(f"  {'OK ' if cocok else 'BEDA'} {nama:<18} data = {hitung:>10.4f} | laporan = {lap:>10.4f}")
        if not cocok:
            gagal.append(nama)
    if gagal:
        raise SystemExit(f"Angka tidak cocok dengan laporan: {gagal}")
    print("  Semua angka cocok dengan laporan.\n")


# ---------------------------------------------------------------------------
# 4. Gambar 1-4 - Histogram
# ---------------------------------------------------------------------------
def histogram(data, bins, judul, label_x, nama_file, sumbu_jam_ticks=None, garis=None):
    """Histogram frekuensi. `garis` berisi daftar (nilai, label, warna, gaya) untuk garis vertikal."""
    fig, ax = plt.subplots(figsize=(8, 5))
    jumlah, _, bar = ax.hist(data, bins=bins, color=BIRU, edgecolor="white", linewidth=1.5, zorder=2)
    label_frekuensi(ax, jumlah, bar)
    if garis:
        for nilai, label, warna, gaya in garis:
            ax.axvline(nilai, color=warna, ls=gaya, lw=2, label=label, zorder=3)
        ax.legend(loc="upper right")
    ax.set_title(judul)
    ax.set_xlabel(label_x)
    ax.set_ylabel("Frekuensi")
    ax.set_ylim(0, max(jumlah) * (1.3 if garis else 1.15))
    if sumbu_jam_ticks is not None:
        sumbu_jam(ax, sumbu_jam_ticks)
    else:
        sumbu_koma(ax, "x")
    ax.grid(axis="x", visible=False)
    simpan(fig, nama_file)


def garis_pemusatan(data):
    """Garis rata-rata, median, dan modus. Nilai yang sama digabung dalam satu garis."""
    nilai = [("Rata-rata", data.mean(), 4), ("Median", data.median(), 2), ("Modus", data.mode().iloc[0], 2)]
    warna = {"Rata-rata": (MERAH, "--"), "Median": (HIJAU, "-."), "Modus": (UNGU, ":")}
    hasil, sudah = [], []
    for nama, v, d in nilai:
        if any(np.isclose(v, u) for u in sudah):
            continue
        nama_sama = [n for n, u, _ in nilai if np.isclose(u, v)]
        hasil.append((v, f"{' = '.join(nama_sama)} = {koma(v, d)}", *warna[nama]))
        sudah.append(v)
    return hasil


# ---------------------------------------------------------------------------
# 5. Gambar 5 - Kurva distribusi-t selang kepercayaan rata-rata (df = 56)
# ---------------------------------------------------------------------------
def panel_ci_rata2(ax, mean, se, ci90, ci95, judul, label_x, acuan=None):
    df = LAPORAN["n"] - 1
    t_grid = np.linspace(-4, 4, 800)
    x = mean + t_grid * se
    y = stats.t.pdf(t_grid, df) / se
    ax.plot(x, y, color="black", lw=1.6)
    m95 = (x >= ci95[0]) & (x <= ci95[1])
    m90 = (x >= ci90[0]) & (x <= ci90[1])
    ax.fill_between(x[m95], y[m95], color=BIRU_MUDA, label=f"CI 95%: {koma(ci95[0], 3)} – {koma(ci95[1], 3)}")
    ax.fill_between(x[m90], y[m90], color=ORANYE, label=f"CI 90%: {koma(ci90[0], 3)} – {koma(ci90[1], 3)}")
    ax.axvline(mean, color="black", ls="--", lw=1.3, label=f"x̄ = {koma(mean, 4)}")
    if acuan is not None:
        ax.axvline(acuan[0], color=MERAH, lw=2, label=acuan[1])
    ax.set_title(judul, fontsize=11.5)
    ax.set_xlabel(label_x)
    ax.set_ylabel("Densitas")
    ax.set_ylim(0, y.max() * 1.3)
    sumbu_koma(ax)
    ax.legend(loc="upper right", fontsize=8.5)


def gambar_ci_rata2(df):
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    panel_ci_rata2(axes[0], df["X"].mean(), LAPORAN["SE_X"], LAPORAN["CI_X_90"], LAPORAN["CI_X_95"],
                   "(a) Rata-rata jam awal tidur (μX)", "Jam awal tidur (skala desimal)")
    panel_ci_rata2(axes[1], df["Y"].mean(), LAPORAN["SE_Y"], LAPORAN["CI_Y_90"], LAPORAN["CI_Y_95"],
                   "(b) Rata-rata durasi tidur (μY)", "Durasi tidur (jam)",
                   acuan=(LAPORAN["mu0"], "μ₀ = 7,0 jam"))
    axes[1].set_xlim(df["Y"].mean() - 4 * LAPORAN["SE_Y"], 7.15)
    fig.suptitle("Kurva Distribusi-t Selang Kepercayaan Rata-Rata (df = 56)", fontsize=13, fontweight="bold")
    simpan(fig, "gambar_05_kurva_t_selang_kepercayaan_rata2.png")


# ---------------------------------------------------------------------------
# 6. Gambar 6 - Kurva chi-kuadrat selang kepercayaan variansi (df = 56)
# ---------------------------------------------------------------------------
def gambar_ci_variansi():
    df = LAPORAN["n"] - 1
    x = np.linspace(15, 110, 1000)
    y = stats.chi2.pdf(x, df)
    (b95, a95), (b90, a90) = LAPORAN["chi_95"], LAPORAN["chi_90"]

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(x, y, color="black", lw=1.6)
    m95, m90 = (x >= b95) & (x <= a95), (x >= b90) & (x <= a90)
    ax.fill_between(x[m95], y[m95], color=BIRU_MUDA, label=f"95%: χ² = {koma(b95, 3)} dan {koma(a95, 3)}")
    ax.fill_between(x[m90], y[m90], color=ORANYE, label=f"90%: χ² = {koma(b90, 3)} dan {koma(a90, 3)}")
    ax.set_title("Kurva Distribusi Chi-Kuadrat Selang Kepercayaan Variansi (df = 56)")
    ax.set_xlabel("Nilai χ²")
    ax.set_ylabel("Densitas")
    ax.set_ylim(0, y.max() * 1.15)
    sumbu_koma(ax)
    ax.legend(loc="upper right")
    simpan(fig, "gambar_06_kurva_chi_kuadrat_selang_kepercayaan_variansi.png")


# ---------------------------------------------------------------------------
# 7. Gambar 7 - Kurva daerah penolakan H0 uji hipotesis satu sampel
# ---------------------------------------------------------------------------
def panel_uji_t(ax, kritis, judul, dua_arah=False):
    df = LAPORAN["n"] - 1
    t_hit = LAPORAN["t_hitung"]
    x = np.linspace(-4, 4, 800)
    y = stats.t.pdf(x, df)
    ax.plot(x, y, color="black", lw=1.6)
    kiri = x <= -abs(kritis)
    ax.fill_between(x[kiri], y[kiri], color=MERAH, alpha=0.5, label="Daerah penolakan H₀")
    if dua_arah:
        kanan = x >= abs(kritis)
        ax.fill_between(x[kanan], y[kanan], color=MERAH, alpha=0.5)
        label_kritis = f"$t_{{tabel}}$ = ±{koma(abs(kritis), 3)}"
    else:
        label_kritis = f"$t_{{tabel}}$ = {koma(kritis, 3)}"
    ax.axvline(-abs(kritis), color=MERAH, ls=":", lw=1.3, label=label_kritis)
    if dua_arah:
        ax.axvline(abs(kritis), color=MERAH, ls=":", lw=1.3)
    ax.axvline(t_hit, color=BIRU_TUA, ls="--", lw=2, label=f"$t_{{hitung}}$ = {koma(t_hit, 3)}")
    ax.set_title(judul, fontsize=11.5)
    ax.set_xlabel("Nilai t")
    ax.set_ylabel("Densitas")
    ax.set_ylim(0, 0.46)
    sumbu_koma(ax)
    ax.legend(loc="upper right", fontsize=8.5)


def gambar_uji_hipotesis():
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))
    panel_uji_t(axes[0], LAPORAN["t_kiri"], "(a) Uji satu arah kiri, H₁: μ < 7,0")
    panel_uji_t(axes[1], LAPORAN["t_dua"], "(b) Uji dua arah, H₁: μ ≠ 7,0", dua_arah=True)
    fig.suptitle("Kurva Daerah Penolakan H₀ pada Uji Hipotesis Satu Sampel ($t_{hitung}$ = −2,490)",
                 fontsize=13, fontweight="bold")
    simpan(fig, "gambar_07_kurva_daerah_penolakan_uji_hipotesis.png")


# ---------------------------------------------------------------------------
# 8. Gambar 8 - Kurva distribusi F (v1 = 19, v2 = 36)
# ---------------------------------------------------------------------------
def gambar_uji_f():
    v1, v2 = LAPORAN["v1"], LAPORAN["v2"]
    f_hit, f05, f01 = LAPORAN["F_hitung"], LAPORAN["F_005"], LAPORAN["F_001"]

    def kurva(ax, x):
        y = stats.f.pdf(x, v1, v2)
        ax.plot(x, y, color="black", lw=1.6)
        ax.fill_between(x[x >= f05], y[x >= f05], color=KUNING, label=f"Daerah penolakan α = 0,05 (F > {koma(f05)})")
        ax.fill_between(x[x >= f01], y[x >= f01], color=ORANYE, label=f"Daerah penolakan α = 0,01 (F > {koma(f01)})")
        ax.axvline(f_hit, color=MERAH, ls="--", lw=2, label=f"$F_{{hitung}}$ = {koma(f_hit, 3)}")
        ax.set_xlabel("Nilai F")
        ax.set_ylabel("Densitas")
        ax.set_ylim(0, y.max() * 1.12)
        sumbu_koma(ax)

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1.4, 1]})
    kurva(ax, np.linspace(0.001, 4.5, 1000))
    ax.set_title("(a) Kurva lengkap", fontsize=11.5)
    ax.legend(loc="upper right", fontsize=8.5)
    kurva(ax2, np.linspace(1.8, 4.5, 600))
    ax2.set_xlim(1.8, 4.5)
    ax2.set_title("(b) Perbesaran ekor kanan", fontsize=11.5)
    fig.suptitle("Kurva Distribusi-F (v₁ = 19, v₂ = 36) dan Posisi $F_{hitung}$ = 3,701",
                 fontsize=13, fontweight="bold")
    simpan(fig, "gambar_08_kurva_distribusi_f.png")


# ---------------------------------------------------------------------------
# 9. Gambar 9 - Scatter plot dan garis regresi linier
# ---------------------------------------------------------------------------
def gambar_regresi(df):
    a, b = LAPORAN["a"], LAPORAN["b"]
    # pasangan (X, Y) yang sama digabung, ukuran titik = jumlah responden
    hitung = df.groupby(["X", "Y"]).size().reset_index(name="jumlah")

    fig, ax = plt.subplots(figsize=(9, 5.5))
    ax.scatter(hitung["X"], hitung["Y"], s=hitung["jumlah"] * 45, color=BIRU, alpha=0.8,
               edgecolor="white", linewidth=1, zorder=3, label="Data responden (n = 57), titik besar = beberapa responden")
    x_dalam = np.linspace(df["X"].min(), df["X"].max(), 100)
    x_luar = np.linspace(df["X"].max(), LAPORAN["X_ekstra"], 50)
    ax.plot(x_dalam, a + b * x_dalam, color=MERAH, lw=2, zorder=4,
            label=f"Ŷ = {koma(a, 3)} − {koma(abs(b), 3)}X   (r = {koma(LAPORAN['r'], 3)}, R² = {koma(LAPORAN['R2'], 1)}%)")
    ax.plot(x_luar, a + b * x_luar, color=MERAH, lw=1.6, ls="--", zorder=4)
    ax.scatter([LAPORAN["X_interp"]], [LAPORAN["Y_interp"]], marker="D", s=60, color=HIJAU, zorder=5,
               label=f"Interpolasi: X = 23,00, Ŷ = {koma(LAPORAN['Y_interp'], 3)}")
    ax.scatter([LAPORAN["X_ekstra"]], [LAPORAN["Y_ekstra"]], marker="s", s=60, color=UNGU, zorder=5,
               label=f"Ekstrapolasi: X = 28,00, Ŷ = {koma(LAPORAN['Y_ekstra'], 3)}")
    ax.set_title("Scatter Plot dan Garis Regresi Linier\nHubungan Jam Mulai Tidur terhadap Durasi Tidur")
    ax.set_xlabel("Jam awal tidur, X (skala desimal)")
    ax.set_ylabel("Durasi tidur harian, Y (jam)")
    sumbu_jam(ax, [21, 22, 23, 24, 25, 26, 27, 28])
    sumbu_koma(ax, "y")
    ax.set_xlim(20.6, 28.4)
    ax.set_ylim(1.8, 10.2)
    leg = ax.legend(loc="upper right", fontsize=8.5)
    leg.legend_handles[0]._sizes = [45]
    simpan(fig, "gambar_09_scatter_plot_garis_regresi.png")


# ---------------------------------------------------------------------------
# 10. Main
# ---------------------------------------------------------------------------
def main():
    df = baca_data(FILE_DATA)
    cek_konsistensi(df)

    jam_ticks = [21, 22, 23, 24, 25, 26, 27]
    bins_x = np.arange(21, 28, 1)   # kelas selebar 1 jam: 21-22, ..., 26-27
    bins_y = np.arange(2, 10, 1)    # kelas selebar 1 jam: 2-3, ..., 8-9
    label_x = "Jam awal tidur (skala desimal)"
    label_y = "Durasi tidur harian (jam)"

    print("Membuat gambar:")
    histogram(df["X"], bins_x, "Histogram Distribusi Data Jam Awal Tidur (X)", label_x,
              "gambar_01_histogram_jam_awal_tidur.png", sumbu_jam_ticks=jam_ticks)
    histogram(df["Y"], bins_y, "Histogram Distribusi Data Durasi Tidur Harian (Y)", label_y,
              "gambar_02_histogram_durasi_tidur.png")
    histogram(df["X"], bins_x, "Histogram Distribusi Waktu Mulai Tidur Malam", label_x,
              "gambar_03_histogram_deskriptif_jam_awal_tidur.png", sumbu_jam_ticks=jam_ticks,
              garis=garis_pemusatan(df["X"]))
    histogram(df["Y"], bins_y, "Histogram Distribusi Durasi Tidur Harian", label_y,
              "gambar_04_histogram_deskriptif_durasi_tidur.png", garis=garis_pemusatan(df["Y"]))
    gambar_ci_rata2(df)
    gambar_ci_variansi()
    gambar_uji_hipotesis()
    gambar_uji_f()
    gambar_regresi(df)
    print(f"\nSelesai. Semua gambar ada di folder: {FOLDER_OUT.resolve()}")


if __name__ == "__main__":
    main()
