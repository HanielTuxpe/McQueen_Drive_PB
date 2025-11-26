#region VEXcode Generated Robot Configuration
from vex import *
import vex

# Brain should be defined by default
brain=Brain()

# Robot configuration code
controller_1 = Controller(PRIMARY)

motor_thread = Motor(Ports.PORT2, GearSetting.RATIO_6_1, False)
motor_thread_2 = Motor(Ports.PORT1, GearSetting.RATIO_6_1, False)
motor_thread_3 = Motor(Ports.PORT11, GearSetting.RATIO_6_1, False)
motor_thread_4 = Motor(Ports.PORT13, GearSetting.RATIO_6_1, False)
motor_3 = Motor(Ports.PORT3, GearSetting.RATIO_36_1, True)
# Pneu (two independent pistons)
pneu_a = DigitalOut(brain.three_wire_port.h)
pneu_b = DigitalOut(brain.three_wire_port.g)


left_motor_a = Motor(Ports.PORT12, GearSetting.RATIO_18_1, True)
left_motor_b = Motor(Ports.PORT4, GearSetting.RATIO_18_1, True)
left_drive_smart = MotorGroup(left_motor_a, left_motor_b)
right_motor_a = Motor(Ports.PORT5, GearSetting.RATIO_18_1, False)
right_motor_b = Motor(Ports.PORT3, GearSetting.RATIO_18_1, False)
right_drive_smart = MotorGroup(right_motor_a, right_motor_b)
drivetrain = DriveTrain(left_drive_smart, right_drive_smart, 319.19, 457.2, 203.2, MM, 0.5)

pneu = DigitalOut(brain.three_wire_port.a)

# wait for rotation sensor to fully initialize
wait(30, MSEC)

# define variables used for controlling motors based on controller inputs
drivetrain_l_needs_to_be_stopped_controller_1 = False
drivetrain_r_needs_to_be_stopped_controller_1 = False

# define a task that will handle monitoring inputs from controller_1
def rc_auto_loop_function_controller_1():
    global drivetrain_l_needs_to_be_stopped_controller_1, drivetrain_r_needs_to_be_stopped_controller_1, remote_control_code_enabled
    # process the controller input every 20 milliseconds
    # update the motors based on the input values
    while True:
        if remote_control_code_enabled:
            
            # calculate the drivetrain motor velocities from the controller joystick axies
            # left = axis3 + axis1
            # right = axis3 - axis1
            drivetrain_left_side_speed = controller_1.axis3.position() + controller_1.axis1.position()
            drivetrain_right_side_speed = controller_1.axis3.position() - controller_1.axis1.position()
            
            # check if the value is inside of the deadband range
            if drivetrain_left_side_speed < 5 and drivetrain_left_side_speed > -5:
                # check if the left motor has already been stopped
                if drivetrain_l_needs_to_be_stopped_controller_1:
                    # stop the left drive motor
                    left_drive_smart.stop()
                    # tell the code that the left motor has been stopped
                    drivetrain_l_needs_to_be_stopped_controller_1 = False
            else:
                # reset the toggle so that the deadband code knows to stop the left motor next
                # time the input is in the deadband range
                drivetrain_l_needs_to_be_stopped_controller_1 = True
            # check if the value is inside of the deadband range
            if drivetrain_right_side_speed < 5 and drivetrain_right_side_speed > -5:
                # check if the right motor has already been stopped
                if drivetrain_r_needs_to_be_stopped_controller_1:
                    # stop the right drive motor
                    right_drive_smart.stop()
                    # tell the code that the right motor has been stopped
                    drivetrain_r_needs_to_be_stopped_controller_1 = False
            else:
                # reset the toggle so that the deadband code knows to stop the right motor next
                # time the input is in the deadband range
                drivetrain_r_needs_to_be_stopped_controller_1 = True
            
            # only tell the left drive motor to spin if the values are not in the deadband range
            if drivetrain_l_needs_to_be_stopped_controller_1:
                left_drive_smart.set_velocity(drivetrain_left_side_speed, PERCENT)
                left_drive_smart.spin(FORWARD)
            # only tell the right drive motor to spin if the values are not in the deadband range
            if drivetrain_r_needs_to_be_stopped_controller_1:
                right_drive_smart.set_velocity(drivetrain_right_side_speed, PERCENT)
                right_drive_smart.spin(FORWARD)
        # wait before repeating the process
        wait(20, MSEC)

