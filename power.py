def power_iter(base, exp): #단순 반복문-O(n)
    result = 1
    for i in range(exp):
        result *=base
    return result

def power_iter2(base, exp):
    result = 1
    while exp>0:
        if exp%2!=0: #홀수 - base*(base^2)^(exp-1)/2
            result *=base
        base *=base
        exp//=2
    return result

#divide and conquer
def power_rec(base, exp): #재귀-O(logn)
    if exp == 1:
        return base
    elif exp == 0:
        return 1
    elif exp%2==0: #짝수-(base^2)^exp/2
        return power_rec(base*base, exp//2)
    else: #홀수-base*(base^2)^(exp-1)/2
        return base*power_rec(base*base,(exp-1)//2)

import time
if __name__ == '__main__':
    functions = {
        'iterative-n':power_iter,
        'iterative-logn':power_iter2,
        'recursive':power_rec
    }
    for name, f in functions.items():
        start = time.perf_counter()
        f(2,100000)   
        end = time.perf_counter()
        print(f"{name} 걸린 시간{end - start:.6f}초")
