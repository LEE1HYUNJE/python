class Node:
    def __init__(self, key, color, left = None, right = None):#더미노드 삽입을 위해 left, right를 argument로 받음
        self.key = key
        self.color = color
        self.parent = None
        self.left = left
        self.right = right

class RBtree:
    def __init__(self):
        self.root = None
        self.NIL = Node('NIL', 'B') #RB트리에서 공유하는 더미노드 (값:NIL, black)

    '''
    node(회전할 서브트리의 루트)의 왼쪽 자식이 node의 부모가 됨. 
    node의 왼쪽 자식의 오른쪽 자식은 node의 왼쪽 자식이 됨
    변경되어야할 요소
    1.node.parent.right/node.parent.left -> node.left
    2.node.left.right.parent -> node
    3.node.left.right -> node
    4.node.left.parent -> node.parent
    5.node.left -> node.left.right
    6.node.parent -> node.left
    '''
    def rotate_right(self, node): 
        Lchild = node.left 
        node.left = Lchild.right #왼쪽 자식의 오른쪽 자식이 새로운 왼쪽 자식이 됨(5)

        if Lchild.right and Lchild.right.key != 'NIL': #Lchild의 오른쪽 자식이 존재하고 더미노드가 아니면
            Lchild.right.parent = node #부모가 node로 바뀐걸 알려줘야함(2)
        Lchild.parent = node.parent #Lchild의 부모도 바뀜(4)
        Lchild.right = node #(3)

        #node.parent의 자식이 Lchild를 가리켜야함(1)
        if node.parent == None: #node가 루트였을 경우
            self.root = Lchild #Lchild가 새로운 루트
        elif node.parent.right == node: #node가 오른쪽 자식이었으면
            node.parent.right = Lchild
        else: #node가 왼쪽 자식이었으면
            node.parent.left = Lchild
 
        node.parent = Lchild #node의 새로운 부모는 node.left였던것(6)

    '''
    node.right가 node의 새 부모, node.right.left가 node의 새 오른자식
    '''
    def rotate_left(self, node):
        Rchild = node.right 
        node.right = Rchild.left #(5)
        if Rchild.left and Rchild.left.key != 'NIL': 
            Rchild.left.parent = node #(2)
        Rchild.parent = node.parent #L(4)
        Rchild.left = node #(3)
        #(1)
        if node.parent == None: 
            self.root = Rchild 
        elif node.parent.right == node:
            node.parent.right = Rchild
        else: 
            node.parent.left = Rchild
        node.parent = Rchild

    def insert(self, key):
        newNode = Node(key, 'R', self.NIL, self.NIL) #새 노드는 red, 리프에 삽입되므로 더미노드를 기본 자식으로가짐
        self.root = self._insert(newNode, self.root)
        self.fix_tree(newNode) #RB트리의 조건을 만족시켜야함

    def _insert(self, node, tree): #node가 삽입할 새 노드
        if self.root == None: #빈 트리일때 
            return node

        if node.key > tree.key: #키가 크므로 오른쪽 서브트리에서 삽입
            if tree.right.key == 'NIL': #tree의 자식이 더미노드(tree밑에 유효한 노드가 없음)-삽입할 위치
                tree.right = node
                node.parent = tree
            else: #tree의 자식이 유효한 노드 - 오른쪽 서브트리에 삽입
                self._insert(node, tree.right)
        else: #키가 작으므로 왼쪽 서브트리에서 삽입
            if tree.left.key == 'NIL': #삽입할 위치
                tree.left = node
                node.parent = tree
            else: #삽입 위치 아님 - 왼쪽 서브트리에 다시호출
                self._insert(node, tree.left)
        return tree

    def get_sibling(self, node): #node의 형제노드를 찾아서 반환해야함
        if node.key > node.parent.key: #키값이 크므로 node는 오른쪽 자식
            return node.parent.left
        else: #키값이 작으므로 node는 왼쪽 자식
            return node.parent.right
        
    def fix_tree(self, node):
        #부모가 black이면 문제없음. 부모가 red라면.
        while node.parent and node.parent.color =='R':
            uncle = self.get_sibling(node.parent)
            #case1 - uncle이 red --> 부모의 부모 서브트리를 색 반전
            if uncle.color =='R':
                node.parent.color = 'B'
                node.parent.parent.color = 'R'
                uncle.color = 'B'
                node = node.parent.parent #node의 부모-부모가 red가 되었으므로 조건을 만족하는지 알수 없음 -> node를 바꿔서 반복 
            #uncle이 black
            else:                
                if node.parent == node.parent.parent.left: 
                    #case 2-1 왼-오 : node를 부모로 잡고 left rotate후 2-2
                    if node.parent.right == node:
                        node = node.parent
                        self.rotate_left(node)
                    #case 2-2 왼-왼 : 부모와 부모-부모의 색을 바꾸고 부모-부모를 node로 right rotate
                    node.parent.color = 'B'
                    node.parent.parent.color = 'R'
                    self.rotate_right(node.parent.parent)

                else: #오-왼 / 오-오 : 2-1,2-2에서 대칭
                    #case 2-3 오- 왼 : node를 부모로 잡고 r rotate후 2-4
                    if node.parent.left == node:
                        node = node.parent
                        self.rotate_right(node)
                    #case 2-4 오-오 : 색바꾸고 l rotate
                    node.parent.color ='B'
                    node.parent.parent.color ='R'
                    self.rotate_left(node.parent.parent)

        self.root.color ='B' #루트는 항상 검은색
