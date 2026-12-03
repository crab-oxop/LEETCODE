class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []
        oper = {"+", "-", "*", "/"}
        for token in tokens:
            if(token == "+"):
                stack.append(int(stack.pop()) + int(stack.pop()))
            elif(token == "-"):
                stack.append(-1 * int(stack.pop()) + int(stack.pop()))
            elif(token == "*"):
                stack.append(int(stack.pop()) * int(stack.pop()))
            elif(token == "/"):
                d, y = int(stack.pop()), int(stack.pop())
                stack.append(int(y / d))
            else:
                stack.append(int(token))
        return stack.pop()

        
        