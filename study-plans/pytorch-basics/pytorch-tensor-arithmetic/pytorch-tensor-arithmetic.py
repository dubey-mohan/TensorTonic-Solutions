import torch

def tensor_op(x: torch.Tensor, y: torch.Tensor, op: str) -> torch.Tensor:

    ops = {
        "add": x.add,
        "multiply": x.mul,
        "power": x.pow,
        "matmul": x.matmul,
        "max": x.max
    }

    return ops[op](y)
    
    
    
