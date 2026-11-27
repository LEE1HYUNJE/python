import numpy as np
'''
일반적인 재귀호출 - O(2^n)
'''
def fibo_rec(n):
    if n == 0: #f
        return 0
    if n == 1:
        return 1
    else:
        return fibo_rec(n-1) + fibo_rec(n-2)
'''
Dynamic programing-재귀 방식에서 중복적으로 호출되는 결과를 저장하여 재사용
한번 계산한 fibonacci 수열 값은 다시 호출하지 않고 메모리 배열에서 바로 찾음-O(n)
'''
#top-down:재귀 방식은 유지하면서 이미 저장된 결과가 있으면 호출 x
def fibo_dp_td(n):
    mem = [-1]*(n+1) #계산 결과를 저장할 배열 - 계산한 적 없으면 -1
    def fibo_mem(m):
        if m ==0:
            return 0
        if m==1:
            return 1
        if mem[m] == -1: #아직 fibo(m)의 계산 결과가 메모리에 없음
            mem[m] = fibo_mem(m-1) + fibo_mem(m-2) #재귀 호출로 계산
        return mem[m] #저장된 결과값으로 리턴
    return fibo_mem(n)

#bottom-up: 제일 하위의 결과값부터 찾아가면서 저장
def fibo_dp_bu(n):
    if n ==0:
        return 0
    if n==1:
        return 1
    fibo = [0]*(n+1)
    fibo[1] = 1

    for i in range(2,n+1):
        fibo[i] = fibo[i-1]+fibo[i-2]
    return fibo[n]

'''
피보나치 수열의 특성을 행렬 연산을 통해 divide & conquer 방식으로 풀이
'''
def matrix_mul(A,B): #numpy로 행렬 곱셈결과 반환
    return np.matmul(np.array(A),np.array(B)).tolist()
'''
[[1,1],[1,0]]^n 행렬의 [0][0]값은 fibo(n+1)
X^n = (X^2)^n/2 -짝수, X*(X^2)^n//2 -홀수
시간복잡도 O(logn)
'''
def matrix_power(A,n):
    if n>1:
        A = matrix_power(A, n//2) # A^n//2
        A = matrix_mul(A,A) #(A^n//2)^2
        if n%2!=0: #홀수면 [[1,1],[1,0]]한번 곱해줘야함
            A = matrix_mul(A,[[1,1],[1,0]])
    return A

def fibo_mat(n):
    if n==0:
        return 0
    if n==1:
        return 1
    X = [[1,1],[1,0]]
    Y = matrix_power(X, n-1) #fibo(n)을 구하려면 [[1,1],[1,0]]^n-1의 [0][0]
    return Y[0][0]

import time
if __name__ == '__main__':
    functions = {
        'recursive-O(2^n)':fibo_rec,
        'DP(top-down)-O(n)':fibo_dp_td,
        'DP(bottom-up)-O(n)':fibo_dp_bu,
        'divide & conquer-O(logn)':fibo_mat
    }
    n = 40
    for name, f in functions.items():
        start = time.perf_counter()
        print(f'fib{n} = {f(n)}')   
        end = time.perf_counter()
        print(f"{name} 걸린 시간{end - start:.6f}초")
