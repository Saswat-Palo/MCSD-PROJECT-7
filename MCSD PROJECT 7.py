
program = [
    "LOAD R0, 17",
    "LOAD R1, 2",
    "MOD R2, R0, R1",
    "JZ 6",
    "LOAD R3, 1",
    "JMP 7",
    "LOAD R3, 0",
    "HALT"
]

def run_interpreter(code):
    registers = {"R0": 0, "R1": 0, "R2": 0, "R3": 0}
    pc = 0             
    zero_flag = False   

    print("Starting execution...\n")

    
    while pc < len(code):
        instruction = code[pc]
        print(f"Line {pc}: {instruction}")

        
        parts = instruction.replace(",", "").split()
        opcode = parts[0]

        if opcode == "LOAD":
            reg = parts[1]
            value = int(parts[2])
            registers[reg] = value
            pc += 1

        elif opcode == "MOD":
            dest = parts[1]
            src1 = parts[2]
            src2 = parts[3]
            registers[dest] = registers[src1] % registers[src2]
            
            
            zero_flag = (registers[dest] == 0)
            pc += 1

        elif opcode == "JZ":
            target_line = int(parts[1])
            if zero_flag:
                pc = target_line  
            else:
                pc += 1           

        elif opcode == "JMP":
            target_line = int(parts[1])
            pc = target_line      

        elif opcode == "HALT":
            print("\nProgram halted.")
            break

        else:
            print(f"Unknown instruction: {opcode}")
            break
    print("Final Registers:", registers)
    if registers["R3"] == 0:
        print(f"Result: {registers['R0']} is EVEN (R3 = 0)")
    else:
        print(f"Result: {registers['R0']} is ODD (R3 = 1)")

run_interpreter(program)