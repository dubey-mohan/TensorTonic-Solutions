import torch

def reshape_tensor(x: torch.Tensor, op: str) -> torch.Tensor:

    ops = {
        "flatten": torch.flatten,
        "squeeze": torch.squeeze,
        "transpose": torch.transpose
    }

    if op == "transpose":
        return ops[op](x, 0, 1)
    
    return ops[op](x)
    
