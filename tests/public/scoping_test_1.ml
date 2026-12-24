
# Original scoping test 1: addition with variable shadowing
# expect ast: (let bonus 4 (fun addBonus x (+ x bonus) (let bonus 9 (call addBonus 2))))
# expect check: OK
# expect static: 6
# expect dynamic: 11

let bonus = 4 in
let fun addBonus(x) = x + bonus in
let bonus = 9 in
addBonus(2)
