import torch

def softmax(logits: torch.Tensor) -> torch.Tensor:
    exp = torch.exp(logits - logits.max(dim = 1, keepdim = True).values)
    return exp / exp.sum(dim=1, keepdim = True)
