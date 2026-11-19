class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
'''
binary search tree
왼쪽 서브트리의 키값은 항상 루트 키값보다 작음
오른쪽 서브트리의 키값은 항상 루트 키값보다 큼
'''
class BST:
    def __init__(self):
        self.root = None
    #재귀를 사용한 insert
    def insertRecursive(self, key):
        self.root = self.insRecursive(self.root, key)
        
    def insRecursive(self, t, key):
        if t ==None: #빈 트리
            return TreeNode(key) #루트노드 만들어서 반환
        if key < t.key: #현재 노드의 키값이 더 큼-> 왼쪽 서브트리에서 삽입
            t.left = self.insRecursive(t.left, key)
            return t
        else: #현재 노드의 키값이 더 작음-> 오른쪽 서브트리에서 삽입
            t.right = self.insRecursive(t.right, key)
            return t
        
    #재귀를 사용하지 않은 insert
    def insert(self,key):
        r = TreeNode(key) #삽입할 노드 생성
        if self.root==None: #빈 트리면 r이 루트
            self.root = r
        else:
            parent = None
            tmp = self.root
            while tmp != None: #tmp값이 null이 될때까지(tmp가 삽입할 위치일때까지)
                parent = tmp #삽입할 위치 확인을 위해 부모노드 기억
                if key<tmp.key: #현재 노드보다 작은 키 -> 왼쪽에서 삽입
                    tmp = tmp.left
                else: #현재 노드보다 큰 키 -> 오른쪽에서 삽입
                    tmp = tmp.right
            #삽입할 위치 발견 - tmp값은 null이고 parent는 삽입할 위치의 부모노드
            if key<parent.key: #부모노드보다 작은 키 - 왼쪽에 삽입
                parent.left = r
            else: #부모노드보다 큰 키 - 오른쪽에 삽입
                parent.right = r
    def search(self, key):
        return self._search(self.root, key)
    
    def _search(self, t, key):
        if t==None or t.key==key: #키값을 찾았거나 트리가 비어있음 - 해당 노드 반환
            return t
        if key<t.key: #현재 노드의 키값이 더 큼-> 왼쪽 서브트리에서 탐색
            return self._search(t.left, key)
        else: #현재 노드의 키값이 더 작음-> 오른쪽 서브트리에서 탐색
            return self._search(t.right, key)

    def delete(self, key):
        p = None
        r = self.root
        while r != None and r.key != key: #r:삭제할 노드 search
            p = r #r의 부모노드 기억
            if r.key > key:
                r = r.left
            else:
                r = r.right
        if r == None: #삭제할 노드 존재 x
            return
        #부모노드가 가리키는 삭제할 노드를 바꿔줌
        if r == self.root:
            self.root = self.deleteNode(r)
        elif r == p.left:
            p.left = self.deleteNode(r)
        else :
            p.right = self.deleteNode(r)

    def deleteNode(self, r):
        if r.left==None and r.right==None: #삭제할 노드가 자식x
            return None
        elif r.right==None: #왼쪽 자식만 존재
            return r.left
        elif r.left==None: #오른 자식만 존재
            return r.right
        else: #자식이 두개 - 오왼왼왼... 자신보다 큰 노드중 가장 작은 노드로 교체
            s = r.right #오른 자식
            while s.left!=None: #왼쪽끝까지 이동
                parent = s #삭제할 위치의 부모 기억
                s = s.left 
            r.key = s.key #s:삭제할 위치(key보다 큰 최솟값)
            if s==r.right: #r의 오른쪽 자식이 왼쪽 자식이 없음
                r.right = s.right
            else:
                parent.left = s.right #s는 오른쪽 자식만 있음
            return r
        
    def inorder(self): #트리 검사용 중위 순회 코드 (왼-루트-우 순서)
        self._inorder(self.root)
        print() #줄바꿈

    def _inorder(self, t):
        if t is not None:
            self._inorder(t.left)
            print(t.key, end=" ")
            self._inorder(t.right)

if __name__ == "__main__":
    tree = BST()

    for key in [50, 30, 70, 20, 40, 60, 80]:
        tree.insert(key)

    tree.inorder()
    # 20 30 40 50 60 70 80


    tree.delete(20)     # 자식 없음
    tree.inorder()
    # 30 40 50 60 70 80


    tree.delete(30)     # 자식 하나
    tree.inorder()
    # 40 50 60 70 80


    tree.delete(50)     # 자식 둘
    tree.inorder()
    # 40 60 70 80                