# define variable for remote controller enable/disable
remote_control_code_enabled = True

rc_auto_loop_thread_controller_1 = Thread(rc_auto_loop_function_controller_1)

# ---------- VARIABLES GLOBALES---------- #
first_pos = 0
sec_pos = 65
# ---------- CLASSES ---------- #
class McQueen:
    
    def __init__(self, brain): 
        self.brain = brain
        brain.screen.clear_screen()

    # ---------- DRAWING LIGHTNIGNS ---------- #
    def dibujar_rayo(self, x_inicio, y_inicio):
        self.brain.screen.set_pen_width(5)
        self.brain.screen.set_pen_color(vex.Color.YELLOW)
        self.brain.screen.draw_line(x_inicio, y_inicio, x_inicio + 15, y_inicio - 15) 
        self.brain.screen.draw_line(x_inicio + 15, y_inicio - 15, x_inicio, y_inicio - 25)  
        self.brain.screen.draw_line(x_inicio, y_inicio - 25, x_inicio + 15, y_inicio - 35)

    # ---------- CLEAR LIGHTNIGNS ---------- #
    def borrar_rayo(self, x_inicio, y_inicio):
        self.brain.screen.set_pen_color(vex.Color.BLACK)
        self.brain.screen.draw_line(x_inicio, y_inicio, x_inicio + 15, y_inicio - 15)
        self.brain.screen.draw_line(x_inicio + 15, y_inicio - 15, x_inicio, y_inicio - 25)
        self.brain.screen.draw_line(x_inicio, y_inicio - 25, x_inicio + 15, y_inicio - 35)

    # ---------- DRAW LETTERS ---------- #
    def letras(self, x_inicio, y_inicio, segmentos, color):
        self.brain.screen.set_pen_width(9)
        self.brain.screen.set_pen_color(color)
        
        for x1, y1, x2, y2 in segmentos:
            self.brain.screen.draw_line(x_inicio + x1, y_inicio + y1, x_inicio + x2, y_inicio + y2)
            wait(100, MSEC)

    # ---------- DRAW ROBOT NAME ---------- #
    def mcQueen(self):
        x_inicio, y_inicio = 130, 120 
        letras = {
            'M': [(0, 0, 0, -30), (0, -30, 10, -15), (10, -15, 20, -30), (20, -30, 20, 0)],
            'c': [(20, 0, 0, 0), (0, 0, 0, -30), (0, -30, 20, -30)],
            'Q': [(0, 0, 20, 0), (0, 0, 0, -30), (20, 0, 20, -30), (0, -30, 20, -30), (10, -15, 25, -5)],
            'U': [(0, -30, 0, 0), (0, 0, 20, 0), (20, 0, 20, -30)],
            'E': [(20, 0, 0, 0), (0, 0, 0, -30), (0, -15, 15, -15), (0, -30, 20, -30)],
            'N': [(0, 0, 0, -30), (0, -30, 20, 0), (20, 0, 20, -30)]
        }

        x_offset = 0
        for letra in "McQUEEN":
            self.letras(x_inicio + x_offset, y_inicio, letras[letra], vex.Color.YELLOW)
            x_offset += 45  

    # ---------- LIGHTNIGNS FUNCTION ---------- #
    def rayos(self):
        while True:
            for i in range(10):
                x1 = 50 + i * 40  
                self.dibujar_rayo(x1, 50)  
                x2 = 50 + i * 40
                self.dibujar_rayo(x2, 200)  
                wait(100, MSEC)

            for i in range(10):
                x = 50 + i * 40
                self.borrar_rayo(x, 50)  
                self.borrar_rayo(x, 200) 
                wait(100, MSEC)

    # ---------- SETUP ROBOT NAME ---------- #
    def setup_name(self):
        self.mcQueen()
        self.rayos()

