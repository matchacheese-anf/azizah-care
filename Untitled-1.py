putaran = int(input("masukan jumlah putaran :"))
putaran += 1
for i in range(1, putaran + 1):
    print("putaran ke-", i)
print("putaran selesai!")

player = int(input("masukan poin player :"))
musuh = int(input("masukan poin musuh"))
while player > musuh:
    print("player menang")
    player += musuh
    print("poin player sekarang", player)
    musuh = int(input("masukan poin musuh"))
print("=============================")
print("Game over")