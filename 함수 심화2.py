def vec(disp2):
    print(disp2[0])
    disp2[0]=10
disp=[1,2]
vec(disp)
print(disp)



def print_vec(vec): #1차 리스트를 출력하는 함수
    for i in range(len(vec)):
        print(vec[i],end=' ')
    



def print_mat(matrix): #2차 리스트를 출력하는 함수
    for i in range(len(matrix)):
        print_vec(matrix[i])
        print( )


mat=[[1,2],[4,2]]
print_mat(mat)






def sum_matrix(A,B): #행렬의 덧셈을 출력하는 함수

    c=[]
    for i in range (len(A)):
        c.append([])
        for j in range(len(A[i])):
            c[i].append(A[i][j]+B[i][j])
    return c
    

A=[[1,4,2],[1,5,3]]
B=[[2,1,5],[3,7,1]]
print(sum_matrix(A,B)[0])