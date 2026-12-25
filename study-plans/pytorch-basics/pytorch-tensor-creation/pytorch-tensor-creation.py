import torch

def create_tensor(method: str, shape: list, value: float = 0.0) -> torch.Tensor:

    if method == "ones":
        return torch.ones(shape)
    elif method == "zeros":
        return torch.zeros(shape)
    else:
        return torch.full(shape, value, dtype = torch.float32)

    
    