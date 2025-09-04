M=int(input('enter your maths marks:'))
E=int(input('enter your english marks:'))
S=int(input('enter your science marks:'))
avg=(M+E+S)/3
print('average:',avg)
if (avg>75):
    print('you are above standard')
    print('Admission granted')
else:
    print('Admission not granted')


