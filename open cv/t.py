import torch

# Check if CUDA is available
print(torch.cuda.is_available())  # True if GPU is ready

# Move tensors to GPU
x = torch.randn(2, 2).cuda()
y = torch.randn(2, 2).cuda()

z = x + y
print(z)
