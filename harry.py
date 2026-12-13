from logic import *

rain = Symbol("rain")
hagrid = Symbol("hagrid")
dumbledore = Symbol("dumbledore")

# Task 2.1: the last fact `dumbledore` has been deleted from the knowledge base.
knowledge = And(
    Implication(Not(rain), hagrid),
    Or(hagrid, dumbledore),
    Not(And(hagrid, dumbledore))
)

print(model_check(knowledge, rain))
