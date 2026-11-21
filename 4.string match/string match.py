#brute force - O(mn)
def bruteForce(text, pattern):
    for i in range(len(text)-len(pattern)+1):
        j=0
        while j<len(pattern) and text[i+j] == pattern[j]:
            j+=1
        if j == len(pattern):
            return i
    return -1 #일치하는 string 없음

#KMP - 비교한 부분을 다시 비교하지 않으므로 O(n)
def kmp_search(text, pattern):
    border = make_kmp_table(pattern)
    m = 0
    i = 0
    while m+i<len(text):
        if pattern[i] == text[m+i]: #i번째까지 패턴과 text가 일치함
            if i==(len(pattern)-1): #pattern의 마지막 index까지 일치함
                return m #일치하는 string은 m부터
            i+=1
        else: #일치하지 않음
            if border[i] > -1:
                m = m + (i-border[i]) #지금까지 일치한 길이(i) - 일치 prefix 길이. 만큼 이동해서 다시 일치여부 확인
                i = border[i] #일치하는 prefix만큼은 비교 했으니까 다음 칸부터 비교
            else: #첫글자부터 일치 x 
                i=0
                m+=1
    return -1 #일치하는 string 없음

def make_kmp_table(pattern):
    border = [-1] * (len(pattern)+1) #패턴보다 1칸 크게, -1로 초기화
    i=0 #prefix 테이블 index
    j=-1 
    while i <len(pattern):
        while j>=0 and pattern[i] != pattern[j]:
            j = border[j] 
        i+=1
        j+=1 #일치 prefix가 계속되면 j는 일치 prefix만큼 증가(while문에서 초기화 안됨)
        border[i] = j #i앞에서 일치한 prefix길이
    return border

#Boyer-Moore 일반적으로 O(n) 보다 적게 걸림. 그러나 최악의 경우 O(mn)
def Boyer_Moore_search(text, pattern):
    i=0
    BCT = buildBCT(pattern)
    GST = buildGST(pattern)
    while i <= len(text)-len(pattern):
        for j in range(len(pattern)-1, -1, -1): #pattern의 뒤부터 일치여부 확인
            if text[i+j] != pattern[j]: #패턴과 일치 x
                i+=max(GST[j], (j-BCT[ord(text[i+j])]))
                break
            if j==0:
                return i
    return -1 #일치하는 string x

def buildBCT(pattern):
    BCT = [-1]*256 #ASCII코드
    for i in range(len(pattern)):
        BCT[ord(pattern[i])] = i #각 문자의 가장 뒤쪽에 있는 index로 덮어 씌워짐
    return BCT

#=========성능 비교용 외부 코드 =============
def buildGST(pattern):
    m = len(pattern)
    suffix = [0] * m
    GST = [m] * m  # 처음부터 m으로 초기화하면 중간의 초기화 루프를 생략할 수 있습니다.

    # 1. suffix 배열 계산
    suffix[m - 1] = m
    g = m - 1
    f = m - 1  # i > g 조건이 참일 때 f가 참조될 수 있으므로 초기값 지정

    for i in range(m - 2, -1, -1):
        if i > g and suffix[i + m - 1 - f] < i - g:
            suffix[i] = suffix[i + m - 1 - f]
        else:
            if i < g:
                g = i
            f = i
            while g >= 0 and pattern[g] == pattern[g + m - 1 - f]:
                g -= 1
            suffix[i] = f - g

    # 2. GST 계산 (Case 2: 접미사의 일부가 패턴의 접두사와 일치하는 경우)
    j = 0
    for i in range(m - 1, -1, -1):
        if suffix[i] == i + 1:
            while j < m - 1 - i:
                if GST[j] == m:
                    GST[j] = m - 1 - i
                j += 1

    # 3. GST 계산 (Case 1: 일치한 접미사가 패턴 내 다른 곳에 재등장하는 경우)
    for i in range(0, m - 1):
        GST[m - 1 - suffix[i]] = m - 1 - i

    return GST

import time
import random
import string
if __name__ == '__main__':
    #테스트용 문자열
    pattern = "python_string_match"
    random_text = "".join(random.choices(string.ascii_lowercase + " ", k=50000))+pattern #맨 마지막에 string이 있을때
    wpattern = "a"*500 + "b"
    worst_text = ("a" * 50000)+wpattern
    texts = {
        random_text:pattern,
        worst_text:wpattern
        }

    functions = {
        "brute force": bruteForce,
        "KMP": kmp_search,
        "Boyer-Moore":Boyer_Moore_search
        }
    for t, p in texts.items():
        print("============")
        for name, f in functions.items():      
            #시간 측정
            start = time.perf_counter()
            f(t,p) #함수 실행
            end = time.perf_counter()
            print(f"{name}걸린 시간{end - start:.6f}초")
