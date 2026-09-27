class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None #앞 노드
        self.next = None #뒷 노드

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
    
    def insert_first(self, data):
        new_node = Node(data)

        #리스트가 비어 있을 경우
        if self.head == None:
            self.head = new_node
            self.tail = new_node
            return
        #리스트의 맨 앞에 삽입
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node


    def insert_last(self, data):
        new_node = Node(data)

        #리스트가 비어 있을 경우
        if self.head == None:
            self.head = new_node
            self.tail = new_node
            return
        #리스트의 맨 뒤에 삽입
        new_node.prev = self.tail
        self.tail.next = new_node
        self.tail = new_node


    #target이 tail일때 <<<< self.tail = new_node 가 되야함
    def insert_after(self, target, data): #target 갚을 가지는 노드 뒤에 삽입
        new_node = Node(data)

        #리스트가 비어 있을 경우
        if self.head == None:
            self.head = new_node
            self.tail = new_node
            return
        #target 노드 탐색
        current = self.head
        while current is not None: #head부터 tail방향으로 탐색
            if current.data == target: #탐색 성공
                if current == self.tail:
                    self.insert_last(data)
                    return
                else:                    
                    #뒷 노드 연결
                    new_node.next = current.next
                    current.next.prev = new_node
                    #앞 노드 연결
                    current.next = new_node
                    new_node.prev = current
                    return
            #다음 노드 탐색
            current = current.next

        #target값 존재 x (current = None)
        print("해당 값을 가지는 노드는 존재하지 않습니다.")

    #head/tail 삭제시 재설정 필요
    def delete_first(self): #리스트의 첫 노드 삭제
        #리스트가 비어 있을 경우
        if self.head == None:
             return
        #노드가 1개 일때
        if self.head == self.tail:
            self.head = None
            self.tail = None
            return
        #노드가 2개이상
        self.head = self.head.next
        self.head.prev = None

    def delete_last(self): #리스트의 마지막 노드 삭제
        #리스트가 비어 있을 경우
        if self.head == None:
            return
        #노드가 1개 일때
        if self.head == self.tail:
            self.head = None
            self.tail = None
            return
        #노드가 2개이상
        self.tail = self.tail.prev
        self.tail.next = None

    def delete(self, data): #data값을 가지는 첫 노드 삭제
        current = self.head

        while current is not None: #head부터 tail방향으로 탐색
            if current.data == data: #탐색 성공
                #삭제할 노드가 head일때
                if current == self.head:
                    self.delete_first()
                    return
                #삭제할 노드가 tail일때
                elif current.next == None:
                    self.delete_last()
                    return
                else:
                    current.prev.next = current.next
                    current.next.prev = current.prev
                    return
            current = current.next

        #target값 존재 x (current = None)
        print("해당 값을 가지는 노드는 존재하지 않습니다.")

    def search(self,data): #data 값을 가지는 노드 탐색하여 반환/없으면 None
        current = self.head
        while current is not None: #head부터 tail방향으로 탐색
            if current.data == data: #탐색 성공
                return current

            current = current.next 

        #target값 존재 x (current == None)
        return None
    
    def print_forward(self): #head->tail 방향 출력
        current = self.head
        while current is not None: #head부터 tail방향으로 탐색
            print(f"[{current.data}]",end="-")
            current = current.next
        print() 

    def print_backward(self): #tail->head 방향 출력
        current = self.tail
        while current is not None: #head부터 tail방향으로 탐색
            print(f"[{current.data}]", end="-")
            current = current.prev
        print()
    

#gemini 테스트 코드
def run_all_tests():
    dll = DoublyLinkedList()

    print("=== 1. 빈 리스트에서의 예외 테스트 ===")
    dll.delete_first()
    dll.delete_last()
    dll.delete(10)
    # head와 tail이 정상적으로 None을 유지하는지 확인
    print(f"▶ 빈 리스트 상태 | head: {dll.head}, tail: {dll.tail}")


    print("\n=== 2. 단일 노드 삽입 및 삭제 (head==tail 상태 확인) ===")
    dll.insert_first(10)
    print(f"▶ 10 삽입 후 | head: {dll.head.data}, tail: {dll.tail.data} (head와 tail이 같아야 함)")
    
    dll.delete_first()
    print(f"▶ 단일 노드 삭제 후 | head: {dll.head}, tail: {dll.tail} (둘 다 None이어야 함)")

    dll.insert_last(20)
    print(f"▶ 20 삽입 후 | head: {dll.head.data}, tail: {dll.tail.data}")
    
    dll.delete_last()
    print(f"▶ 단일 노드 삭제 후 | head: {dll.head}, tail: {dll.tail}")


    print("\n=== 3. 다중 노드 기본 삽입 ===")
    dll.insert_last(20)
    dll.insert_last(30)
    dll.insert_first(10)
    print(f"▶ 다중 노드 삽입 후 | head: {dll.head.data}, tail: {dll.tail.data}")
    print("정방향:", end=" ")
    dll.print_forward()   # [10]-[20]-[30]-


    print("\n=== 4. insert_after 처리 (tail 갱신 확인) ===")
    dll.insert_after(20, 25)   # 중간 삽입
    dll.insert_after(30, 40)   # tail(30) 뒤에 40 삽입
    
    # 여기서 tail이 30에서 40으로 정상 갱신되었는지 확인!
    print(f"▶ tail 뒤에 40 삽입 후 | head: {dll.head.data}, tail: {dll.tail.data} (tail이 40이어야 함)")
    print("정방향:", end=" ")
    dll.print_forward()   # [10]-[20]-[25]-[30]-[40]-


    print("\n=== 5. delete 특정 노드 삭제 (head/tail 갱신 확인) ===")
    dll.delete(10)   # 현재 head(10) 삭제
    print(f"▶ head(10) 삭제 후 | head: {dll.head.data}, tail: {dll.tail.data} (head가 20이어야 함)")
    
    dll.delete(40)   # 현재 tail(40) 삭제
    print(f"▶ tail(40) 삭제 후 | head: {dll.head.data}, tail: {dll.tail.data} (tail이 30이어야 함)")
    
    dll.delete(25)   # 중간 노드 삭제
    print(f"▶ 최종 리스트 상태 | head: {dll.head.data}, tail: {dll.tail.data}")
    print("정방향:", end=" ")
    dll.print_forward()   # [20]-[30]-

# 테스트 실행
run_all_tests()
'''
#test code
if __name__ == '__main__':

    # --------------------------------
    # Test
    # --------------------------------

    L = DoublyLinkedList()

    # 삽입 테스트
    L.insert_first(20)
    L.insert_first(10)
    L.insert_last(30)
    L.insert_last(40)

    print("Forward:")
    L.print_forward()
    # 예상 결과: 10 20 30 40

    print("Backward:")
    L.print_backward()
    # 예상 결과: 40 30 20 10


    # 중간 삽입 테스트
    L.insert_after(20, 25)

    print("After insert:")
    L.print_forward()
    # 예상 결과: 10 20 25 30 40


    # 삭제 테스트
    L.delete_first()
    L.delete_last()
    L.delete(25)

    print("After delete:")
    L.print_forward()
    # 예상 결과: 20 30


    # 탐색 테스트
    node = L.search(30)

    if node is not None:
        print("Found:", node.data)
    else:
        print("Not found")

    # 예상 결과: Found: 30
    '''