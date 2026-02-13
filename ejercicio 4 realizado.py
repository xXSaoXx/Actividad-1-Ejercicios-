class edades:
    def calcular_edalber(edjuan):
        return (2/3) * edjuan
    def calcular_edana(edjuan):
        return (4/3) * edjuan
    def calcular_edmama(edjuan, edalber, edana):
        return edjuan + edalber + edana
    
edjuan = 9 

edalber = edades.calcular_edalber(edjuan)
edana = edades.calcular_edana(edjuan)
edmama = edades.calcular_edmama(edjuan, edalber, edana)

print(f"Edad de juan: {edjuan}")
print(f"Edad de albert: {edalber}")
print(f"Edad de ana: {edana}")
print(f"Edad de mama: {edmama}")