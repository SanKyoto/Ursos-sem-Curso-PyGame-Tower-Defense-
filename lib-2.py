onda=1
qnt_zumbi_onda=2*onda
def proxima_onda(onda):
    onda += 1
    qnt_zumbi_onda = 2 * onda
    return onda, qnt_zumbi_onda
onda, qnt_zumbi_onda = proxima_onda(onda)

