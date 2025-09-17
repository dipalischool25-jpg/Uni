'''class Number:
    def __init__(self,value):
        self.value=value
class Variable:
    def __init__(self,var):
        self.var=var
class BinaryOperator:
    def __init__(self,operator,left,right):
        self.operator=operator
        self.left=left
        self.right=right
expression=BinaryOperator
expression = BinaryOperator('*', Number(3),BinaryOperator('+', Variable('x'), Number(5)))

class Number:
    def __init__(self, value):
        self.value = value

class Variable:
    def __init__(self, var):
        self.var = var

class BinaryOperator:
    def __init__(self, operator, left, right):
        self.operator = operator
        self.left = left
        self.right = right


expression = BinaryOperator(
    '/', 
    BinaryOperator(
        '*', 
        BinaryOperator('+', Variable('a'), Variable('b')),
        BinaryOperator('-', Variable('c'), Variable('d'))
    ),
    Variable('e')
)

class Number:
    def __init__(self, value):
        self.value = value

class Variable:
    def __init__(self, name1):
        self.name1 = name1

class BinaryOp:
    def __init__(self, op, left, right):
        self.op = op        # '+', '-', '*', '/'
        self.left = left    # left expression (can be Number, Variable, or BinaryOp)
        self.right = right  # right expression

def evaluate(expression,variable):
    if isinstance(expression,Number):
        return expression.value
    if isinstance(expression,Variable):
        return variable[Variable.name1]
expression1=Number(10)
print("result: ", evaluate(expression1,{}))

variable={'x':5,
          'y':6}
expression2=Variable('x')
print("result: ",evaluate(expression2,variable))'''


class Number:
    def _init_(self, value):
        self.value = value

class Variable:
    def _init_(self, name):
        self.name = name

class BinaryOp:
    def _init_(self, op, left, right):
        self.op = op        # '+', '-', '*', '/'
        self.left = left    # left expression (can be Number, Variable, or BinaryOp)
        self.right = right  # right expression


# Evaluation Function
def evaluate(expr, variables):
    # Case 1: Number
    if isinstance(expr, Number):
        return expr.value
    if isinstance(expr, Variable):
        return variables[expr.name]
    # 5+3     
variables = {'x': 5, 'y': 6}
expression2 = Variable('x')
print("result 2:", evaluate(expression2, variables))  # 5


#18.8.25
# Evaluation Function
def evaluate(expr, variables):
    # Case 1: Number
    if isinstance(expr, Number):
        return expr.value
    if isinstance(expr, Variable):
        return variables[expr.name]
    if isinstance(expr,BinaryOp):
        left_value=evaluate(expr.left,variables)
        right_value=evaluate(expr.right,variables)
    if (expr.op=='+'):
        return left_value+right_value
    if (expr.op=='-'):
        return left_value-right_value
    if (expr.op=='*'):
        return left_value*right_value
    if (expr.op=='//'):
        return left_value//right_value
variables={'x':5,'y':6}
# Bonus: composite expression: (x + 3) * y


20.8.25
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        
class BinaryTree:
    root = Node(10)
    root.left = Node(5)
    root.right = Node(20)

tree = BinaryTree()
print("root=",tree.root.value)
print("left=",tree.root.left.value)
print("right=",tree.root.right.value)




