from pathlib import Path

import torch

from helpers import plot_predictions;

#print(f"Running pytorch v{torch.__version__}")
device = "mps" if torch.mps.is_available() else "cpu"
#print(f"Using device {device}")

# Training and test data.
x = torch.arange(0, 1, 0.02).unsqueeze(dim=1)
weight, bias = 0.7, 0.3
y = weight * x + bias
train_split = int(0.8 * len(x))
x_train, x_test = x[:train_split], x[train_split:]
y_train, y_test = y[:train_split], y[train_split:]
#print(f"Train data: X={X_train} y={y_train}")
#print(f"Test data: X={X_test} y={y_test}")

# Move data to the GPU in order to use it with the model.
x_train, x_test = x_train.to(device), x_test.to(device)
y_train, y_test = y_train.to(device), y_test.to(device)

# Model definition.

class LinearRegressionModelV2(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.linear_layer = torch.nn.Linear(in_features=1, out_features=1, bias=True)

    def forward(self, input: torch.Tensor) -> torch.Tensor:
        return self.linear_layer(input)

torch.manual_seed(42)
model_1 = LinearRegressionModelV2()
model_1.to(device) # Move model to GPU.

#print(f"Model device = {next(model_1.parameters()).device}")

# Training
learning_rate = 0.01
loss_fn, optimizer = torch.nn.L1Loss(), torch.optim.SGD(params=model_1.parameters(), lr=learning_rate)

num_iterations = 130
for epoch in range(num_iterations):
    # Train
    model_1.train()
    y_predict = model_1(x_train)
    loss = loss_fn(y_predict, y_train)
    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    # Test
    model_1.eval()
    with torch.inference_mode():
        y_test_predict = model_1(x_test)
        loss_test = loss_fn(y_test_predict, y_test)
    
    #if epoch % 10 == 0:
    #    print(f"Training epoch={epoch}, train loss: {loss}, test loss {loss_test}")

#print(f"Original data weight={weight} and bias={bias}, model state {model_1.state_dict()}")

# Prediction

model_1.eval()
with torch.inference_mode():
    y_predict = model_1(x_test)

#plot_predictions(x_train, y_train, x_test, y_test, predictions=y_predict.cpu())

# Save the model

model_path = Path("learnpytorch/models/01_pytorch_workflow_model_1.pth")
torch.save(obj=model_1.state_dict(), f=model_path)