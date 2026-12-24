# Runtime error test: division by zero
# expect ast: (/ 5 0)
# expect check: OK
# expect static: RUNTIME ERROR: Division by zero
# expect dynamic: RUNTIME ERROR: Division by zero

5 / 0