# ---------- THREADMILL CLASS ----------
class ThreadMill:

    def __init__(self, motorA, motorB, motorC, motorD):
        self.A = motorA
        self.B = motorB
        self.C = motorC
        self.D = motorD

        # Estados
        self.state_forward = False
        self.state_back = False
        self.state_opposite = False
        self.state_forward2 = False   # ← NUEVO toggle para motor C

    # ========== TOGGLES EXISTENTES ==========
    def toggle_forward(self):
        if self.state_forward:
            self.stop()
        else:
            self.forward()
        self.state_forward = not self.state_forward
        self.state_back = False
        self.state_opposite = False
        self.state_forward2 = False

    def toggle_backward(self):
        if self.state_back:
            self.stop()
        else:
            self.backward()
        self.state_back = not self.state_back
        self.state_forward = False
        self.state_opposite = False
        self.state_forward2 = False

    def toggle_opposite(self):
        if self.state_opposite:
            self.stop()
        else:
            self.opposite()
        self.state_opposite = not self.state_opposite
        self.state_forward = False
        self.state_back = False
        self.state_forward2 = False

    # ========== NUEVO TOGGLE PARA MOTOR C ==========
    def toggle_forward_2(self):
        if self.state_forward2:
            self.stop_C()
        else:
            self.forward_2()
        self.state_forward2 = not self.state_forward2

        # Desactivar otros modos
        self.state_forward = False
        self.state_back = False
        self.state_opposite = False

    # ========== MOTORES ==========
    def forward(self):
        self.A.spin(FORWARD, 100, PERCENT)
        self.B.spin(FORWARD, 100, PERCENT)
        self.D.spin(FORWARD, 60, PERCENT)

    def backward(self):
        self.A.spin(REVERSE, 100, PERCENT)
        self.B.spin(REVERSE, 100, PERCENT)
        self.D.spin(REVERSE, 60, PERCENT)

    def opposite(self):
        self.A.spin(REVERSE, 75, PERCENT)
        self.B.spin(REVERSE, 75, PERCENT)
        self.D.spin(REVERSE, 75, PERCENT)

    # ----- NUEVO MOTOR C -----
    def forward_2(self):
        self.C.spin(FORWARD, 100, PERCENT)

    def stop_C(self):
        self.C.stop()

    # ========== STOP GENERAL ==========
    def stop(self):
        self.A.stop()
        self.B.stop()
        self.C.stop()
        self.D.stop()
        # Motor D no se usa aún pero queda listo

# ---------- PNEUMATIC SYSTEM ----------
class Pneu:

    def __init__(self, p_a, p_b):
        self.pistonA = p_a
        self.pistonB = p_b

        self.stateA = False
        self.stateB = False

    def toggle_A(self):
        self.stateA = not self.stateA   # Cambia estado
        self.pistonA.set(self.stateA)   # Aplica al piston

    def toggle_B(self):
        self.stateB = not self.stateB
        self.pistonB.set(self.stateB)



# =========================================================
#                 INSTANCIAS PRINCIPALES
# =========================================================

threadmill = ThreadMill(motor_thread, motor_thread_2, motor_thread_3, motor_thread_4)
pistons = Pneu(pneu_a, pneu_b)
mcqueen = McQueen(brain)


# =========================================================
#                 COMPETITION  (POO)
# =========================================================

def pre_auton():
    pass

def autonomous():
    pass       # ← lo pediste vacío

def driver_control():
    controller_1.screen.clear_screen()
    controller_1.screen.print("DRIVE MODE")

    controller_1.buttonR1.pressed(threadmill.toggle_forward)
    controller_1.buttonR2.pressed(threadmill.toggle_backward)

    controller_1.buttonL1.pressed(pistons.toggle_A)
    controller_1.buttonL2.pressed(pistons.toggle_B)
    controller_1.buttonX.pressed(threadmill.toggle_opposite)
    
    controller_1.buttonB.pressed(threadmill.toggle_forward_2)

# Hilo del nombre
Thread(mcqueen.setup_name)

# Competition Mode
Competition(driver_control, autonomous)

pre_auton()
