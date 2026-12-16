"""Fitur 7: Tips kurangi karbon & cegah karhutla."""

JUDUL = "Tips kurangi karbon & cegah karhutla"

BIRU_PASTEL = [
    "\033[38;5;195m",
    "\033[38;5;159m",
    "\033[38;5;153m",
    "\033[38;5;117m",
    "\033[38;5;111m",
    "\033[38;5;105m",
]
RESET = "\033[0m"


def jalankan():
    print("\n== 7. TIPS KURANGI KARBON & CEGAH KARHUTLA ==")

    tips = [
        "Transportasi: pakai KRL/bus, berbagi tumpangan, jalan kaki jarak dekat.",
        "Listrik: matikan perangkat standby, pakai LED, AC di 24-26 C.",
        "Memasak: pakai panci bertutup/presto.",
        "Makanan: kurangi daging sapi, ganti dengan ayam, ikan, atau nabati.",
        "Sampah: pilah sampah, kompos sisa makanan, kurangi plastik.",
    ]

    for i in range(len(tips)):
        print(f"  {BIRU_PASTEL[i]}* {tips[i]}{RESET}")