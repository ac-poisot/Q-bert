import datetime
import random

import numpy as np
import torch


def set_seed(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.cuda.manual_seed_all(seed)


def save_model(state_dict, args, fitness, generation, prefix=""):
    checkpoint = dict()
    print("Saving model...")
    checkpoint["state_dict"] = state_dict
    checkpoint["args"] = args
    checkpoint["fitness"] = fitness
    checkpoint["generation"] = generation
    model_file_path = prefix + datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".pt"
    torch.save(checkpoint, model_file_path)
    print("Model saved")


def load_model(model_file_path, create_func):
    checkpoint = torch.load(model_file_path,weights_only=False)
    state_dict = checkpoint["state_dict"]
    args = checkpoint["args"]
    model = create_func(*args)
    model.load_state_dict(state_dict)
    return model
