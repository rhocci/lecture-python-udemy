int_bin = 0b10101   # 2진법
int_oct = 0o777     # 8진법
int_hex = 0xA5F     # 16진법

int_bin_type = str(type(int_bin))
int_oct_type = str(type(int_oct))
int_hex_type = str(type(int_hex))

int_plus = 123 + int_bin + int_hex # 상호간 계산 가능

pass

import sys

# 각 정수가 차지하는 바이트 수
int_size_1 = sys.getsizeof(1)
int_size_2 = sys.getsizeof(365)
int_size_3 = sys.getsizeof(9999999)

int_size_4 = sys.getsizeof(100 ** 10) # 100의 10승
int_size_5 = sys.getsizeof(100 ** 100) # 100의 100승

pass