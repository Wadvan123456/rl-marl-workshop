import argparse
import os
import ray
from ray import tune
from ray.rllib.algorithms.ppo import PPOConfig
from ray.rllib.env.wrappers.pettingzoo_env import ParallelPettingZooEnv
from ray.tune.registry import register_env
from pettingzoo.mpe import simple_spread_v3
import supersuit as ss

def make_env(cfg):
    n_agents = int(cfg.get("N", 3))
    env = simple_spread_v3.parallel_env(N=n_agents, max_cycles=25, continuous_actions=False)
    env = ss.dtype_v0(env, "float32")
    env = ss.normalize_obs_v0(env, env_min=0.0, env_max=1.0)
    return env

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--num-agents", type=int, default=3)
    parser.add_argument("--episodes", type=int, default=100)
    args = parser.parse_args()

    ray.init()
    env_name = "simple_spread_custom"
    register_env(env_name, lambda cfg: ParallelPettingZooEnv(make_env(cfg)))

    config = (
        PPOConfig()
        .environment(env=env_name, env_config={"N": args.num_agents})
        .rollouts(num_rollout_workers=1, rollout_fragment_length=100)
        .training(train_batch_size=256, lr=1e-3)
        .framework(framework_name="torch")
    )

    stop = {"training_iteration": max(10, args.episodes // 1)}

    tune.run(
        "PPO",
        stop=stop,
        config=config.to_dict(),
        local_dir=os.path.expanduser("~/ray_results/rl_marl_workshop"),
        verbose=1,
    )
