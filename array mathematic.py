import numpy

# 1. Membaca dimensi N dan M
n, m = map(int, input().split())

# 2. Membaca Array A (N baris)
a = numpy.array([input().split() for _ in range(n)], int)

# 3. Membaca Array B (N baris berikutnya)
b = numpy.array([input().split() for _ in range(n)], int)

# 4. Melakukan operasi aritmatika sesuai urutan tugas
print(numpy.add(a, b))
print(numpy.subtract(a, b))
print(numpy.multiply(a, b))
print(numpy.floor_divide(a, b))
print(numpy.mod(a, b))
print(numpy.power(a, b))
