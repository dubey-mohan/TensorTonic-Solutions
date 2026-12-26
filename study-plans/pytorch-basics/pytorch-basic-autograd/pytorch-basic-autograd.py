import torch

def compute_gradient(values: torch.Tensor) -> torch.Tensor:
    values.requires_grad_(True)

    f = torch.sum(torch.pow(values, 3) + 2 * values)
    f.backward()

    return values.grad
    
