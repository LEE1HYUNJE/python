import time
import random
from BST import BST
from RBtree import RBtree

N = 10000
'''
랜덤 데이터와 정렬된 데이터를 삽입할때 연산속도 테스트
랜덤 데이터의 경우 BST외 RBtree모두 O(nlogn)의 시간복잡도를 가짐 (h = nlogn)
정렬된 데이터의 경우 BST는 skewed tree가 되므로 O(n)의 시간 복잡도를 가짐 (h=n)
'''
random_data = random.sample(range(N * 10), N) 
sorted_data = list(range(N))

for name, data in [("무작위", random_data), ("오름차순", sorted_data)]:
    bst = BST()
    rbt = RBtree()

    t0 = time.perf_counter()
    for x in data:
        bst.insert(x)
    bst_time = time.perf_counter() - t0

    t0 = time.perf_counter()
    for x in data:
        rbt.insert(x)
    rbt_time = time.perf_counter() - t0

    print(f"[{name}] BST: {bst_time:.5f}초 / RBtree: {rbt_time:.5f}초")