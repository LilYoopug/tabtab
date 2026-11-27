# def linear(array, target):
#     for i in range(len(array)):
#         if array[i] == target:
#             return i
#     return -1

# niaw = [2, 3, 4, 6, 7,11,43,64,-13,543,73]
# target = int(input("Masukin"))
# cari = linear(niaw, target)

# if cari == -1:
#     print("Gak ketemu")
# else:
#     print(f"Ketemu di indeks {cari}")

# def quicksort(array):
#     if len(array) <= 1:
#         return array
    
#     pivot= array[0]
    
#     left = []
#     right = []
    
#     for i in array[1:]:
#         if i < pivot:
#             left.append(i)
#         else:
#             right.append(i)
    
#     return quicksort(left) + [pivot] + quicksort(right)

# print(quicksort(niaw))

# n = int(input("Masukan jumlah buku, maksimal 20 : "))

# if n > 20:
#     print("Maksimal 20 buku")
# else:
#     daftar = []
#     for i in range(n):
#         kode, hari = input(f"Masukin buku {i+1} : ").split()
#         daftar.append((kode, int(hari)))
    
#     biaya_list = []
#     for kode, hari in daftar:
#         if kode == "F":
#             biaya = min(hari, 7) * 2500 + max(hari - 7, 0) * 1500
#         else:
#             biaya = min(hari * 5000, 100000)
#         biaya_list.append(biaya)
            
#     for i in range(len(biaya_list)):
#         print(f"Buku ke {i+1} : Rp {(biaya_list[i]):,}".replace(",","."))
        
#     total = sum(biaya_list)
#     print(f"Biaya total : Rp {total:,}".replace(",","."))
