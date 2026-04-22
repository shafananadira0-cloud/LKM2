
class DompetDigital:
    def __init__(self, pemilik, saldo):
        self.pemilik = pemilik
        self.saldo = saldo

    def bayar_qr(self, jumlah):
        self.saldo -= jumlah
        print(f"{self.pemilik} membayar Rp{jumlah} via QR.")


dompet_budi = DompetDigital("Budi", 50000)
dompet_siti = DompetDigital("Siti", 1200000)


dompet_budi.bayar_qr(15000)
dompet_siti.bayar_qr(250000)
print(f"Saldo {dompet_budi.pemilik}: Rp{dompet_budi.saldo}")
print(f"Saldo {dompet_siti.pemilik}: Rp{dompet_siti.saldo}")
