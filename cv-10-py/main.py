import sys


def run(lines):
    stack = []
    variables = {}

    for raw in lines:
        line = raw.strip()
        if not line:
            continue
        parts = line.split()
        instr = parts[0]

        if instr == 'PUSH':
            # PUSH I n  or  PUSH F n
            type_flag, raw_val = parts[1], parts[2]
            stack.append(int(raw_val) if type_flag == 'I' else float(raw_val))

        elif instr == 'LOAD':
            # LOAD varname  — push variable value (default 0 if not yet assigned)
            stack.append(variables.get(parts[1], 0))

        elif instr == 'SAVE':
            if len(parts) == 3:
                # SAVE I/F varname  — pop, cast, store
                type_flag, name = parts[1], parts[2]
                val = stack.pop()
                variables[name] = int(val) if type_flag == 'I' else float(val)
            else:
                # SAVE varname  — pop and store as-is
                variables[parts[1]] = stack.pop()

        elif instr == 'PRINT':
            val = stack.pop()
            if parts[1] == 'I':
                print(int(val))
            else:
                # Use %g format: removes trailing zeros and unnecessary decimal point
                # e.g. 30.0 -> "30",  16.1 -> "16.1"
                print('%g' % float(val))

        elif instr == 'ADD':
            right = stack.pop()
            left = stack.pop()
            stack.append(left + right)

        elif instr == 'SUB':
            right = stack.pop()
            left = stack.pop()
            stack.append(left - right)

        elif instr == 'MUL':
            right = stack.pop()
            left = stack.pop()
            stack.append(left * right)

        elif instr == 'DIV':
            right = stack.pop()
            left = stack.pop()
            result = left / right
            # Keep as int if both operands were int and result is exact
            if isinstance(left, int) and isinstance(right, int) and result == int(result):
                stack.append(int(result))
            else:
                stack.append(result)

        elif instr == 'MOD':
            right = stack.pop()
            left = stack.pop()
            stack.append(int(left) % int(right))

        else:
            print(f"Unknown instruction: {instr}", file=sys.stderr)
            sys.exit(1)


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding='utf-8') as f:
            lines = f.readlines()
    else:
        lines = sys.stdin.readlines()
    run(lines)


if __name__ == '__main__':
    main()
