#!/usr/bin/env bash
set -e
python3 -m venv venv
. venv/bin/activate
pip install -r requirements.txt
python src/train.py --episodes 200 --num-agents 3
