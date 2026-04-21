def TenToX(n,x):
    whole_part_n = int(abs(n))
    fraction_part_n = abs(n) - whole_part_n
    wn = ''
    fn = ''
    eps = 6

    if whole_part_n == 0:
        wn = '0'
    while whole_part_n:
        wn = str(whole_part_n % x) + wn
        whole_part_n //= x

    for i in range(eps):
        fraction_part_n *= x
        fn += str(int(fraction_part_n))
        fraction_part_n -= int(fraction_part_n)
    if abs(n) == -n:
        wn = '-' + wn
    if fn != 0:
        result = float(wn + '.' + fn)
    else:
        result = int(wn + '.' + fn)

    return result

print(TenToX(-123.456,7))
def xToTen(n, x):
    eps = 6
    n_str = str(n)
    check_str = n_str.replace('.', '').lstrip('+-')
    for sign in check_str:
        if int(sign) > x - 1:
            raise ValueError(f'В системе с основанием {x} содержатся только цифры от 0 до {x-1}')
    whole_part_n = str(int(abs(float(n))))
    fraction_part_n = str(abs(float(n)) - abs(int(float(n))))[2:]
    wn = 0
    fn = 0.0
    for i in range(len(whole_part_n)):
        cur_num = int(whole_part_n[len(whole_part_n) - 1 - i])
        wn += cur_num * (x ** i)
    for j in range(len(fraction_part_n)):
        fcur_cum = int(fraction_part_n[j])
        fn += fcur_cum * (x ** (-(j + 1)))
    fn_str = str(fn)
    if '.' in fn_str:
        frac_trim = fn_str.split('.')[1][:eps]
    else:
        frac_trim = '0'
    wn_str = str(wn)
    if float(n) < 0:
        wn_str = '-' + wn_str
    result = float(wn_str + '.' + frac_trim)
    return result

print(xToTen(-234.31226, 7))

