import argparse
import time

import pygad
import pygad.torchga as torchga
import torch
import torch.nn.functional as F

import graphisme as q
import torch_util as torchu
import util as utl
import random
import numpy as np
import pygame
import os

import torch.multiprocessing as mp
try:
     mp.set_start_method('spawn', force=True)
except RuntimeError:
    pass


SEED = 142
N_SOLUTIONS = 200 # Population size
N_GENERATIONS = 200  # Number of generations
N_SIM = 1  # Number of simulations
N_PARENTS_MATING = 5  # Number of solutions to be selected as parents
PRINT_EVERY = 1
NB_THREADS = 8

SCOPE = 5

MAX_DURATION = 60  # In seconds
TICK_DURATION = 50  # In milliseconds
MAX_TICK = int(1000 * MAX_DURATION / TICK_DURATION)

#device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
device = torch.device("cpu")
#print("Using device:", device)

def create_model(n_inputs, n_hidden, n_outputs):
    model = torch.nn.Sequential(torch.nn.Linear(n_inputs, n_hidden),
                            torch.nn.ReLU(),
                            torch.nn.Linear(n_hidden, n_hidden),
                            torch.nn.ReLU(),
                            torch.nn.Linear(n_hidden, n_hidden),
                            torch.nn.ReLU(),
                            torch.nn.Linear(n_hidden, n_hidden),
                            torch.nn.ReLU(),
                            torch.nn.Linear(n_hidden, n_outputs))
    return model


def neural_choice(model, game):
    model.eval()
    x=[game.player[0], game.player[1], game.player[2], game.discs[0][0], game.discs[0][1],game.discs[1][0],game.discs[1][1]]
    for i in range(7):
        for j in range(len(game.board[i])):
            x.append(game.board[i][j])
    py = game.player[1]
    b1 = None # b1 est plus proche de py que b2
    b2 = None
    for enemie in game.enemies:
        # en fait il faut juste mettre les balles les plus proches juste au dessus de Q*bert
        if (enemie[1] < py) and ((b1 is None) or (enemie[1] > b1[1])) and (enemie[3]==0):
            b2 = b1
            b1 = enemie
        elif (enemie[1] < py) and ((b2 is None) or (enemie[1]<b1[1] and enemie[1]>b2[1])) and (enemie[3]==0):
            b2 = enemie
    if b1!=None:
        x.append(b1[0])
        x.append(b1[1])
    else:
        x.append(-1)
        x.append(-1)
    if b2!=None:
        x.append(b2[0])
        x.append(b2[1])
    else:
        x.append(-1)
        x.append(-1)
    coily=None
    for enemie in game.enemies:
        # en fait il faut juste mettre les balles les plus proches juste au dessus de Q*bert
        if (enemie[3]==2) or (enemie[3]==3):
            coily=enemie
    if coily!=None:
        x.append(coily[0])
        x.append(coily[1])
        x.append(coily[3])
    else:
        x.append(-1)
        x.append(-1)
        x.append(-1)
    input_tnsr=torch.tensor(x,dtype=torch.float32, device=device)
    with torch.no_grad():
        z = model(input_tnsr)
    #m=0
    #p=-1
    #for i in range(len(z)):
    #    if z[i]>m:
    #        m=z[i]
    #        p=i
    return z

def fitness_func_b(solution, model, n_sim):
    # Use the current solution as the model parameters.
    model_weights_dict = torchga.model_weights_as_dict(model=model, weights_vector=solution)
    model.load_state_dict(model_weights_dict)
    # Put the model in evaluation mode (the dropout layers behave differently during evaluation).
    model.eval()
    total_score = 0
    # Simulate games
    for _ in range(n_sim):
        score= q.play(draw=False, player=lambda state: neural_choice(model,state))
        total_score += score
    #realscore= q.play(draw=True, player=lambda state: neural_choice(model,state))
    solution_fitness = total_score / n_sim
    return solution_fitness

def fitness_func_wrapper(ga_instance, solution, sol_idx):
    """
    Top-level wrapper for fitness calculation. 
    Accesses variables attached to the ga_instance.
    """
    # We retrieve the model and n_sim we attached earlier
    return fitness_func_b(solution, ga_instance.model, ga_instance.n_sim)

def callback_generation_wrapper(ga_instance):
    """
    Top-level wrapper for generation callbacks.
    """
    # Use variables attached to ga_instance or global constants
    utl.callback_generation_b(
        ga_instance, 
        ga_instance.num_generations, # Built-in PyGAD attribute
        ga_instance.start_time,      # Custom attribute we will add
        PRINT_EVERY
    )

################################################################
###                                                          ###
### SECTION SPECIFIQUE POUR Q*BERT                           ###
###                                                          ###
################################################################

