import pandas as pd
import os
import time

data1 = {
    'Harga': [],
    'Admin': [],
    'Total': []
}
data2 = {
    'Dana Masuk |': [],
    'Admin': [],
    ' | Uang Keluar': []
}

def topUpDana():
    os.system('cls')
    global data1
    df = pd.DataFrame(data1)
    totalHarga = 0
    totalAdmin = 0
    totalTotal = 0
    run = True
    while run:

        harga = int(input('MASUKAN NOMINAL PEMBELIAN >>> '))

        admin = 0
        if harga < 100000 and harga > 0:
            admin = 3000
        elif harga >= 100000 and harga < 1000000:
            admin = 5000
        elif harga < 0:
            break
        else:
            admin = 10000

        total = int(harga+admin)

        newData = pd.DataFrame({
            'Harga': [f'{harga:5,.0f}'],
            'Admin': [f'{admin:5,.0f}'],
            'Total': [f'{total:5,.0f}']
        })

        totalHarga = totalHarga + harga
        totalAdmin = totalAdmin + admin
        totalTotal = totalTotal + total

        os.system('cls')
        df = pd.concat([df, newData], ignore_index=True)
        print(df)
        print()
        print(f'TOTAL PENGELUARAN: Rp {totalHarga:10,}')
        print(f'TOTAL PENDAPATAN : Rp {totalTotal:10,}')
        print(f'TOTAL PROFIT     : Rp {totalAdmin:10,}')

def tarikDana():
    os.system('cls')
    global data
    df = pd.DataFrame(data2)
    totalHarga = 0
    totalAdmin = 0
    totalTotal = 0
    run = True
    while run:

        harga = int(input('MASUKAN NOMINAL PENARIKAN >>> '))

        admin = 0
        if harga < 100000 and harga > 0:
            admin = 3000
        elif harga >= 100000 and harga < 1000000:
            admin = 5000
        elif harga < 0:
            break
        else:
            admin = 10000

        total = int(harga-admin)

        newData = pd.DataFrame({
            'Dana Masuk |': [f'{harga:5,.0f}'],
            'Admin': [f'{admin:5,.0f}'],
            ' | Uang Keluar': [f'{total:5,.0f}']
        })

        totalHarga = totalHarga + harga
        totalAdmin = totalAdmin + admin
        totalTotal = totalTotal + total

        os.system('cls')
        df = pd.concat([df, newData], ignore_index=True)
        print(df)
        print()
        print(f'TOTAL PEMASUKAN  : Rp {totalHarga:10,}')
        print(f'TOTAL PENGELUARAN: Rp {totalTotal:10,}')
        print(f'TOTAL PROFIT     : Rp {totalAdmin:10,}')

while True:
    os.system('cls')
    print("PILIH MODE KALKULATOR")
    print("1. Topup Dana")
    print("2. Tarik Dana")
    print("3. Tutup Kalkulator")
    print("-----------------------")
    mode = input("MASUKAN INPUT>> ")

    if mode == '1':
        topUpDana()
    elif mode == '2':
        tarikDana()
    elif mode == '3':
        os.system('cls')
        print("Sehat sehat mas bro")
        time.sleep(1)
        print("Bye!!!")
        time.sleep(1)
        break
    else:
        os.system('cls')
        print("INPUT TIDAK VALID")
        time.sleep(1)