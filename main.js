import { readFileSync } from "fs";

const interpret = (rawCode) => {
  const code = rawCode.replace(/\s+/g, '')
    .replace(/l/g, '0')
    .replace(/I/g, '1')
    .replace(/\|/g, '2');

  let regA = 0;
  let regB = 0;
  let pc = 0;
  const memory = new Int32Array(10000);
  const stack = [];

  const getVal = (start, len) => {
    const chunk = code.substr(start, len);
    return chunk.split('').reduce((acc, digit) => acc * 3 + parseInt(digit), 0);
  };

  while (pc < code.length) {
    const op = code.substr(pc, 3);
    if (op.length < 3) break;

    switch (op) {
      case "000": break;
      case "001": regA = getVal(pc + 3, 5); pc += 5; break;
      case "002": regB = getVal(pc + 3, 5); pc += 5; break;
      case "010": regB = regA; break;
      case "011": regA = regB; break;
      case "012": regA = memory[regB] || 0; break;
      case "020": memory[regB] = regA; break;
      case "021": stack.push(regA); break;
      case "022": regA = stack.pop() || 0; break;

      case "100": regA += regB; break;
      case "101": regA -= regB; break;
      case "102": regA *= regB; break;
      case "110": regA = Math.floor(regA / regB); break;
      case "111": regA++; break;
      case "112": regA--; break;
      case "120": regA %= regB; break;
      case "121": regA &= regB; break;
      case "122": regA |= regB; break;

      case "200": pc = regA - 3; break;
      case "201": if (regB === 0) pc = regA - 3; break;
      case "202": if (regB !== 0) pc = regA - 3; break;
      case "210": regA = regA > regB ? 1 : 0; break;
      case "211": process.stdout.write(String.fromCharCode(regA)); break;
      case "212": process.stdout.write(regA.toString()); break;
      case "220": break;
      case "221": regA = Math.floor(Math.random() * 243); break;
      case "222": return;
    }
    pc += 3;
  }
};

const fileName = process.argv[2];
if (!fileName) {
  console.log("Usage: node/bun run main.js <file.ili>");
} else {
  const data = readFileSync(fileName, 'utf8');
  interpret(data);
}