def train(n_solutions=N_SOLUTIONS, n_generations=N_GENERATIONS, n_sim=N_SIM, n_parents_mating=N_PARENTS_MATING, seed=SEED, save=True, existing_model_path=None):
    torchu.set_seed(seed)
    os.environ['SDL_VIDEODRIVER'] = 'dummy'
    os.environ['SDL_AUDIODRIVER'] = 'dummy'
    pygame.init()
    # Create the PyTorch model.
    n_inputs = 42
    n_hidden = 100
    n_outputs = 5
    args = [n_inputs, n_hidden, n_outputs]
    if(existing_model_path == None):
        model = create_model(*args).to(device)
    else:
        model = torchu.load_model(existing_model_path, create_func=create_model, device=device)

    if existing_model_path:
        # Instead of random, start with the loaded weights + small noise
        base_weights = torchga.model_weights_as_vector(model=model)
        initial_population = []
        for _ in range(n_solutions):
            # Add 10% Gaussian noise to create a population around the pre-trained model
            noise = np.random.normal(0, 0.1, size=base_weights.shape)
            initial_population.append(base_weights + noise)
    else:
        torch_ga = torchga.TorchGA(model=model, num_solutions=n_solutions)
        initial_population = torch_ga.population_weights

    # Create an instance of the pygad.GA class
    # Check the documentation for more information: https://pygad.readthedocs.io/en/latest/pygad.html#pygad-ga-class
    ga_instance = pygad.GA(num_generations=n_generations,
                           num_parents_mating=n_parents_mating,
                           initial_population=initial_population,
                           fitness_func=fitness_func_wrapper,
                           on_generation=callback_generation_wrapper,
                           random_seed=seed,
                           mutation_probability=0.01,
                           parallel_processing=["process", NB_THREADS], 
                           stop_criteria="reach_%d" % q.MAX_SCORE)
    ga_instance.model = model
    ga_instance.n_sim = n_sim
    ga_instance.start_time = time.time()

    print("Begin learning...")
    t0 = time.time()
    # Start the genetic algorithm evolution.
    ga_instance.run()
    print("Learning finished")

    # After the generations complete, some plots are shown that summarize how the outputs/fitness values evolve over generations.
    # ga_instance.plot_fitness(title="Disk prediction - Iteration vs. Fitness", linewidth=4)

    # Returning the details of the best solution.
    best_sol, best_sol_fitness, best_sol_idx = ga_instance.best_solution()
    print("Fitness value of the best solution = {solution_fitness}".format(solution_fitness=best_sol_fitness))
    print("Index of the best solution : {solution_idx}".format(solution_idx=best_sol_idx))

    # Fetch the parameters of the best solution.
    best_solution_weights = torchga.model_weights_as_dict(model=model, weights_vector=best_sol)
    if save:
        torchu.save_model(best_solution_weights, args, best_sol_fitness, n_generations, prefix="qbot_")
    model.load_state_dict(best_solution_weights)
    test(model=model)


def test(model=None, model_file_path=None, seed=SEED,Final_test=False):
    torchu.set_seed(seed)
    pygame.init()
    
    if model is None:
        model = torchu.load_model(model_file_path, create_model, device=device)

    model.eval()
    if Final_test:
        score= q.play(draw=True, player=lambda state: neural_choice(model,state))
    else:
        score= q.play(draw=False, player=lambda state: neural_choice(model,state))
    print(score)


# MAIN  ################################################################################################################

def parse_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("--mode", type=str, choices=["train", "test"], default="train")
    parser.add_argument("--n_solutions", "-nsol", type=int, default=N_SOLUTIONS,
                        help="population size")
    parser.add_argument("--n_generations", "-ngen", type=int, default=N_GENERATIONS,
                        help="number of generations")
    parser.add_argument("--n_simulations", "-nsim", type=int, default=N_SIM,
                        help="number of random simulations run to compute fitness")
    parser.add_argument("--n_parents_mating", "-npar", type=int, default=N_PARENTS_MATING,
                        help="number of solutions combined during crossover")
    parser.add_argument("--seed", type=int, default=SEED,
                        help="random seed for initialization")
    parser.add_argument("--dont_save_model", "-nomod", action="store_true",
                        help="do not save trained model")
    parser.add_argument("--model_file", "-modf", type=str,
                        help="model to load for testing")

    args = parser.parse_args()
    return args


def main(args):
    if args.mode == "train":
        train(n_solutions=args.n_solutions,
              n_generations=args.n_generations,
              n_sim=args.n_simulations,
              n_parents_mating=args.n_parents_mating,
              seed=args.seed,
              save=not args.dont_save_model)
    elif args.mode == "test":
        test(model_file_path=args.model_file,
             seed=args.seed,Final_test=True)


if __name__ == "__main__":
    main(parse_args())
