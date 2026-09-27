'''
1 입력 string 소수점 구분해서 숫자/연산자 토큰화 :tokenization(exp)
infix -> postfix로 변경 :infix_to_postfix
-연산자 우선순위 :precedence(token)
postfix 계산하는 코드 - eval_postfix
거듭제곱 ^는 오른쪽부터 처리해야함
'''

class Postfix:
    def __init__(self, exp):
        exp = exp.replace(" ","") #공백 제거
        self.exp = exp
        

    def tokenization(self):
        tokens = []
        temp = ""
        for char in self.exp:
            if char.isdigit() or (char == '.'): #숫자 or 소수점이면 연속된 토큰
                temp += char
            else: #연산자일 경우
                if temp: #처음에 괄호가 나올때 ""가 삽입됨
                    tokens.append(temp) #전까지 저장된 토큰 append
                    temp = "" #토큰 초기화
                tokens.append(char) #연산자 append
        if temp: #temp가 있을때만 
            tokens.append(temp)
        return tokens #분해된 토큰 리턴

    def precedence(self, op): #연산자 우선순위
        if op in ('+','-'):
            return 1
        elif op in ('*','/'):
            return 2
        elif op == '^':
            return 3
        else:
            return 0

    def is_operand(self, token):
        if token in ('+','-','*','/','^','(',')'):
            return 0
        else:
            return 1
    '''
    피연산자 - output에 넣기
    연산자 - 스택에 있는 연산자가 현재 연산자보다 우선순위가 낮으면 append. 우선순위가 높거나 같으면 우선순위가 같은것 까지 pop 하고 append
    괄호 - ( 는 append )나오면 (까지 pop

    예외 - ^ 가 연속으로 나올때 - stack에 ^가 들어있고 ^가 나오면 push
    '''
    def infix_to_postfix(self):
        stack = []
        output = []

        tokens = self.tokenization() #표현식 토큰화
        for token in tokens:
            if self.is_operand(token): #operand - output으로
                output.append(token)
            elif token == '(':
                stack.append(token)
            elif token == ')':
                while stack and stack[-1] != '(': # 스택이 비어있지 않고, (을 찾을때까지
                    output.append(stack.pop())
                stack.pop() #( 꺼내기
            else: #연산자일 경우
                if token == '^' and (stack and stack[-1] == '^'): #^가 연속으로 나올때
                    stack.append(token)
                else:
                    #현재 연산자의 우선순위가 낮음 - 현재 연산자와 우선순위 같은 연산자까지 pop
                    while stack and self.precedence(stack[-1]) >= self.precedence(token): #
                        output.append(stack.pop())
                    stack.append(token) #현재 연산자 append
        
        while stack: #stack에 남은 연산자 꺼내기
            output.append(stack.pop())

        return ' '.join(output) #최종 postfix 표현식 리턴 (공백으로 토큰 구분)        

    '''
    postfix 계산
    operand - stack에 append
    operator - operand 2개 pop해서 연산 후 push 
    '''
    
    def eval_postfix(self):
        stack = []
        for token in self.infix_to_postfix().split(' '): #postfix 표현식에서 공백 기준으로 분할
            if token not in ('+','-','*','/','^'): #operand-push (계산을 위해 타입 변경)
                stack.append(float(token)) 
            else: #operator
                #계산할 operand 꺼내기 
                op2 = stack.pop()
                op1 = stack.pop()
                if token == '+':
                    stack.append(op1 + op2)
                elif token == '-':
                    stack.append(op1 - op2)
                elif token == '*':
                    stack.append(op1 * op2)
                elif token == '/':
                    stack.append(op1 / op2)
                elif token == '^':
                    stack.append(op1 ** op2)
        return stack.pop()

'''
def test():
    test_cases = [
        # 1. basic & float: 기본적인 사칙연산 + 소수점
        "(117.32 + 83) * 49", 
        
        # 2. nested parenthesis: 복잡한 다중 괄호 중첩
        "((12.5 + 2.5) * (10 - 4)) / (2 + 3)", 
        
        # 3. precedence check: 괄호 없이 우선순위가 섞인 수식
        "3 + 4 * 2 / (1 - 5)", 
        
        # 4. negative/decimal mix: 소수점과 복잡한 괄호 연산
        "10.5 + 2 * (3.1 - 0.1) / 3",
        
        # 5. complex structure: 긴 복잡 수식
        "(1.5 + 2.5) * (10 - (2 + 3)) / 2"

        ,"2^3^2"
    ]

    for expr in test_cases:
        p = Postfix(expr)
        postfix = p.infix_to_postfix()
        result = p.eval_postfix()
        print(f"중위 표기식 : {expr}")
        print(f"후위 표기식 : {postfix}")
        print(f"계산 결과   : {result}")
        print("-" * 50)

test()
'''
def test():
    test_cases = [
        # 1. ^ 연속 사용 (우결합성 테스트) : 2^(3^2) = 2^9 = 512
        "2 ^ 3 ^ 2", 
        
        # 2. 괄호를 통한 강제 좌결합 : (2^3)^2 = 8^2 = 64
        "(2 ^ 3) ^ 2", 
        
        # 3. ^와 다른 연산자의 우선순위 혼합 (곱하기보다 먼저 계산되어야 함) : 3 * (2^2) = 12
        "3 * 2 ^ 2", 
        
        # 4. 복잡한 혼합 연산 : 5 + 512 - 10 = 507
        "5 + 2 ^ 3 ^ 2 - 10",
        
        # 5. 소수점 및 괄호 혼합 : (3 + 1.5) ^ 2 = 4.5^2 = 20.25
        "(3 + 1.5) ^ 2"
    ]

    for expr in test_cases:
        p = Postfix(expr)
        postfix = p.infix_to_postfix()
        result = p.eval_postfix()
        
        print(f"중위 표기식 : {expr}")
        print(f"후위 표기식 : {postfix}")
        print(f"계산 결과   : {result}")
        print("-" * 50)

test()
