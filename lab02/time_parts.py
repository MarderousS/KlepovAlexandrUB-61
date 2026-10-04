total_seconds=int(input('Количество секунд:'))
c=total_seconds//3600
ost1=total_seconds-(c*3600)
m=ost1//60
ost2=total_seconds-(c*3600)-(m*60)
print(f'{c} ч {m} м {ost2} с')
