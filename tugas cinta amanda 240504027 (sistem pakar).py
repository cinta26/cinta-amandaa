ydef diagnosa_gejala():
    print("=== Sistem Diagnosa Sederhana (Rule-Based) ===")
    print("Jawab 'y' untuk Ya dan 'n' untuk Tidak pada gejala berikut:\n")

    # Input Gejala
    demam_ringan = input("Apakah mengalami demam ringan? (y/n): ").lower() == 'y'
    demam_tinggi = input("Apakah mengalami demam tinggi? (y/n): ").lower() == 'y'
    pilek = input("Apakah mengalami pilek? (y/n): ").lower() == 'y'
    batuk = input("Apakah mengalami batuk? (y/n): ").lower() == 'y'
    sesak_napas = input("Apakah mengalami sesak napas? (y/n): ").lower() == 'y'
    sakit_kepala = input("Apakah mengalami sakit kepala? (y/n): ").lower() == 'y'
    nyeri_otot = input("Apakah mengalami nyeri otot? (y/n): ").lower() == 'y'

    print("\n--- Hasil Diagnosa ---")

    # Implementasi Forward Chaining (Inferensi IF-THEN)
    if demam_ringan and pilek and batuk:
        print("Hasil: Flu")
        print("Alasan: Mengaktifkan R1 (Demam ringan + Pilek + Batuk)")
        
    elif demam_tinggi and batuk and sesak_napas:
        print("Hasil: Kemungkinan COVID")
        print("Alasan: Mengaktifkan R2 (Demam tinggi + Batuk + Sesak napas)")
        
    elif demam_tinggi and sakit_kepala and nyeri_otot:
        print("Hasil: Kemungkinan COVID")
        print("Alasan: Mengaktifkan R3 (Demam tinggi + Sakit kepala + Nyeri otot)")
        
    elif demam_tinggi and not (pilek or batuk or sesak_napas or sakit_kepala or nyeri_otot):
        print("Hasil: Demam Biasa")
        print("Alasan: Mengaktifkan R4 (Demam tinggi tanpa gejala lain)")
        
    else:
        print("Hasil: Perlu Pemeriksaan Lanjut")
        print("Alasan: Mengaktifkan R5 (Gejala tidak lengkap/tidak sesuai aturan)")

# Menjalankan program
if __name__ == "__main__":
    while True:
        diagnosa_gejala()
        print("\n" + "="*40 + "\n")
        ulangi = input("Coba skenario lain? (y/n): ").lower()
        if ulangi != 'y':
            break