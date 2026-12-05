from pathlib import Path
# A small shadow leads the way home before the boy is ready to follow.

STORY = """Bayanganku Pulang Dulu

Bima, delapan tahun, kaus bergaris, sandal biru dan merah, berdiri di pasar sore memegang plastik kosong. Di tembok warung, bayangannya menoleh sendiri, lepas dari kakinya, lalu berlari pulang.
"Eh! Tunggu!"
Ia mengejarnya melewati gerobak bakso, melompati genangan, menyeberangi jembatan bambu yang berderit. Bayangan itu menyusup di bawah pintu rumah gelap. Bima membukanya perlahan.
Di dalam, bayangannya duduk di kursi Ibu, menghadap dua piring kosong. Ia menepuk piring Bima, lalu menunjuk kompor.
Bima menyalakan lampu, menata piring, menghangatkan nasi sisa pagi, menuang air ke dua gelas. Bayangannya tetap duduk, kakinya bergoyang menunggu.
Pintu terbuka. Ibu masuk membawa nasi bungkus dan berhenti melihat meja siap.
"Kamu yang menata?"
Bima mengangguk. Ibu duduk, membuka bungkusan, membagi lauk ke piringnya dulu.
Di lantai, bayangan Bima kembali ke kakinya. Tapi tangan kecilnya tetap menggenggam tangan bayangan Ibu."""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
