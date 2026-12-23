"""Small helper for the neural-network explainers: the lecture 22 training loop, wrapped as a function."""
import numpy as np
import torch
from sklearn.preprocessing import StandardScaler
from torch import nn

torch.set_num_threads(2)


def tensor(a):
    return torch.tensor(np.asarray(a), dtype=torch.float32)


def scaled(X_train, *others, limit=4):
    """Standardise with the training rows only. Values are clipped, so one odd compound cannot blow up a network."""
    s = StandardScaler().fit(X_train)
    return [np.clip(s.transform(a), -limit, limit) for a in (X_train, *others)]


def train(X, y, X_val, y_val, epochs=300, hidden=64, dropout=0.0, weight_decay=0.0, lr=1e-3, batch=64, seed=0):
    """Returns (training MAE, validation MAE) after every epoch, as two arrays."""
    torch.manual_seed(seed)
    net = nn.Sequential(nn.Linear(X.shape[1], hidden), nn.ReLU(), nn.Dropout(dropout), nn.Linear(hidden, 1))
    opt = torch.optim.Adam(net.parameters(), lr=lr, weight_decay=weight_decay)
    loss_fn = nn.L1Loss()
    X, y, X_val, y_val = tensor(X), tensor(y)[:, None], tensor(X_val), tensor(y_val)[:, None]
    history = []
    for _ in range(epochs):
        net.train()
        for rows in torch.randperm(len(X)).split(batch):
            opt.zero_grad()
            loss_fn(net(X[rows]), y[rows]).backward()
            opt.step()
        net.eval()
        with torch.no_grad():
            history.append((loss_fn(net(X), y).item(), loss_fn(net(X_val), y_val).item()))
    a = np.array(history)
    return a[:, 0], a[:, 1]
