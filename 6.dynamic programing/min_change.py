#DP(bottom-up) table을 채워야해서 오래 걸리지만 최적해 보장
def min_change_dp(n):
    #초기화
    coin=[-1]*max(6,n+1) 
    coin[0] = -1
    coin[1] = -1
    coin[2] = 1
    coin[3] = -1
    coin[4] = 2
    coin[5] = 1
    if n<=5:
        return coin[n]
    else:
        for i in range(6,n+1): #index 6 부터 table 생성
            if coin[i-2] == -1 and coin[i-5] == -1: #n-2와 n-5둘다 불가능한 조합 - 불가능
                coin[i] = -1
            elif coin[i-2] == -1: #n-2이 불가능한 조합 - n-5
                coin[i] = coin[i-5]+1
            elif coin[i-5] == -1: #n-5이 불가능한 조합 - n-2
                coin[i] = coin[i-2]+1
            else: #n원에서 2원 한개를 뺀것과 5원한개를 뺀것중 더 갯수가 적은 경우를 선택
                coin[i] = min(coin[i-2], coin[i-5])+1
        return coin[n]

#greedy: 무조건 뺄수 있을때까지 큰 동전으로 채움. -효율적이지만 최적해 보장x (해가 있어도 해를 찾지 못함) 
def min_change_greedy(n):
    coin = 0
    while n>=2:
        if n >=5:
            n-=5
        else:
            n-=2
        coin+=1
    if n==0:
        return coin
    else:
        return -1

if __name__ == '__main__':
    functions = {
        'DP':min_change_dp,
        'greedy':min_change_greedy
    }
    
    for name, f in functions.items():
        for i in range(10,20):
            print(f'[{i}원] {name}:최소 갯수:{f(i)}') 