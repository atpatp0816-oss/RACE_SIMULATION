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


score=int(input('점수 입력'))

if score >= 90:
    print('A')
elif score >= 80:
    print('B')
else:
    print('C')
    

#삼항 연산자 위에 있는 것과 표현이 다른 것일 뿐

# grade="합격" if score >= 60 else '불합격'
# print(grade)

score=int(input('점수 입력')) 
score = 'A' if score >= 90 else ('B' if score >= 80 else 'C')
print(score)




score=int(input("점수 입력"))
if score>=90:
    print('A')
elif score>=80:
    print ('B')
else:
    print('C')

