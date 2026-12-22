from maya import cmds
from bousterRig import modules

def biped_template():
    cmds.spaceLocator(n="world_loc")
    cmds.hide("world_loc")

    # Root
    root = modules.Controller("root", shape="cross", color="GREEN",scale=(4, 4, 4))
    cmds.group(root.offset, n="mod_root")

    # Arm Controllers
    shoulder_l = modules.System("clavicle_l", name="clavicle_L", shape="cube", scale=(.5, .1, .1), move=(20, -150, 0))
    shoulder_r = modules.System("clavicle_r", name="clavicle_R", shape="cube", scale=(.5, .1, .1), move=(-20, 150, 0))

    arm_l = modules.IKFKSwitch("upperarm_l", "arm_L", ik_scale=0.75, orientToObject=True)

    index_l = modules.IKFKSwitch("index_01_l", "index_L", direction="forward", ik_scale=0.1,
             setting_scale=0.05, setting_distance=50, scalePoleVector=0.05, pvDistance=5, settingsorientToObject=True,
             fk_scale=0.1,orientToObject=True)
    middle_l = modules.IKFKSwitch("middle_01_l", "middle_L", direction="forward", ik_scale=0.1,
             setting_scale=0.05, setting_distance=50, scalePoleVector=0.05, pvDistance=5, settingsorientToObject=True,
             fk_scale=0.1,orientToObject=True)
    ring_l = modules.IKFKSwitch("ring_01_l", "ring_L", direction="forward", ik_scale=0.1,
             setting_scale=0.05, setting_distance=50,scalePoleVector=0.05, pvDistance=5, settingsorientToObject=True)
    pinky_l = modules.IKFKSwitch("pinky_01_l", "pinky_L", direction="forward", ik_scale=0.1,
             setting_scale=0.05, setting_distance=50, scalePoleVector=0.05, pvDistance=5, settingsorientToObject=True,
             fk_scale=0.1,orientToObject=True)
    thumb_l = modules.IKFKSwitch("thumb_01_l", "thumb_L", direction="forward", ik_scale=0.1,
             setting_scale=0.05, setting_distance=50, scalePoleVector=0.05, pvDistance=5, settingsorientToObject=True,
             fk_scale=0.1,orientToObject=True)
    fingers_L = cmds.group([index_l.mod, middle_l.mod, ring_l.mod, pinky_l.mod, thumb_l.mod], n="mod_fingers_L")

    arm_r = modules.IKFKSwitch("upperarm_r", "arm_R", ik_scale=0.75, orientToObject=True)
    index_r = modules.IKFKSwitch("index_01_r", "index_R", direction="forward", ik_scale=0.1,
                 setting_scale=0.05, setting_distance=50, scalePoleVector=0.05, pvDistance=5, settingsorientToObject=True,
                 fk_scale=0.1,orientToObject=True)
    middle_r = modules.IKFKSwitch("middle_01_r", "middle_R", direction="forward", ik_scale=0.1,
                 setting_scale=0.05, setting_distance=50, scalePoleVector=0.05, pvDistance=5, settingsorientToObject=True,
                 fk_scale=0.1,orientToObject=True)
    ring_r = modules.IKFKSwitch("ring_01_r", "ring_R", direction="forward", ik_scale=0.1,
                 setting_scale=0.05, setting_distance=50, scalePoleVector=0.05, pvDistance=5, settingsorientToObject=True,
                 fk_scale=0.1,orientToObject=True)
    pinky_r = modules.IKFKSwitch("pinky_01_r", "pinky_R", direction="forward", ik_scale=0.1,
                 setting_scale=0.05, setting_distance=50, scalePoleVector=0.05, pvDistance=5, settingsorientToObject=True,
                 fk_scale=0.1,orientToObject=True)
    thumb_r = modules.IKFKSwitch("thumb_01_r", "thumb_R", direction="forward", ik_scale=0.1,
                 setting_scale=0.05, setting_distance=50, scalePoleVector=0.05, pvDistance=5, settingsorientToObject=True,
                 fk_scale=0.1,orientToObject=True)
    fingers_R = cmds.group([index_r.mod, middle_r.mod, ring_r.mod, pinky_r.mod, thumb_r.mod], n="mod_fingers_R")

    leg_l = modules.IKFKSwitch("thigh_l", "leg_L", orientToObject=False, xAlignSettings=True)
    leg_r = modules.IKFKSwitch("thigh_r", "leg_R", orientToObject=False, xAlignSettings=True)

    # Central Controllers
    spine = modules.IKSplineSystem()
    neck = modules.NeckSystem()

    cmds.parentConstraint(spine.endSocket, neck.startSocket, mo=True)

    # Shoulders
    cmds.parentConstraint(spine.endSocket, shoulder_l.startSocket, mo=True)
    cmds.parentConstraint(spine.endSocket, shoulder_r.startSocket, mo=True)

    # Left arm
    cmds.parentConstraint(shoulder_l.endSocket, arm_l.ik_socket, mo=True)
    cmds.parentConstraint(shoulder_l.endSocket, arm_l.fk_socket, mo=True)

    # Fingers
    cmds.parentConstraint(arm_l.endSocket, fingers_L, mo=True)
    cmds.parentConstraint(arm_r.endSocket, fingers_R, mo=True)

    # Right arm
    cmds.parentConstraint(shoulder_r.endSocket, arm_r.ik_socket, mo=True)
    cmds.parentConstraint(shoulder_r.endSocket, arm_r.fk_socket, mo=True)

    # Spine
    cmds.parentConstraint(spine.body_socket, leg_l.ik_socket, mo=True)
    cmds.parentConstraint(root.curve, leg_l.pv_socket.offset, mo=True)
    
    cmds.parentConstraint(spine.body_socket, leg_r.ik_socket, mo=True)
    cmds.parentConstraint(root.curve, leg_r.pv_socket.offset, mo=True)
     # Root Constraints
    cmds.parentConstraint(root.curve, "root")
    cmds.parentConstraint(root.curve, spine.startSocket, mo=True)
    cmds.parentConstraint(root.curve, leg_l.ik_controller_socket, mo=True)
    cmds.parentConstraint(root.curve, leg_r.ik_controller_socket, mo=True)
    cmds.parentConstraint(root.curve, arm_r.ik_controller_socket, mo=True)
    cmds.parentConstraint(root.curve, arm_l.ik_controller_socket, mo=True)
    cmds.parentConstraint(root.curve, leg_l.settings_socket, mo=True)
    cmds.parentConstraint(root.curve, leg_r.settings_socket, mo=True)
    cmds.parentConstraint(root.curve, arm_r.settings_socket, mo=True)
    cmds.parentConstraint(root.curve, arm_l.settings_socket, mo=True)

