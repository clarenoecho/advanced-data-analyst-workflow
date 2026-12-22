def hitung_total_biaya(berat_kg, tarif_per_kg=12000, biaya_asuransi=0):
    """mengembalikan total biaya kirim (berat_kg * tarif_per_kg) + biaya_asuransi."""
    return (berat_kg * tarif_per_kg) + biaya_asuransi


def kategori_berat(berat_kg):
    """Mengembalikan "Ringan" (<= 2), "Sedang" (> 2 dan <= 10), atau "Berat" (> 10)."""
    if berat_kg <= 2:
        return "Ringan"
    elif berat_kg <= 10:
        return "Sedang"
    else:
        return "Berat"


def ringkas_pengiriman(daftar_paket):
    """Meringkas daftar paket.

    Parameter:
        daftar_paket: list of dict dengan key "berat_kg", "tarif_per_kg", dan "asuransi".

    Return:
        dict berisi "jumlah_paket", "total_pendapatan", dan "rata_rata_biaya".
    """
    jumlah_paket = len(daftar_paket)
    total_pendapatan = 0

    for paket in daftar_paket:
        total_pendapatan += hitung_total_biaya(
            paket["berat_kg"], paket["tarif_per_kg"], paket["asuransi"]
        )

    rata_rata_biaya = total_pendapatan / jumlah_paket if jumlah_paket else 0

    return {
        "jumlah_paket": jumlah_paket,
        "total_pendapatan": total_pendapatan,
        "rata_rata_biaya": rata_rata_biaya,
    }


if __name__ == "__main__":
    print(hitung_total_biaya(3))
    print(kategori_berat(3))
    contoh = [{"berat_kg": 1, "tarif_per_kg": 10000, "asuransi": 2000}]
    print(ringkas_pengiriman(contoh))