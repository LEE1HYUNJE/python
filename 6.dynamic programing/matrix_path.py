'''
[i][j]까지의 최소 비용 계산
일반 재귀방식 - O(2^(i+j))
'''
def matrix_path_rec(mat,i,j):
    if i==0 and j==0: 
        return mat[0][0]
    elif i==0: #목적지가 첫 행 - 목적지 값 + 왼쪽까지의 cost
        return mat[0][j] + matrix_path_rec(mat,0,j-1)
    elif j==0: #목적지가 첫 열 - 목적지 값 + 위쪽까지의 cost
            return mat[i][0] + matrix_path_rec(mat,i-1,0)
    else: #목적지 값 + 위쪽/왼쪽까지의 cost중 작은 값
        return mat[i][j] + min(matrix_path_rec(mat,i,j-1),matrix_path_rec(mat,i-1,j))
'''
bottom-up: cost배열을 앞쪽부터 채우고 저장된 결과를 통해 최종 cost를 찾음-O(ij)
'''
def matrix_path_dp(mat, i, j):
    cost = [[0 for x in range(j+1)] for x in range(i+1)] #(i+1) x (j+1)크기의 cost 저장공간 생성
    cost[0][0] = mat[0][0] #0,0

    for x in range(1,j+1): #1~j
        cost[0][x] = cost[0][x-1]+mat[0][x] #첫 행은 반드시 왼쪽 cost + 현재 cost
    for x in range(1,i+1): #1~i
        cost[x][0] = cost[x-1][0]+mat[x][0] #첫 열은 반드시 위쪽 cost + 현재 cost

    for x in range(1,i+1):
         for y in range(1,j+1):
              cost[x][y] = mat[x][y] + min(cost[x-1][y],cost[x][y-1]) #목적지의 왼쪽/위쪽 중에 cost가 낮은 경로 선택

    return cost[i][j] #최종 목적지 까지의 cost

import time
if __name__ == '__main__':
    matrix = [[6,7,12,5],
              [5,3,11,18],
              [7,17,3,3],
              [8,10,14,9]]
    mat = [
        [ 6, 12,  3, 18,  9, 14,  2, 11,  7, 19],
        [14,  3, 19,  8, 11,  5, 16,  2, 13,  7],
        [ 9, 17,  4, 13,  2, 18, 10, 15,  6,  1],
        [ 2, 10, 15,  7, 16,  4, 19,  9, 12, 14],
        [18,  5, 11,  1, 14,  9,  6, 20,  3, 16],
        [ 7, 16,  8, 12,  3, 20, 13,  4, 17,  9],
        [11,  2, 14, 19,  6, 10,  1, 16,  8, 13],
        [15,  9,  6,  4, 17, 12,  8,  3, 19,  5],
        [ 4, 13, 20, 10,  8,  1, 15, 12,  5, 18],
        [19,  7,  1, 15, 12,  6, 11, 17,  4, 10]
    ]
    functions = {
            'recursive-O(2^(i+j))':matrix_path_rec,
            'DP-O(ij)':matrix_path_dp
        }

    for name, f in functions.items():
        start = time.perf_counter()
        print(f'경로 최솟값:{f(mat,9,9)}') 
        end = time.perf_counter()
        print(f"{name} 걸린 시간{end - start:.6f}초")
        
