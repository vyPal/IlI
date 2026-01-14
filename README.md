# A cursed programming language

## Why?
Idk, friend told me to.

Also the choice of JS for the interpreter is intentional, it's a cursed language as well.

## Python transpiler
There's also a python transpiler which can convert some **very** basic python programs to this language. It's written in python because python is also cursed, and yes it was written entirely by AI, because AI is also cursed.

## Syntax
This programming language only uses 3 carefully chosen characters to provide the full instruction set: `I`, `l`, `|`

## Instruction set
| Code | Name     | Description                                           |
|------|----------|-------------------------------------------------------|
| `lll` | NOP      | No operation; skips to next instruction.              |
| `llI` | SET_A    | Reads next 5 chars as a value; stores in Reg A.       |
| `ll\|` | SET_B    | Reads next 5 chars as a value; stores in Reg B.       |
| `lIl` | MOVE_AB  | Copies value from Reg A into Reg B.                   |
| `lII` | MOVE_BA  | Copies value from Reg B into Reg A.                   |
| `lI\|` | LOAD     | Reg A = Memory[Reg B].                                |
| `l\|l` | STORE    | Memory[Reg B] = Reg A.                                |
| `l\|I` | PUSH     | Pushes Reg A onto the stack.                          |
| `l\|\|`  | POP      | Pops top of stack into Reg A.                         |
| `Ill` | ADD      | Reg A = Reg A + Reg B.                                |
| `IlI` | SUB      | Reg A = Reg A - Reg B.                                |
| `Il\|` | MUL      | Reg A = Reg A * Reg B.                                |
| `IIl` | DIV      | Reg A = Math.floor(Reg A / Reg B).                    |
| `III` | INC_A    | Increments Reg A by 1.                                |
| `II\|` | DEC_A    | Decrements Reg A by 1.                                |
| `I\|l` | MOD      | Reg A = Reg A % Reg B.                                |
| `I\|I` | AND      | Bitwise Reg A & Reg B.                                |
| `I\|\|` | OR       | Bitwise Reg A | Reg B.                                |
| `\|ll` | JMP      | Jump to Instruction Index in Reg A.                   |
| `\|lI` | JZ       | Jump to Reg A if Reg B is 0.                          |
| `\|l\|` | JNZ      | Jump to Reg A if Reg B is not 0.                      |
| `\|Il` | GT       | Reg A = 1 if (A > B), else 0.                         |
| `\|II` | OUT_C    | Output Reg A as an ASCII character.                   |
| `\|I\|` | OUT_N    | Output Reg A as a raw number string.                  |
| `\|\|l` | IN       | Wait for input; store first char ASCII in Reg A.      |
| `\|\|I` | RAND     | Store a random number (0-242) in Reg A.               |
| `\|\|\|` | HALT     | Terminate program execution.                          |
