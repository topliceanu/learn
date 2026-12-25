import torch

# Types and attributes.

scalar = torch.tensor(7)
vector = torch.tensor([7, 7])
mat = torch.tensor([[7, 8], 
                    [9, 10]])
tensor = torch.tensor([[[1, 2, 3],
                        [3, 6, 9],
                        [2, 4, 5]]])
example = torch.tensor([
    [[7, 4], [0, 1]],
    [[1, 9], [2, 3]],
    [[5, 6], [8, 8]],
])
rand_tensor = torch.rand(size=example.shape)
random_image_size_tensor = torch.rand(size=(224, 224, 3))
zeros = torch.zeros(size=(3, 4))
ones = torch.ones(size=(3, 4))

#print(rand_tensor)
#print(rand_tensor.ndim)
#print(rand_tensor.dtype)
#print(rand_tensor.shape)
#print(rand_tensor.device)
#print(rand_tensor.tolist())

# Operations

t1 = torch.tensor([1,2,3])
#print(t1 + 10, t1*10)
tensor_a = torch.tensor([[1, 2],
                         [3, 4],
                         [5, 6]], dtype=torch.float32)

tensor_b = torch.tensor([[7, 10],
                         [8, 11], 
                         [9, 12]], dtype=torch.float32)
#print(tensor_a @ tensor_b.T)

# Layers

torch.manual_seed(42)
linear = torch.nn.Linear(in_features=3, out_features=6)
output = linear(tensor_a.T)
#print(tensor_a.shape)
#print(output.shape, output)

# Reshaping

x = torch.arange(1., 8.)
x_reshaped = x.reshape(1, 7)
x_view = x.view(1,7)
x_stacked = torch.stack([x,x,x,x,x], dim=0)
x_squeezed = x_reshaped.squeeze()
y_original = torch.rand(size=(224, 224, 3))
y_permuted = y_original.permute(2, 0, 1) # shifts dimmensions: 2 -> 0, 0 -> 1, 1 -> 2

#print(x, x.shape)
#print(x_reshaped, x_reshaped.shape)
#print(x_view, x_view.shape)
#print(x_stacked, x_stacked.shape)
#print(x_squeezed, x_squeezed.shape)
#print(y_original.shape, y_permuted.shape)

# GPU

device = torch.device("mps")
#print(torch.backends.mps.is_available())
#print(torch.backends.mps.is_built())
#print(torch.mps.device_count())

x = torch.arange(1, 10)
x.to(device="mps")
#print(x, x.device)
y = x.to(device="cpu")
#print(y, y.device)

# Exercises. Source: https://github.com/mrdbourke/pytorch-deep-learning/blob/main/extras/exercises/00_pytorch_fundamentals_exercises.ipynb

# 2. random tensor with shape (7, 7)
x = torch.rand(7,7)
print(x, x.shape)
# 3. mat mult
y = torch.rand(1, 7)
print(y, y.shape)
z = x @ y.T
print(z, z.shape)
# 4. rand seed to 0
torch.manual_seed(0)
# 5. manual rand seed on gpu
torch.mps.manual_seed(0)
# 6. two tensors to the gpu
t1, t2 = torch.rand(size=(2, 3), device="mps"), torch.rand(size=(2, 3), device="mps")
print("Device", device)
print(t1)
print(t2) 
t3 = t2.to("cpu") # copies t2 into t3. Doesn't actually move t2 to the CPU
print(t3)
# 7. mat mult on GPU
t3 = t1 @ t2.T
print(t3)
# 8. max and min of t3
print(t3.max(), t3.min())
# 9. max and min index of t3
print(t3.argmax(), t3.argmin())
# 10. flatten
t4 = torch.rand(size=(1,1,1,10), device="mps")
print(t4, t4.shape)
t5 = t4.squeeze()
print(t5, t5.shape)