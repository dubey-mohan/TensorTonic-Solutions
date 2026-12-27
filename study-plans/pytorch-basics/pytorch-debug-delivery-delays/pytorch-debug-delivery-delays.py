import torch

def calculate_delays(actual_times: torch.Tensor, promised_times: torch.Tensor) -> torch.Tensor:
    differences = actual_times - promised_times.unsqueeze(1)
    delays = torch.where(differences < 0, 0, differences)
    return delays
