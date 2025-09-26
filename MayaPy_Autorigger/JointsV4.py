import importlib
import maya.cmds as base
import BodyLocatorsV4 as Locators

importlib.reload(Locators)

def createJoints(_bodyPrefix, _fingerPrefix, _spineamount, _maxY):
    
    base.select(deselect = True)
    
    global jointRadius
    
    spineAmount = _spineamount
    bodyPrefix = _bodyPrefix
    fingerPrefix = _fingerPrefix
    jointPrefix = "Rig_"
    jointRadius = _maxY*1.5
    
    if base.objExists("RIG"):
        print("Rig me ragged")
    else:
        jointGRP = base.group(em = True, name = "RIG")
    
##################    
## Create spine ##
##################
    
    root = base.ls(bodyPrefix + "Root")
    
    allSpines = base.ls(bodyPrefix + "Spine_*", type="locator")
    spine = base.listRelatives(*allSpines, p = True, f = True)
    
    rootPos = base.xform(root, q = True, t = True, ws = True)
    rootJoint = base.joint(radius = jointRadius, p = rootPos, name = jointPrefix + "Root")
    
    base.parent(rootJoint, w = True, a = True)
    base.parent(rootJoint, "RIG", a = True)
    
    for i, s in enumerate(spine):
        pos = base.xform(s, q = True, t = True, ws = True)
        j = base.joint(radius = jointRadius, p = pos, name = jointPrefix + "Spine_" + str(i))
        
    head = base.ls(bodyPrefix + "Head")
    headPos = base.xform(head, q = True, t = True, ws = True)
    headJoint = base.joint(radius = jointRadius, p = headPos, name = jointPrefix + "Head")
        
    createArmJoints(spineAmount, bodyPrefix, fingerPrefix, jointPrefix, "L")
    createArmJoints(spineAmount, bodyPrefix, fingerPrefix, jointPrefix, "R")
    
    createLegs(bodyPrefix, jointPrefix, "L")
    createLegs(bodyPrefix, jointPrefix, "R")
    
    setJointOrientation(jointPrefix)
    
    createVolume(jointPrefix)    

#################
## Create Arms ##
#################
    
def createArmJoints(amount, bodyPrefix, fingerPrefix, jointPrefix, side):
    base.select(deselect = True)
    base.select(jointPrefix + "Spine_" + str(amount - 2))
    
    Clavicle = base.joint(radius = jointRadius, p = base.xform(base.ls(bodyPrefix + side + '_Clavicle'), q = True, t = True, ws = True), name = jointPrefix + side + "_Clavicle")
    
    UpperArmJoint = base.joint(radius = jointRadius, p = base.xform(base.ls(bodyPrefix + side + '_UpperArm'), q = True, t = True, ws = True), name = jointPrefix + side + "_UpperArm")
    
    if(base.objExists(bodyPrefix + side + '_Elbow_2')):
        ElbowJoint = base.joint(radius = jointRadius, p = base.xform(base.ls(bodyPrefix + side + "_Elbow_1"), q = True, t = True, ws = True), name = jointPrefix + side + "_Elbow_1")   
        ElbowJoint = base.joint(radius = jointRadius, p = base.xform(base.ls(bodyPrefix + side + "_Elbow_2"), q = True, t = True, ws = True), name = jointPrefix + side + "_Elbow_2")   
    else:    
        ElbowJoint = base.joint(radius = jointRadius, p = base.xform(base.ls(bodyPrefix + side + "_Elbow"), q = True, t = True, ws = True), name = jointPrefix + side + "_Elbow")
    
    if (base.objExists(bodyPrefix + side + '_ArmTwist_*')):
        armTwists = base.ls(bodyPrefix + side + '_ArmTwist_*', type = 'transform')

        for i, a in enumerate(armTwists):
            twistJoint = base.joint(radius = jointRadius/2, p = base.xform(a, q = True, t = True, ws = True), name = jointPrefix + side + "_ArmTwist_"+str(i))
    else:
        print ("..")
        
    WristJoint = base.joint(radius = jointRadius, p = base.xform(base.ls(bodyPrefix + side + "_Wrist"), q = True, t = True, ws = True), name = jointPrefix + side + "_Wrist")
    
    createHandJoints(jointPrefix, fingerPrefix, side)
    
def createHandJoints(jointPrefix, fingerPrefix, side):
    
    fingers = ["middle", "thumb", "index", "ring", "pinky"]
    for i in range(0, len(fingers)):
        base.select(deselect = True)
        base.select(jointPrefix + side + "_Wrist")
        for j in range(1,5):
            finger = base.ls(fingerPrefix + side + "_" + fingers[i] + "_" + str(j))
            fingerJoint = base.joint(radius = jointRadius, p = base.xform(finger, q = True, t = True, ws = True), name = jointPrefix + side + "_" + fingers[i] + "_" + str(j))
    

