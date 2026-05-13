domain_size = 3


# Fluid solver configuration
class FluidSolverConfiguration:
    solver_type =  "vms_fractional_step_solver"
    domain_size = 3
    TurbulenceModel = "None"

    # Velocity solver
    class velocity_linear_solver_config:
        solver_type = "BiConjugate gradient stabilized"
        tolerance = 1E-5
        max_iteration = 100
        preconditioner = "ILU0"
        scaling = False
    # Pressure solver
    class pressure_linear_solver_config:
        solver_type = "Conjugate gradient"
        tolerance = 1E-5
        max_iteration = 100
        preconditioner = "ILU0"
        scaling = False
    
    #convergence criteria settings
    vel_toll = 1E-3
    press_toll = 1E-3
    divergence_cleareance_step = 5
    
    #other solver settings
    oss_switch = 1
    compute_reactions = True
    time_order = 2
    predictor_corrector = False
    dynamic_tau = 0.01
    max_vel_its = 4
    max_press_its = 3
    laplacian_form = 1

#general problem settings
AutomaticDeltaTime = "Fixed"
Dt = 0.1
Start_time = 0.0
max_time = 5
nsteps = 50

Use_slip_conditions = True

groups_dictionary = {
        "volumen" : 1,
                   }
#output settings
output_time = 0.1
output_step = 1
VolumeOutput = True
nodal_results=["VELOCITY","PRESSURE","REACTION"]
gauss_points_results=[]
GiDPostMode = "Binary"
GiDWriteMeshFlag = True
GiDWriteConditionsFlag = True
GiDWriteParticlesFlag = False
GiDMultiFileFlag = "Single"

problem_name="channelFluid"
problem_path="/home/pablo/granada_kratos/channel.gid"
kratos_path="D:\Kratos"
