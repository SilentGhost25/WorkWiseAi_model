import pandas as pd
import torch
from torch import nn
from torch.utils.data import Dataset, DataLoader
from main import db, PerformanceHistory, Employee

class PerfDataset(Dataset):
    def __init__(self):
        rows = PerformanceHistory.query.all()
        data = []
        for r in rows:
            # Convert month like "2025-03" → 3
            month_num = int(r.month.split("-")[1])
            data.append([
                r.employee_id,
                month_num,
                r.commits,
                r.work_hours,
                r.bonus,
                r.performance_score
            ])
        df = pd.DataFrame(data, columns=["emp_id", "month", "commits", "hours", "bonus", "score"])

        self.X = torch.tensor(df[["commits", "hours", "bonus", "month"]].values, dtype=torch.float32)
        self.y = torch.tensor(df["score"].values, dtype=torch.float32).view(-1, 1)

    def __len__(self):
        return len(self.X)

    def __getitem__(self, idx):
        return self.X[idx], self.y[idx]

dataset = PerfDataset()
loader = DataLoader(dataset, batch_size=32, shuffle=True)

# Simple neural net to predict performance score trends
model = nn.Sequential(
    nn.Linear(4, 16),
    nn.ReLU(),
    nn.Linear(16, 8),
    nn.ReLU(),
    nn.Linear(8, 1)
)

optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
loss_fn = nn.MSELoss()

for epoch in range(20):
    for X, y in loader:
        pred = model(X)
        loss = loss_fn(pred, y)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
    print("Epoch", epoch, "Loss:", loss.item())

torch.save(model, "employee_performance_predictor.pt")
print("✅ Model trained and saved!")
