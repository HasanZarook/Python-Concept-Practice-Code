sal=float(input('input your salary:'))
sca=float(input('input your scale:'))
if (sca>16):
    bonus=sal*40/100
    totalsalary=(sal+bonus)
    print('your total salary is:',totalsalary)
elif(sca<=16):
    bonus=sal*20/100
    totalsalary=(sal+bonus)
    print('your total salary is:',totalsalary)
