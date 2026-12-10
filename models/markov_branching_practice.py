import numpy as np

#Default course passing rates
default_pass_rates = {
    "CS1": 0.75,
    "CS2": 0.70,
    "CS3": 0.80,
    "CS4": 0.60,
    "CS5": 0.85,
    "CS6": 0.90,
    "CS7": 0.80
}

#Validate course passing rates
def validate_pass_rates(pass_rates):
    for course in default_pass_rates:
        if course not in pass_rates:
            raise ValueError(f"Missing passing rate for course {course}")

        rate = pass_rates[course]

        if not 0 <= rate <= 1:
            raise ValueError(
                f"Passing rate for course {course} must be between 0 and 1.")

#Validate starting enrollment
def validate_initial_students(initial_students):
    if initial_students.shape != (4,):
        raise ValueError(
            "Starting enrollment must contain exactly 4 values."
        )
    if not np.all(np.isfinite(initial_students)):
        raise ValueError(
            "Student counts must be finite numbers."
        )

    if np.any(initial_students < 0):
        raise ValueError(
            "Student counts cannot be negative."
        )

    if initial_students[3] != 0:
        raise ValueError(
            "The Done state must start at zero"
        )

#Build the original transition matrix
def build_original_matrix(pass_rates):
    return np.array([
        [1 - pass_rates["CS1"], pass_rates["CS1"], 0, 0],
        [0, 1 - pass_rates["CS2"], pass_rates["CS2"], 0],
        [0, 0, 1 - pass_rates["CS3"], pass_rates["CS3"]],
        [0, 0, 0, 1 ]
    ])

#Built the first branch transition matrix
def build_branch1_matrix(pass_rates):
    return np.array([
        [1 - pass_rates["CS4"], pass_rates["CS4"], 0],
        [0, 1 - pass_rates["CS6"], pass_rates["CS6"]],
        [0, 0, 1 ],
    ])

#Built the second branch transition matrix
def build_branch2_matrix(pass_rates):
    return np.array([
        [1 - pass_rates["CS5"], pass_rates["CS5"], 0],
        [0, 1 - pass_rates["CS7"], pass_rates["CS7"]],
        [0, 0, 1 ]
    ])
    
#Build the joint transition matrix for both branches
def build_joint_matrix(pass_rates):
    branch1_matrix = build_branch1_matrix(pass_rates)
    branch2_matrix = build_branch2_matrix(pass_rates)
    
    return np.kron(branch1_matrix, branch2_matrix)

#Names of the 9 forecast output columns
forecast_states = [
    "CS1", "CS2", "CS3",
    "CS4", "CS6",
    "CS5", "CS7",
    "Done CS6", "Done CS7",
    "Done Both"
]
#original four-state example
states = ["CS1", "CS2", "CS3", "Done"]

transition_matrix = np.array([
    [0.25, 0.75, 0.00, 0.00],
    [0.00, 0.30, 0.70, 0.00],
    [0.00, 0.00, 0.20, 0.80],
    [0.00, 0.00, 0.00, 1.00]
])

#Starting enrollment
students = np.array([100, 100, 100, 0])

#first branch: CS4 -> CS6 -> Done
branch1_states = ["CS4", "CS6","Done"]

branch1_matrix = np.array([
    [0.40, 0.60, 0.00],
    [0.00, 0.10, 0.90],
    [0.00, 0.00, 1.00]
])

#Second branch: CS5 -> CS7 -> Done
branch2_states = ["CS5", "CS7", "Done"]

branch2_matrix = np.array([
    [0.15, 0.85, 0.00],
    [0.00, 0.20, 0.80],
    [0.00, 0.00, 1.00]
])


#forecast 4 semesters automatically
def forecast_branches(semesters, pass_rates=None, initial_students=None):
    """
    Forecast student enrollment accross two parallel course branshes.

    Parameters:
        semesters: Number of semesters to forecast.
        pass_rates: Dictionary of passing rates for CS1 through CS7.
                    Each rate must be between 0 and 1.
                    Uses default enrollment if not provided
    Return:
         A NumPy array with one row per semester and ten columns,
         ordered according to forecast_states.
         Joint completion assumes independent progression through the two branches.
    """
    #Validate the number of semesters
    if not isinstance(semesters, int) or isinstance(semesters, bool):
        raise ValueError("The number of semesters must be an integer.")

    if semesters < 1:
        raise ValueError("The number of semesters must be at least 1.")

    #Use default passing rates if none are provided
    if pass_rates is None:
        pass_rates = default_pass_rates.copy()

    #Validate passing rates
    validate_pass_rates(pass_rates)

    #Generate dynamic transition matrices
    transition_matrix = build_original_matrix(pass_rates)
    branch1_matrix = build_branch1_matrix(pass_rates)
    branch2_matrix = build_branch2_matrix(pass_rates)
    
    joint_matrix = build_joint_matrix(pass_rates)

    #use default enrollment if none is provided
    if initial_students is None:
        initial_students = students.copy()

    original = np.array(initial_students, dtype=float)

    #Validate starting enrollment
    validate_initial_students(original)

    branch1 = np.zeros(3)
    branch2 = np.zeros(3)
    joint_students = np.zeros(9)

    forecast_results = []

    for semester in range(1, semesters +1 ):

        #Advance the original chain
        original_next = original @ transition_matrix

        #count only New student completing CS3
        new_completions = original_next[3] - original[3]

        #advance students already in the branches
        branch1 = branch1 @ branch1_matrix
        branch2 = branch2 @ branch2_matrix
        
        joint_students = joint_students @joint_matrix   

        #Add new students to both branches
        branch1[0] += new_completions
        branch2[0] += new_completions
        
        joint_students[0] += new_completions

        #update the original chain
        original = original_next

        combined_forecast = np.concatenate((
            original[:3],
            branch1[:2],
            branch2[:2],
            branch1[2:],
            branch2[2:],
            joint_students[8:]
        ))

        forecast_results.append(combined_forecast.copy())

    return np.array(forecast_results)
#run the forecast for 4 semesters
if __name__ == "__main__":
    custom_rates = default_pass_rates.copy()
    custom_rates["CS1"] = 0.90

    results = forecast_branches(
        4,
        pass_rates=custom_rates,
        initial_students=[150, 80, 50, 0]
    )
    print(results)

