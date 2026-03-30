import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

'''
Cria um sistema Fuzzy que recebe como input a diferença dos niveis
e o efeito do ataque e devolve como input a probabilidade de ganhar
'''

def calculate_prob(level_input, effect_input):

    level_input = max(-10, min(level_input, 10))

    # Antecedents are the inputs of the rules
    level  = ctrl.Antecedent(np.arange(-10, 11, 1), 'level')
    effect = ctrl.Antecedent(np.array([0, 0.25, 0.5, 1, 2, 4]), 'effect')

    # Consequents are the ouputs of the rules
    prob   = ctrl.Consequent(np.arange(0, 1.1, 0.1), 'prob')

    print(f"Universes: \n   level-difference: {level.universe} \n   effect: {effect.universe} \n   probability: {prob.universe}")

    # Memberships functions (discrete as in our classes)
    # LEVEL (3 estados)
    level['bad']     = np.array([1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 0.9, 0.8, 0.5, 0.2, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0])
    level['neutral'] = np.array([0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.3, 0.6, 0.9, 1.0, 0.9, 0.6, 0.3, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0])
    level['good']    = np.array([0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.2, 0.5, 0.8, 0.9, 1.0, 1.0, 1.0, 1.0, 1.0, 1.0])

    # EFFECT (3 estados)
    effect['weak']   = np.array([1.0, 0.8, 0.6, 0.0, 0.0, 0.0])
    effect['normal'] = np.array([0.0, 0.0, 0.3, 1.0, 0.0, 0.0])
    effect['strong'] = np.array([0.0, 0.0, 0.0, 0.3, 1.0, 1.0])

    # PROBABILITY (3 estados)
    prob['low']    = np.array([1.0, 0.8, 0.6, 0.4, 0.2, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0])
    prob['medium'] = np.array([0.0, 0.0, 0.2, 0.5, 0.8, 1.0, 0.8, 0.5, 0.2, 0.0, 0.0])
    prob['high']   = np.array([0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.2, 0.4, 0.6, 0.8, 1.0])

    # function to print membership functions:
    def print_membership(name, universe, mf, precision=1):

        items = [
            f"{u}/{mf_val:.{precision}f}"
            for u, mf_val in zip(universe, mf)
        ]
        print("     "+ name + ": { " + ", ".join(items) + " }")

    print("\nMembership functions:")
    print_membership("Level_Bad", level.universe, level['bad'].mf)
    print_membership("Level_Neutral", level.universe, level['neutral'].mf)
    print_membership("Level_Good", level.universe, level['good'].mf)
    print_membership("Effect_Weak", effect.universe, effect['weak'].mf)
    print_membership("Effect_Normal", effect.universe, effect['normal'].mf)
    print_membership("Effect_Strong", effect.universe, effect['strong'].mf)
    print_membership("Probability_Low", prob.universe, prob['low'].mf)
    print_membership("Probability_Medium", prob.universe, prob['medium'].mf)
    print_membership("Probability_High", prob.universe, prob['high'].mf)

    # Define rules
    rule1 = ctrl.Rule(level['good'] & effect['strong'], prob['high'])
    rule2 = ctrl.Rule(level['bad'] & effect['weak'], prob['low'])
    rule3 = ctrl.Rule(level['neutral'] & effect['normal'], prob['medium'])
    rule4 = ctrl.Rule(level['good'] & effect['weak'], prob['medium'])
    rule5 = ctrl.Rule(level['bad'] & effect['strong'], prob['medium'])
    rule6 = ctrl.Rule(level['good'] & effect['normal'], prob['high'])
    rule7 = ctrl.Rule(level['bad'] & effect['normal'], prob['low'])
    rule8 = ctrl.Rule(level['neutral'] & effect['weak'], prob['low'])
    rule9 = ctrl.Rule(level['neutral'] & effect['strong'], prob['high'])


    # PASSO 1) Valor de verdade das proposições atómicas das condições das regras
    l_pos = np.where(level.universe == int(level_input))[0][0]
    e_pos = np.where(effect.universe == effect_input)[0][0]

    l_bad     = level['bad'].mf[l_pos]
    l_neutral = level['neutral'].mf[l_pos]
    l_good    = level['good'].mf[l_pos]

    e_weak   = effect['weak'].mf[e_pos]
    e_normal = effect['normal'].mf[e_pos]
    e_strong = effect['strong'].mf[e_pos]

    print("\nPasso 1) Valores de verdade das proposições atómicas das condições das regras:")
    print(f"μ_level=bad({level_input}): {l_bad}")
    print(f"μ_level=neutral({level_input}): {l_neutral}")
    print(f"μ_level=good({level_input}): {l_good}")
    print(f"μ_effect=weak({effect_input}): {e_weak}")
    print(f"μ_effect=normal({effect_input}): {e_normal}")
    print(f"μ_effect=strong({effect_input}): {e_strong}")

    # PASSO 2) Determinação dos valores de verdade das condições lógicas
    # Definir os métodos a usar:

    rule1_and = min(l_good, e_strong)
    rule2_and = min(l_bad, e_weak)
    rule3_and = min(l_neutral, e_normal)
    rule4_and = min(l_good, e_weak)
    rule5_and = min(l_bad, e_strong)
    rule6_and = min(l_good, e_normal)
    rule7_and = min(l_bad, e_normal)
    rule8_and = min(l_neutral, e_weak)
    rule9_and = min(l_neutral, e_strong)

    print("\nPasso 2) Determinação dos valores de verdade das condições lógicas:")
    print(f"Ө_level=good_AND_effect=strong({level_input}, {effect_input}): {rule1_and}")
    print(f"Ө_level=bad_AND_effect=weak({level_input}, {effect_input}): {rule2_and}")
    print(f"Ө_level=neutral_AND_effect=normal({level_input}, {effect_input}): {rule3_and}")
    print(f"Ө_level=good_AND_effect=weak({level_input}, {effect_input}): {rule4_and}")
    print(f"Ө_level=bad_AND_effect=strong({level_input}, {effect_input}): {rule5_and}")
    print(f"Ө_level=good_AND_effect=normal({level_input}, {effect_input}): {rule6_and}")
    print(f"Ө_level=bad_AND_effect=normal({level_input}, {effect_input}): {rule7_and}")
    print(f"Ө_level=neutral_AND_effect=weak({level_input}, {effect_input}): {rule8_and}")
    print(f"Ө_level=neutral_AND_effect=strong({level_input}, {effect_input}): {rule9_and}")

    # PASSO 3) Determinação das contribuições de cada uma das N regras
    # Definir o metodo, neste caso truncate

    high_activation_r1 = np.minimum(rule1_and, prob['high'].mf)
    low_activation_r2  = np.minimum(rule2_and, prob['low'].mf)
    medium_activation_r3 = np.minimum(rule3_and, prob['medium'].mf)
    medium_activation_r4 = np.minimum(rule4_and, prob['medium'].mf)
    medium_activation_r5 = np.minimum(rule5_and, prob['medium'].mf)
    high_activation_r6 = np.minimum(rule6_and, prob['high'].mf)
    low_activation_r7  = np.minimum(rule7_and, prob['low'].mf)
    low_activation_r8  = np.minimum(rule8_and, prob['low'].mf)
    high_activation_r9 = np.minimum(rule9_and, prob['high'].mf)

    print("\nPasso 3) Determinação das contribuições de cada uma das N regras:")
    print_membership("Rule 1 (AND → high) μ_prob_1", prob.universe, high_activation_r1)
    print_membership("Rule 2 (AND → low) μ_prob_2", prob.universe, low_activation_r2)
    print_membership("Rule 3 (AND → medium) μ_prob_3", prob.universe, medium_activation_r3)
    print_membership("Rule 4 (AND → medium) μ_prob_4", prob.universe, medium_activation_r4)
    print_membership("Rule 5 (AND → medium) μ_prob_5", prob.universe, medium_activation_r5)
    print_membership("Rule 6 (AND → high) μ_prob_6", prob.universe, high_activation_r6)
    print_membership("Rule 7 (AND → low) μ_prob_7", prob.universe, low_activation_r7)
    print_membership("Rule 8 (AND → low) μ_prob_8", prob.universe, low_activation_r8)
    print_membership("Rule 9 (AND → high) μ_prob_9", prob.universe, high_activation_r9)

    # PASSO 4) Else-link
    # Definir o metodo, neste caso OR-link
    # .reduce faz tudo duma vez em vez de fazer 1 com 2 e resultado disso com 3 ...
    aggregated = np.maximum.reduce([
        high_activation_r1,
        low_activation_r2,
        medium_activation_r3,
        medium_activation_r4,
        medium_activation_r5,
        high_activation_r6,
        low_activation_r7,
        low_activation_r8,
        high_activation_r9
    ])

    print("\nPasso 4) Else-link:")
    print_membership("μ_prob_aggregated", prob.universe, aggregated)

    # PASSO 5) Desfuzzification
    # Definir o metodo, neste caso o Centroid

    prob_output = fuzz.defuzz(
        prob.universe,
        aggregated,
        "centroid"
    )

    print("\nPasso 5) Desfuzzy:")
    print(f"Exact value of the probability: {prob_output:.2f}")

    return prob_output
