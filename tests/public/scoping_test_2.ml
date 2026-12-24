
# Original scoping test 2: multiplication with nested shadowing
# expect ast: (let factor 2 (fun scaleUp n (* n factor) (let factor 5 (let factor 7 (call scaleUp 3)))))
# expect check: OK
# expect static: 6
# expect dynamic: 21

let factor = 2 in
let fun scaleUp(n) = n * factor in
let factor = 5 in
let factor = 7 in
scaleUp(3)
