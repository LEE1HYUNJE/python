'''
knapscak problem(DP)
k개 물건의 가치가 각각 b(k), 크기가 w(k)일때 한정된 공간 W에 최대한의 가치를 가지는 물건으로 채우기
B[k,w]: k번째 물건까지만 고려할때의 최대 이익
w(k)>w면 k번째 물건을 넣을 수 없음-B[k,w] = B[k-1,w]
w(k)<=w면 k번째 물건을 넣을 수 있음 - 넣는것 B[k-1,w-w(k)]+b(k) 과 넣지 않는것 B[k-1,w] 중 이익이 큰 걸 선택
'''
def knapsack(b, w, W): #b/w 각 물건의 가치/무게리스트, W: 제한 무게 
    n = len(w) #물건 총 개수
    B = [[0]*(W+1) for x in range(n+1)] #(n+1)x(W+1)테이블

    #index를 1~n으로 맞추기
    b = [0] + b 
    w = [0] + w
    #테이블 생성- bottom-up
    #시간복잡도 O(nW) 
    #1행부터 ( 0행은 B = 0(아무 물건도 고려안함))
    for i in range(1,n+1):
        for j in range(W+1): 
            if w[i]<=j: #i번째 물건의 무게가 제한보다 가볍고
                if B[i-1][j-w[i]] + b[i] > B[i-1][j]: #i번째 물건을 넣은 이득이 더 클때
                    B[i][j] = B[i-1][j-w[i]] + b[i]
                else: #i번째 물건을 안넣는 이득이 클때
                    B[i][j] = B[i-1][j]
            else: #i번째 물건을 넣을 수 없음
                B[i][j] = B[i-1][j]
    
    #넣을 물건 찾기 - 테이블의 맨 뒤에서부터 탐색
    items =[]
    i = n
    j = W
    while i>0 and j>0:
        if B[i-1][j]!=B[i][j]: #i번째 물건을 넣은 이익과 안넣은 이득이 다름 - i번째 물건을 넣었음
            items.append(i)
            j-=w[i] #i번째 물건의 무게만큼 공간을 빼고 i-1까지 고려 
            i-=1
        else: #i번째 물건을 넣지 않았음
            i-=1
    return items

if __name__ == '__main__':
    b = [3,4,5,6]
    w = [2,3,4,5]
    W = 5
    print(f'공간 {W}에서 최대 이익을 위한 물건{knapsack(b,w,W)}')

    b = [15,20,9,14]
    w = [3,5,3,4]
    W = 10
    print(f'공간 {W}에서 최대 이익을 위한 물건{knapsack(b,w,W)}')