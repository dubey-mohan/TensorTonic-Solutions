import torch
import torch.nn as nn

class SimpleNet(nn.Module):
    def __init__(self, in_features: int, hidden_size: int, out_features: int):
        super().__init__()
        self.hidden = nn.Linear(in_features, hidden_size)
        self.output = nn.Linear(hidden_size, out_features)
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        hidden_linear = self.hidden(x)
        hidden_output = torch.relu(hidden_linear)
        output = self.output(hidden_output)
        return output


            
        
        
        
