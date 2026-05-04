import time

def distribusi_statis_tidak_merata(akhir_nrp, total_kerja=100, jumlah_prosesor=4):
    """
    Static Uneven Distribution
    Menampilkan kapan distribusi ideal tercapai
    """
    
    if akhir_nrp % 2 != 0:
        raise ValueError(f"NRP {akhir_nrp} adalah GANJIL! Fungsi ini hanya untuk NRP genap.")
    
    print("=" * 60)
    print(f"STATIC UNEVEN DISTRIBUTION - NRP GENAP ({akhir_nrp})")
    print("=" * 60)
    
    beban_kerja = [20, 25, 25, 30]
    
    print(f"\nBeban AWAL (tidak merata): {beban_kerja}")
    print(f"Total beban: {sum(beban_kerja)} unit")
    
    beban_ideal = total_kerja / jumlah_prosesor
    batas_toleransi = 2
    iterasi = 0
    
    print(f"Beban ideal per prosesor: {beban_ideal:.2f} unit")
    print(f"Batas toleransi: selisih ≤ {batas_toleransi}")
    print("\n" + "-" * 60)
    print("PROSES REDISTRIBUSI:")
    print("-" * 60)
    
    while True:
        iterasi += 1
        maks = max(beban_kerja)
        min_val = min(beban_kerja)
        selisih = maks - min_val
        
        print(f"Iterasi {iterasi:2d}: {beban_kerja} | selisih={selisih}")
        
        # KONDISI BERHENTI: distribusi ideal tercapai
        if selisih <= batas_toleransi:
            print("\n" + "=" * 60)
            print(f"✅ DISTRIBUSI IDEAL TERCAPAI pada iterasi ke-{iterasi}")
            print(f"✅ Selisih akhir: {selisih} ≤ {batas_toleransi}")
            print("=" * 60)
            break
        
        # REDISTRIBUSI: pindahkan 1 unit dari tersibuk ke teringan
        idx_maks = beban_kerja.index(maks)
        idx_min = beban_kerja.index(min_val)
        beban_kerja[idx_maks] -= 1
        beban_kerja[idx_min] += 1
        time.sleep(0.1)  # simulasi waktu komputasi
    
    print(f"\nBeban AKHIR: {beban_kerja}")
    print(f"Rata-rata beban: {sum(beban_kerja)/len(beban_kerja):.2f}")
    print(f"Selisih maks-min: {max(beban_kerja) - min(beban_kerja)}")

# EKSEKUSI UNTUK NRP 028 (GENAP)
if __name__ == "__main__":
    distribusi_statis_tidak_merata(akhir_nrp=8, total_kerja=100, jumlah_prosesor=4)