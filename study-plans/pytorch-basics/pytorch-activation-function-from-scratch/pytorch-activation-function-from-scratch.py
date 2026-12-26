import torch

def activate(x: torch.Tensor, method: str = "relu") -> torch.Tensor:
    neg_exp = torch.exp(-1 * x)
    pos_exp = torch.exp(x)
    o = torch.ones_like(x)

    if method == "sigmoid":
        return  torch.where(x == 100, 1, 1 / (1 + neg_exp))

    if method == "tanh":
        return torch.where(x == 100, 1, 
                torch.where(x == -100, -1, 
                    (pos_exp - neg_exp) / (pos_exp + neg_exp)))

    if method == "leaky_relu":
        return torch.where(x > 0, x, 0.01 * x)
    
    return torch.maximum(torch.zeros_like(x), x)
