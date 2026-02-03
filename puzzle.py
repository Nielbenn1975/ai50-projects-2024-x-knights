from logic import *

AKnight = Symbol("A is a Knight")
AKnave = Symbol("A is a Knave")

BKnight = Symbol("B is a Knight")
BKnave = Symbol("B is a Knave")

CKnight = Symbol("C is a Knight")
CKnave = Symbol("C is a Knave")

A_Symtype = And(
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave))
)

B_Symtype = And(
    Or(BKnight, BKnave),
    Not(And(BKnight, BKnave))
)

C_Symtype = And(
    Or(CKnight, CKnave),
    Not(And(CKnight, CKnave))
)


# Puzzle 0
# A says "I am both a knight and a knave."
P0 = And(AKnight, AKnave)

knowledge0 = And(
    A_Symtype,
    Implication(AKnight, P0),
    Implication(AKnave, Not(P0))
)


# Puzzle 1
# A says "We are both knaves."
# B says nothing.
P1 = And(AKnave, BKnave)

knowledge1 = And(
    A_Symtype,
    B_Symtype,
    Implication(AKnight, P1),
    Implication(AKnave, Not(P1))
)


# Puzzle 2
# A says "We are the same kind."
# B says "We are of different kinds."
Test_same_kind = Or(And(AKnight, BKnight), And(AKnave, BKnave))
Test_diff_kind = Or(And(AKnight, BKnave), And(AKnave, BKnight))

knowledge2 = And(
    A_Symtype,
    B_Symtype,

    Implication(AKnight, Test_same_kind),
    Implication(AKnave, Not(Test_same_kind)),

    Implication(BKnight, Test_diff_kind),
    Implication(BKnave, Not(Test_diff_kind))
)


# Puzzle 3
# A says either "I am a knight." or "I am a knave.", but you don't know which.
# B says "A said 'I am a knave'."
# B says "C is a knave."
# C says "A is a knight."

A_said_knight = And(
    Implication(AKnight, AKnight),
    Implication(AKnave, Not(AKnight))
)

A_said_knave = And(
    Implication(AKnight, AKnave),
    Implication(AKnave, Not(AKnave))
)


B_mode1 = A_said_knave
B_mode2 = CKnave

C_stmt = AKnight

knowledge3 = And(
    A_Symtype,
    B_Symtype,
    C_Symtype,

    Or(A_said_knight, A_said_knave),

    Implication(BKnight, B_mode1),
    Implication(BKnave, Not(B_mode1)),

    Implication(BKnight, B_mode2),
    Implication(BKnave, Not(B_mode2)),

    Implication(CKnight, C_stmt),
    Implication(CKnave, Not(C_stmt))
)



def main():
    symbols = [AKnight, AKnave, BKnight, BKnave, CKnight, CKnave]
    puzzles = [
        ("Puzzle 0", knowledge0),
        ("Puzzle 1", knowledge1),
        ("Puzzle 2", knowledge2),
        ("Puzzle 3", knowledge3)
    ]
    for puzzle, knowledge in puzzles:
        print(puzzle)
        if len(knowledge.conjuncts) == 0:
            print("    Not yet implemented.")
        else:
            for symbol in symbols:
                if model_check(knowledge, symbol):
                    print(f"    {symbol}")


if __name__ == "__main__":
    main()
