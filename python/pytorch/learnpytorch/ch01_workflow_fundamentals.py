import torch

from helpers import plot_predictions

what_were_covering = {
    1: "data (prepare and load)",
    2: "build model",
    3: "fitting the model to data (training)",
    4: "making predictions and evaluating a model (inference)",
    5: "saving and loading a model",
    6: "putting it all together",
}

# Create *known* parameters
weight = 0.7
bias = 0.3

# Create data
start = 0
end = 1
step = 0.02
X = torch.arange(start, end, step).unsqueeze(dim=1)
y = weight * X + bias

# Create train/test split
train_split = int(0.8 * len(X)) # 80% of data used for training set, 20% for testing 
x_train, y_train = X[:train_split], y[:train_split]
x_test, y_test = X[train_split:], y[train_split:]

#print(len(X_train), len(y_train), len(X_test), len(y_test))

#plot_predictions(x_train, y_train, x_test, y_test)

class LinearRegressionModel(torch.nn.Module):
    def __init__(self, size: int=1):
        super().__init__()
        self.weights = torch.nn.Parameter(torch.randn(size, dtype=torch.float), requires_grad=True)
        self.bias = torch.nn.Parameter(torch.randn(size, dtype=torch.float), requires_grad=True)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # x is the input data, which is a batch of the train/test tensor.
        return self.weights * x + self.bias

torch.manual_seed(42)

model_0 = LinearRegressionModel(1)
#print(list(model_0.parameters()))
#print(list(model_0.state_dict()))

epochs = 100
learning_rate_alpha = 0.015
loss_fn = torch.nn.L1Loss()
optimizer = torch.optim.SGD(params=model_0.parameters(), lr=learning_rate_alpha)
#optimizer = torch.optim.Adam(params=model_0.parameters())

# Create empty loss lists to track values
train_loss_values = []
test_loss_values = []
epoch_count = []

for epoch in range(epochs):
    # Training
    model_0.train() # Set the model to training mode. If configured this enables regularization techniques.
    # Forward pass
    y_pred = model_0(x_train)
    # Calculate loss
    train_loss = loss_fn(y_pred, y_train)
    # Set the optimizer gradients to zero
    optimizer.zero_grad()
    # Back propagation of loss gradients.
    train_loss.backward()
    # Progress the optimizer
    optimizer.step()

    # Testing mode
    model_0.eval()
    with torch.inference_mode():
        test_pred = model_0(x_test)
        test_loss = loss_fn(test_pred, y_test.type(torch.float))

        # Print updates.
        if epoch % 10 == 0:
            epoch_count.append(epoch)
            train_loss_values.append(train_loss.detach().numpy())
            test_loss_values.append(test_loss.detach().numpy())
            print(f"Epoch: {epoch} | MAE Train Loss: {train_loss} | MAE Test Loss: {test_loss} ")

# Plot the loss curves
#plt.plot(epoch_count, train_loss_values, label="Train loss")
#plt.plot(epoch_count, test_loss_values, label="Test loss")
#plt.title("Training and test loss curves")
#plt.ylabel("Loss")
#plt.xlabel("Epochs")
#plt.legend()
#plt.show()

with torch.inference_mode():
    y_preds = model_0(x_test)

# Check the predictions
#print(f"Number of testing samples: {len(x_test)}") 
#print(f"Number of predictions made: {len(y_preds)}")
#print(f"Predicted values:\n{y_preds}")
#plot_predictions(x_train, y_train, x_test, y_test, predictions=y_preds)