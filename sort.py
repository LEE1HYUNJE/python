


'''
선택 정렬: 가장 큰 수를 찾아서 뒤부터 채움
비교횟수 O(n^2)
이동횟수 3(n-1)
시간 복잡도 O(n^2)
'''
def selectionSort(array):
    for i in range(len(array)-1,0,-1): #최댓값을 넣을 index
        max_index = 0
        for j in range(1,i+1): #최댓값을 찾을 범위
            if(array[j]>array[max_index]):
                max_index = j
        array[i], array[max_index] = array[max_index], array[i] #범위 안의 최댓값을 뒤의 값과 교환
    return array
'''
버블 정렬: 왼쪽부터 바로 뒤칸과 비교해서 정렬 반복. 맨 뒤부터 채움
비교횟수 O(n^2)
이동횟수 최소 0(정렬 되어있는 경우), 최대 3*n^2(역으로 정렬 되어있는 경우)
시간 복잡도 O(n^2)

정렬 되어있는 경우 정렬 여부를 확인하면 O(n)
'''
def bubbleSort(array):
    for i in range(len(array)):
        for j in range(0,len(array)-i-1):
            if array[j]>array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]
    return array

def bubbleSort2(array):
    for i in range(len(array)):
        s = True
        for j in range(0,len(array)-i-1):
            if array[j]>array[j+1]:
                array[j], array[j+1] = array[j+1], array[j]
                s = False #정렬되어 있지 않음
        if s == True: #정렬되어 있으면 더 반복하지 않고 바로 종료
            return array
    return array
'''
삽입 정렬: i번째 index의 값을 앞부분의 정렬된 배열의 맞는 위치에 삽입
이미 정렬 되어있을때: 비교, 이동, 시간복잡도 O(n)
역으로 정렬 되어있을때: 비교, 이동, 시간복잡도 O(n^2)
'''
def insertionSort(array):
    for i in range(1,len(array)):
        newitem = array[i] #삽입할 값
        j = i-1
        while j>=0 and array[j]>newitem: #삽입할 위치 찾을때까지 한칸씩 뒤로 옮김
            array[j+1] = array[j]
            j-=1
        array[j+1] = newitem #삽입
    return array
'''
병합 정렬: 배열 크기가 1이 될때까지 균등하게 분할한 후 정렬하며 병합
시간복잡도 O(nlogn)
추가적인 저장공간 필요
'''

def mergeSort(array):
    if len(array)<=1: #분할된 배열의 크기가 1
        return array
    mid = len(array)//2 #절반으로 분할
    left = mergeSort(array[:mid]) #왼쪽 배열
    right = mergeSort(array[mid:]) #오른쪽 배열
    return merge(left, right) #왼쪽, 오른쪽 배열을 합치면서 정렬

def merge(left, right):
    result = [] #결과 저장용 추가 배열
    i=0
    j=0
    while i<len(left) and j<len(right): #한 배열의 모든 원소가 정렬될때까지
        #작은 원소를 결과 배열에 추가
        if left[i]>right[j]:
            result.append(right[j])
            j+=1
        else:
            result.append(left[i])
            i+=1
    while i<len(left): #왼쪽 배열에 원소가 남아있을때 처리
        result.append(left[i])
        i+=1
    while j<len(right):  #오른 배열에 원소가 남아있을때 처리
        result.append(right[j])
        j+=1
    return result
'''
퀵 정렬: pivot값을 기준으로 앞쪽은 pivot보다 작은 값을 가지는 배열, 뒤쪽은 pivot보다 큰 값을 가지는 배열로 비균등 분할
각 부분 배열을 다시 퀵 정렬
시간복잡도 최선:O(nlogn), 최악 O(n^2)-이미 정렬 되어있을때
최악의 경우 O(n^2)의 시간복잡도를 가지지만 평균적으로 가장 빠른 정렬 방법임
'''
def quickSort(array):
    if len(array)<=1:
        return array
    pivot = array[-1] #배열의 마지막 값을 pivot으로 선택
    left = [x for x in array if x<pivot] #array에서 pivot보다 작은 값을 left 배열로 만듦
    mid = [x for x in array if x==pivot] #array에서 pivot과 같은값을 mid 배열로 만듦
    right = [x for x in array if x>pivot] #array에서 pivot보다 큰 값을 right 배열로 만듦

    return quickSort(left)+mid+quickSort(right) #각 부분배열을 퀵정렬한 결과(정렬됨)을 pivot값과 합쳐서 정렬된 배열을 만듦

