m1=int(input('Enter 1st subject marks:'))
m2=int(input('Enter 2nd subject marks:'))
m3=int(input('Enter 3rd subject marks:'))
m4=int(input('Enter 4th subject marks:'))
m5=int(input('Enter 5th subject marks:'))
sum=float((m1+m2+m3+m4+m5))
per=float((sum/500)*100)
if(per>90):
       print('A grade',per)
elif(per>60):
    print('b grade',per)
elif(per>35):
    print('C grade',per)
else:
    print("fail",per)




