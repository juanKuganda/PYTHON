import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt 

# Define the universe variables
suhu = ctrl.Antecedent(np.arange(0, 101, 1), 'suhu')
ac = ctrl.Consequent(np.arange(0, 101, 1), 'ac')

# Define the membership functions for suhu
suhu['dingin'] = fuzz.trimf(suhu.universe, [0, 0, 50])
suhu['sejuk'] = fuzz.trimf(suhu.universe, [0, 50, 100])
suhu['normal'] = fuzz.trimf(suhu.universe, [50, 100, 100])
suhu['hangat'] = fuzz.trimf(suhu.universe, [50, 100, 150])
suhu['panas'] = fuzz.trimf(suhu.universe, [100, 150, 150])

# Define the membership functions for ac
ac['rendah'] = fuzz.trimf(ac.universe, [0, 0, 50])
ac['sedang'] = fuzz.trimf(ac.universe, [0, 50, 100])
ac['tinggi'] = fuzz.trimf(ac.universe, [50, 100, 100])

# Define the fuzzy rules
rule1 = ctrl.Rule(suhu['dingin'], ac['tinggi'])
rule2 = ctrl.Rule(suhu['sejuk'], ac['sedang'])
rule3 = ctrl.Rule(suhu['normal'], ac['sedang'])
rule4 = ctrl.Rule(suhu['hangat'], ac['rendah'])
rule5 = ctrl.Rule(suhu['panas'], ac['rendah'])


system = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5])
simulation = ctrl.ControlSystemSimulation(system)


simulation.input['suhu'] = 75
simulation.compute()

# Print the output
hasil_pengaturan_ac = simulation.output['ac']
print('Hasil pengaturan AC:', hasil_pengaturan_ac)