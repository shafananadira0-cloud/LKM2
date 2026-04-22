from dompet_digital import DompetDigital

dompet_budi = DompetDigital("Budi", 50000)
dompet_siti = DompetDigital("Siti", 1200000)


dompet_budi.bayar_qr(15000)
dompet_siti.bayar_qr(250000)

dompet_budi.tambah_saldo(20000)
dompet_budi.transfer(dompet_siti, 30000)

print(f"Saldo {dompet_budi.pemilik}: Rp{dompet_budi.get_saldo()}")
print(f"Saldo {dompet_siti.pemilik}: Rp{dompet_siti.get_saldo()}")