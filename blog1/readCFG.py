from dataclasses import dataclass

@dataclass 
class CFG:
    file: str
    spec: str
    inv: str # redefine multiple invs i1, i2 as i1 /\ i2
    constants: dict 

def readCFGandInv(file):
    with open(file, "r") as f:
        cfg = f.read().split("\n")
        outputCFG = CFG()
        outputCFG.file = file 
        for line in cfg:
            if "SPEC" in line:
                outputCFG.spec = line.split(" ")[-1].strip()
            elif "INV" in line:
                outputCFG.inv = line.split(" ")[-1].strip()
            elif "CONSTANT" in line:
                constantName = line.split(" ")[1].strip() 
                constantValue = line.split("=")[-1].strip()
                outputCFG.constants[constantName] = constantValue  

    return outputCFG

def readCFG(file):
    with open(file, "r") as f:
        cfg = f.read().split("\n")
        outputCFG = CFG()
        outputCFG.file = file
        for line in cfg:
            if "SPEC" in line:
                outputCFG.spec = line.split(" ")[-1].strip()
            elif "CONSTANT" in line:
                constantName = line.split(" ")[1].strip() 
                constantValue = line.split("=")[-1].strip()
                outputCFG.constants[constantName] = constantValue  

    return outputCFG

def noInvariantReadCFG(file):
    with open(file, "r") as f:
        cfg = f.read().split("\n")
        for line in cfg:
            if "INVARIANT" in line:
                cfg.remove(line)
        
        return cfg