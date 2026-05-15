# #기본 함수
# def greet(name):
#     return f"안녕,{name}"

# #기본값 매게변수
# def greet(name,team='공대'):
#     return f"{name}({team})"

# print(greet("유리","DAQ"))

# #여러값 반환 tuple
# def calc(a,b):
#     return a+b,a*b
# print(calc(5,4))

# total, product = calc(3,4)
# print(total, product)

# class Student:
#     def __init__(self,name:str,score:int):
#         self.name = name
#         self.score = score
#     def get_grade(self)->str:
#         return'A' if self.score>= 90 else 'B'
#     def __str__(self)-> str:
#         return f'{self.name}:{self.score}점'   

# s1=Student('박태현',100)
# print(s1.get_grade())
# print(s1.__str__())




# count=0
# while count<3:
#     print(count)
#     count+=1


# # break/continue

# for i in range(10):
#     if i == 5:
#         break #즉시 탈출
#     if i%2==0:
#         continue #다음 반복으로
#     print(i)

# #zip-두 리스트 동시 순회 
# names = ['짱구','철수','유리']
# scores= [90,85,92]
# for a,b in zip (names,scores):
#     print(f'{a}:{b}점')


# score=int(input('점수 입력'))

# if score >= 90:
#     print('A')
# elif score >= 80:
#     print('B')
# else:
#     print('C')
    

# #삼항 연산자 위에 있는 것과 표현이 다른 것일 뿐

# # grade="합격" if score >= 60 else '불합격'
# # print(grade)

# score=int(input('점수 입력')) 
# score = 'A' if score >= 90 else ('B' if score >= 80 else 'C')
# print(score)




# score=int(input("점수 입력"))
# if score>=90:
#     print('A')
# elif score>=80:
#     print ('B')
# else:
#     print('C')




# age=20 #선언 붙필요
# name='짱구'
# pi=3.14 
# is_ok=True
# print(is_ok)
# print(name)
# print(age)
# students = ['찡구','철수', '유리', '맹구', '훈이']
# print(students[0])
# print(students[-1]) #훈이
# print(students[1:3])
# print(students[2:3])

# print(students[::2]) #간격 2
# students.append('이돈집')
# print(students)
# students.insert(0,'행돈')
# print(students)
# print(len(students)) #len은 행의 길이
# sorted(students)


# print(sorted(students)) 

# students.pop()
# # print(students)
# # students.remove('찡구')
# print(students)




# numbers=[5,7,3,4,5]
# print(sorted(numbers)) #sorted 숫자 오름차순으로 배열
# print(len(numbers))
# numbers.append('짱구') #리스트 이름. append('')
# print(numbers)

# student = {'name': '짱구', 'score':85,'grade':'B','passed':True}
# print(student['score'])
# print(student.get('grade'))

# student['team']='DAQ'
# print(student)
# student.update({'year':2026})
# print(student)
# print(student.keys())
# print(student.values())

# student.update({'rank':'-'})
# student['reww']=87
# print(student)


# #순회
# for k,v in student.items():
#     print(f'{k}:,{v}')




k=0
a=[]
for i in range (4):
    a.append([])
    for j in range(3):
        a[i].append(k+1)
        k+=1    
print(a)


b=[]
for i in range (3):
    b.append(i+1)
print(b)




c=[]
for i in range (len(a)):
    total=0
    for j in range (len(a[i])):
       total+=(a[i][j]*b[j])
    c.append(total)
print(c)





def calc(a):
    b=[]
    for i in range (len(a[0])):
        b.append(i+1)
    
    c=[]
    for i in range (len(a)):
        total=0
        for j in range (len(a[i])):
            total+=(a[i][j]*b[j])
        c.append(total)
    print(c)
    


a=[[1,2,3],[4,5,6],[7,8,9],[10,11,12]]
calc(a)



def mul(a,b):
    c=a*b
    

    return c
          

A=int(input('값을 입력하시오'))
B=int(input('값을 입력하시오'))
C=int(input('값을 입력하시오'))
D=int(input('값을 입력하시오'))

print(mul(mul(mul(A,B),C),D))






def area(node):
    area=0
    for i in range(len(node)-1):
        area+=(node[i+1][0]-node[i][0])*(node[i+1][1]+node[i][1])/2

    return area


node=[[0,4],[1,7],[4.5,3.2],[7.8,5],[10,3]]
print(area(node))