import torch

def create_tensor(method: str, shape: list, value: float = 0.0) -> torch.Tensor:

    methods  = {
        "ones": torch.ones,
        "zeros": torch.zeros,
        "full": torch.full
    }

    if method == "full":
        return methods[method](shape, value, dtype = torch.float32)

    return methods[method](shape, dtype = torch.float32)
    
    

    
    