def quadruped_template(name="quadruped", mesh=None):
    cmds.spaceLocator(n="world_loc")
    cmds.hide("world_loc")
    # Root
    root = modules.Controller("root", shape="cross", color="GREEN",scale=(4, 4, 4))
    cmds.group(root.offset, n="mod_root")

    #Shoulder
    shoulder_l = modules.System("clavicle_l", name="clavicle_L", shape="cube", scale=(.5, .1, .1), move=(20, -150, 0))
    shoulder_r = modules.System("clavicle_r", name="clavicle_R", shape="cube", scale=(.5, .1, .1), move=(-20, 150, 0))

    # Limbs
    limb_f_l = modules.IKFKSwitch("upperlimb_f_l", "limb_f_L", orientToObject=True, direction="forward", 
            softIK=True, footRoll=True, footRollLoc="piv_heel_f_L", footRoll_dir=1, xAlignSettings=True)
    limb_f_r = modules.IKFKSwitch("upperlimb_f_r", "limb_f_R", orientToObject=True, direction="forward", 
            softIK=True, footRoll=True, footRollLoc="piv_heel_f_R", footRoll_dir=-1, xAlignSettings=True)

    # Arm constraints

    cmds.parentConstraint(shoulder_l.endSocket, limb_f_l.ik_socket, mo=True)
    cmds.parentConstraint(root.curve, limb_f_l.pv_socket.offset, mo=True)

    cmds.parentConstraint(shoulder_r.endSocket, limb_f_r.ik_socket, mo=True)
    cmds.parentConstraint(root.curve, limb_f_r.pv_socket.offset, mo=True)

    limb_b_l = modules.IKFKSwitch("upperlimb_b_l", "limb_b_L", orientToObject=True, 
            softIK=True, footRoll=True, footRollLoc="piv_heel_b_L", footRoll_dir=1, xAlignSettings=True)
    
    limb_b_r = modules.IKFKSwitch("upperlimb_b_r", "limb_b_R", orientToObject=True, 
            softIK=True, footRoll=True, footRollLoc="piv_heel_b_R", footRoll_dir=-1)


    # Spine
    spine = modules.IKSplineSystem()

    # Neck
    neck = modules.NeckSystem()

    cmds.parentConstraint(spine.endSocket, shoulder_l.startSocket, mo=True)
    cmds.parentConstraint(spine.endSocket, shoulder_r.startSocket, mo=True)

    cmds.parentConstraint(spine.body_socket, limb_b_l.ik_socket, mo=True)
    cmds.parentConstraint(root.curve, limb_b_l.pv_socket.offset, mo=True)

    cmds.parentConstraint(spine.body_socket, limb_b_r.ik_socket, mo=True)
    cmds.parentConstraint(root.curve, limb_b_r.pv_socket.offset, mo=True)

    cmds.parentConstraint(spine.endSocket, neck.startSocket, mo=True)
    # Root Constraints
    cmds.parentConstraint(root.curve, spine.startSocket, mo=True)
    cmds.parentConstraint(root.curve, limb_b_l.ik_controller_socket, mo=True)
    cmds.parentConstraint(root.curve, limb_b_r.ik_controller_socket, mo=True)
    cmds.parentConstraint(root.curve, limb_f_r.ik_controller_socket, mo=True)
    cmds.parentConstraint(root.curve, limb_f_l.ik_controller_socket, mo=True)
    cmds.parentConstraint(root.curve, limb_b_l.settings_socket, mo=True)
    cmds.parentConstraint(root.curve, limb_b_r.settings_socket, mo=True)
    cmds.parentConstraint(root.curve, limb_f_r.settings_socket, mo=True)
    cmds.parentConstraint(root.curve, limb_f_l.settings_socket, mo=True)

    rig = cmds.group([s for s in cmds.ls("mod_*") if cmds.listRelatives(s, parent=True) is None], n="RIG")
    cmds.parent("world_loc", rig)
    skeleton = cmds.group("root", n="SKELETON")
    _mesh = cmds.group(mesh, n="GEO") if mesh else None
    cmds.group([rig, skeleton, _mesh], n=name)