def quickSort2(array):
    if len(array)<=1:
        return array
    pivot = array[random.randint(0,len(array)-1)] #pivot을 random으로 선택 (최악의 경우 O(n^2)방지)
    left = [x for x in array if x<pivot]
    mid = [x for x in array if x==pivot]
    right = [x for x in array if x>pivot] 

    return quickSort2(left)+mid+quickSort2(right) 
'''
힙 정렬: heap-부모노드의 키값이 자식 노드의 키값보다 큰 완전이진트리 구조가 유지됨
힙 구성의 시간복잡도: O(n)
원소 삭제(최댓값 추출)의 시간 복잡도: O(logn) (percolateDown과 같음)
힙 정렬의 시간복잡도: 어떤 경우에도 O(nlogn)
'''
def percolateDown(array, k, n):
    child = 2*k+1 #k번 노드의 왼쪽 자식
    right = 2*k+2 #k번 노드의 오른쪽 자식
    if child<n: #child가 유효한 범위에 존재
        if right<n and array[child]<array[right]: #두 자식 중 오른쪽 자식이 더 큰값
            child = right #더 큰 자식의 index
        if array[k]<array[child]: #부모의 키 값이 자식의 키값보다 작음(heap의 성질 만족x)
            array[k], array[child] = array[child], array[k] #swap
            percolateDown(array,child,n) #교환한 자식의 위치에서 다시 실행

def buildHeap(array):
    n = len(array)
    for i in range((n-2)//2,-1,-1): #마지막 노드의 부모노드부터 시작해서 올라가면서 heap의 성질을 만족시킴
        percolateDown(array, i, n)

def deleteMax(array, n):
    max = array[0] #최대 힙에서 루트값이 항상 최댓값임
    array[0] = array[n-1]#마지막 노드의 값을 루트로 가져온 후 처리
    percolateDown(array, 0, n-1) #루트를 제거해서 힙 크기가 1줄어듬. 실제로 줄이면 정렬할 공간 부족
    return max

def heapSort(array):
    buildHeap(array)
    for i in range(len(array)-1, 0, -1):
        array[i] = deleteMax(array, i+1) #i가 len(array)-1이므로 len(array)를 전달
    return array

#test code
import time
import random
import sys
if __name__ == '__main__':
    sys.setrecursionlimit(200000)

    array_size = 10000
    #테스트용 배열
    randomList = [random.random() for i in range(array_size)] #랜덤 배열
    sortedList = [x for x in range(array_size)] #정렬된 배열
    inverseList = [x for x in range(array_size,0,-1)] #역으로 정렬된 배열
    lists = {
        "랜덤 배열":randomList, 
        "정렬된 배열":sortedList, 
        "역 정렬된 배열":inverseList
        }

    sortF = {
        "선택 정렬": selectionSort,
        "버블 정렬": bubbleSort,
        "버블 정렬2":bubbleSort2,
        "삽입 정렬": insertionSort,
        "병합 정렬": mergeSort,
        "퀵 정렬": quickSort,
        "퀵 정렬2": quickSort2,
        "힙 정렬": heapSort
        }
    for name, f in sortF.items():
        for t, l in lists.items():
            tmp = l.copy()
            #시간 측정
            start = time.perf_counter()
            f(tmp) #정렬 함수 실행
            end = time.perf_counter()
            print(f"{name}({t}) 걸린 시간{end - start:.6f}초")