#################
## Create Legs ##
#################

def createLegs(bodyPrefix, jointPrefix, side):
    base.select(deselect = True)
    base.select(jointPrefix + "Root")
    
    upperLegJoint = base.joint(radius = jointRadius, p = base.xform(base.ls(bodyPrefix + side + '_UpperLeg', type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + side + "_UpperLeg")
    KneeJoint = base.joint(radius = jointRadius, p = base.xform(base.ls(bodyPrefix + side + '_LowerLeg'), q = True, t = True, ws = True), name = jointPrefix + side + '_LowerLeg')   
    FootJoint = base.joint(radius = jointRadius, p = base.xform(base.ls(bodyPrefix + side + '_Foot') , q = True, t = True, ws = True), name = jointPrefix + side + '_Foot')     
    #FootBallJoint = base.joint(radius = jointRadius, p = base.xform(base.ls(bodyPrefix + side + '_FootBall') , q = True, t = True, ws = True), name = jointPrefix + side + '_FootBall') 
    ToeJoint = base.joint(radius = jointRadius, p = base.xform(base.ls(bodyPrefix + side + '_Toes'), q = True, t = True, ws = True), name = jointPrefix + side + '_Toes')

###################
## Create Volume ##
###################

def createVolume(jointPrefix):
    base.select(deselect = True)
    base.select("Rig_Spine_0")
    leftjoint1 = base.joint(radius = jointRadius, p = base.xform(base.ls('Loc3_Vol_L_0', type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + "Vol_L_1")
    base.select("Rig_Spine_0")
    rightjoint1 = base.joint(radius = jointRadius, p = base.xform(base.ls("Loc3_Vol_R_0",type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + 'Vol_R_1')
    base.select("Rig_Spine_0")
    frontjoint1 = base.joint(radius = jointRadius, p = base.xform(base.ls("Loc3_Vol_F_0",type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + 'Vol_F_1')
    base.select("Rig_Spine_0")
    backjoint1 = base.joint(radius = jointRadius, p = base.xform(base.ls("Loc3_Vol_B_0",type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + 'Vol_B_1')
    
    base.select("Rig_Spine_1")
    leftjoint2 = base.joint(radius = jointRadius, p = base.xform(base.ls("Loc3_Vol_L_1",type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + 'Vol_L_2')
    base.select("Rig_Spine_1")
    rightjoint2 = base.joint(radius = jointRadius, p = base.xform(base.ls("Loc3_Vol_R_1",type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + 'Vol_R_2')
    base.select("Rig_Spine_1")
    frontjoint2 = base.joint(radius = jointRadius, p = base.xform(base.ls("Loc3_Vol_F_1",type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + 'Vol_F_2')
    base.select("Rig_Spine_1")
    backjoint2 = base.joint(radius = jointRadius, p = base.xform(base.ls("Loc3_Vol_B_1",type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + 'Vol_B_2')
    
    base.select("Rig_Spine_2")
    leftjoint3 = base.joint(radius = jointRadius, p = base.xform(base.ls("Loc3_Vol_L_2",type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + 'Vol_L_3')
    base.select("Rig_Spine_2")
    rightjoint3 = base.joint(radius = jointRadius, p = base.xform(base.ls("Loc3_Vol_R_2",type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + 'Vol_R_3')
    base.select("Rig_Spine_2")
    frontjoint3 = base.joint(radius = jointRadius, p = base.xform(base.ls("Loc3_Vol_F_2",type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + 'Vol_F_3')
    base.select("Rig_Spine_2")
    backjoint3 = base.joint(radius = jointRadius, p = base.xform(base.ls("Loc3_Vol_B_2",type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + 'Vol_B_3')
    
    base.select("Rig_Spine_3")
    frontjoint4 = base.joint(radius = jointRadius, p = base.xform(base.ls("Loc3_Vol_F_3",type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + 'Vol_F_4')
    base.select("Rig_Spine_3")
    backjoint4 = base.joint(radius = jointRadius, p = base.xform(base.ls("Loc3_Vol_B_3",type = 'transform'), q = True, t = True, ws = True), name = jointPrefix + 'Vol_B_4')                 
                      
###################
## Orient Joints ##
###################
    
def setJointOrientation(jointPrefix):
    base.select(jointPrefix + 'Root')
    base.joint(edit = True, children = True, orientJoint = 'xyz', secondaryAxisOrient = 'xup' )    
    
    