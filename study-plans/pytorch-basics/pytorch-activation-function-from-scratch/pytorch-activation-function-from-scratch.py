import torch

def activate(x: torch.Tensor, method: str = "relu") -> torch.Tensor:

    if method == "sigmoid":
        return  1 / (1 + torch.exp(-x))

    if method == "tanh":
        exp = torch.exp(-2*abs(x))
        return torch.sign(x)*(1 - exp) / (1 + exp)

    if method == "leaky_relu":
        return torch.where(x > 0, x, 0.01 * x)
    
    return torch.maximum(torch.zeros_like(x), x)
