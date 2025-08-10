# RL MARL Workshop

Run locally:
```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python src/train.py --episodes 100 --num-agents 3
```

Container:
```bash
docker build -t rl-marl-workshop:latest .
```

Push to GitHub and ECR instructions included in `scripts/`.
