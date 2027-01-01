import torch

def matrix_dot_vector(a, b) -> torch.Tensor:
    try:
        ans = torch.matmul(a, b)
    except RuntimeError:
        return(torch.tensor(-1))
    else:
        return(ans)
