import maya.cmds as base
import json
import os
import importlib

import RayCastV4 as RC

importlib.reload(RC)

def createBodyLocators(spineValue, _doubleElbow, _bodyPrefix, _maxX, _maxY, _jsonFilePath):
    
    global spineCount
    global doubleElbow
    global bodyPrefix
    global maxX
    global maxY
    
    global data
    
        
    spineCount = spineValue
    doubleElbow = _doubleElbow
    bodyPrefix= _bodyPrefix
    maxX = _maxX
    maxY = _maxY
        
    if base.objExists("Loc_Group"):
        print("Locators already exist")
    else:
        base.group(em = True, name="Loc_Group")
    
    # cameraName = base.camera()
    # cameraShape = cameraName[1]
    # base.camera(cameraShape, e = True, o = True, ow=maxY*4, dfg=True, p= [0,maxY*0.5,50], rot = [0,0,0])
    # base.lookThru(cameraShape)
    
    filename = _jsonFilePath + "/" + "jointPositions" + ".json"
    print(filename)
    file = open(filename)
    data = json.load(file)
    print(data)
    
    createSpine()
    createArms(1,"L")
    createArms(-1, "R")
    createLegs(1, "L")
    createLegs(-1, "R")
            
####################
## Spine Function ##    
####################    
    
def createSpine():
    
    root = base.spaceLocator(n=bodyPrefix + "Root")
    base.scale(0.1,0.1,0.1, root)
    base.move(data["pelvis"]["x"],data["pelvis"]["y"],5, root)
    base.parent(root, "Loc_Group")
    print(data["pelvis"]["x"])
    
    neck = base.spaceLocator(n=bodyPrefix + "Spine_" + str(spineCount))
    base.scale(0.1,0.1,0.1, neck)
    base.move(data["neck"]["x"],data["neck"]["y"],5, neck)
    base.parent(neck, "Loc_Group")
    
    rootPos = base.xform(root, q = True, t = True, ws = True)
    neckPos = base.xform(neck, q = True, t = True, ws = True)
    
    vectorX =  rootPos[0] - neckPos[0]
    vectorY = rootPos[1] - neckPos[1]
    vectorZ = rootPos[2] - neckPos[2]
    
    for i in range(spineCount - 1):

        spineLoc = base.spaceLocator(n = bodyPrefix + "Spine_" + str((spineCount-1)-i))
        base.move(neckPos[0] + (vectorX / spineCount) + ((vectorX / spineCount) * i),
                  neckPos[1] + (vectorY / spineCount) + ((vectorY / spineCount) * i),
                  neckPos[2] + (vectorZ / spineCount) + ((vectorZ / spineCount) * i),
                  spineLoc)
        base.scale(0.05, 0.05, 0.05, spineLoc)
        base.parent(spineLoc, "Loc_Group")
    
    head = base.spaceLocator (n = bodyPrefix + "Head")
    base.scale(0.1,0.1,0.1, head)
    base.parent(head, "Loc_Group")
    base.move(data["head"]["x"],data["head"]["y"],5,head)
    
#######################
## Volume preservers ##
#######################

def createVolumeLocators(meshname):
    
    base.select(deselect = True)
    spine_0 = base.ls(bodyPrefix + "Spine_1")
    spine_1 = base.ls(bodyPrefix + "Spine_2")
    spine_2 = base.ls(bodyPrefix + "Spine_3")
    spine_3 = base.ls(bodyPrefix + "Spine_4")
    
    pos_0 = base.xform(spine_0, q = True, t = True, ws = True)
    pos_1 = base.xform(spine_1, q = True, t = True, ws = True)
    pos_2 = base.xform(spine_2, q = True, t = True, ws = True)
    pos_3 = base.xform(spine_3, q = True, t = True, ws = True)

    spines = [pos_0, pos_1, pos_2]
    
    for i, spine in enumerate(spines):
        Volume_loc_L = base.spaceLocator(n = "Vol_L_" + str(i))
        base.scale(0.1,0.1,0.1, Volume_loc_L)
        base.parent(Volume_loc_L, "Loc_Group")
        base.move(spine[0], spine[1], spine[2],Volume_loc_L)
        
        Volume_loc_R = base.spaceLocator(n = "Vol_R_" + str(i))
        base.scale(0.1,0.1,0.1, Volume_loc_R)
        base.parent(Volume_loc_R, "Loc_Group")
        base.move(spine[0], spine[1], spine[2],Volume_loc_R)
        
    spines = [pos_0, pos_1, pos_2, pos_3]
        
    for i, spine in enumerate(spines):
        Volume_loc_F = base.spaceLocator(n = "Vol_F_" + str(i))
        base.scale(0.1,0.1,0.1, Volume_loc_F)
        base.parent(Volume_loc_F, "Loc_Group")
        base.move(spine[0], spine[1], spine[2],Volume_loc_F)
        
        Volume_loc_B = base.spaceLocator(n = "Vol_B_" + str(i))
        base.scale(0.1,0.1,0.1, Volume_loc_B)
        base.parent(Volume_loc_B, "Loc_Group")
        base.move(spine[0], spine[1], spine[2],Volume_loc_B)

    
###################
## Arms Function ##
###################

def createArms(side, prefix):
    
    if base.objExists(prefix + "_Arm_GRP"):
        print ("haha no bitches?")
    else:
        Arm = base.group(em=True, name= prefix + "_Arm_GRP")
        base.parent(Arm, bodyPrefix + "Spine_" + str(spineCount-1))
        base.move(data["clavicle"+prefix]["x"],data["clavicle"+prefix]["y"],5, Arm)
        
        #clavicle
        clavicle = base.spaceLocator(n = bodyPrefix + prefix + "_Clavicle")
        base.scale(0.1,0.1,0.1, clavicle)
        base.parent(clavicle, prefix + "_Arm_GRP")
        base.move(data["clavicle"+prefix]["x"],data["clavicle"+prefix]["y"], 5, clavicle)
    
        #Upper Arm
        upperArm = base.spaceLocator (n = bodyPrefix + prefix + "_UpperArm")
        base.scale(0.1,0.1,0.1, upperArm)
        base.parent(upperArm, bodyPrefix + prefix + "_Clavicle")
        base.move(data["shoulder"+prefix]["x"],data["shoulder"+prefix]["y"], 5, upperArm)
        
        #Elbow
        if (doubleElbow == False):
            elbow = base.spaceLocator (n = bodyPrefix + prefix + "_Elbow")
            base.scale(0.1,0.1,0.1, elbow)
            base.parent(elbow, upperArm)
            base.move(data["elbow"+prefix]["x"],data["elbow"+prefix]["y"], 5, elbow)
        else:
            elbow = base.spaceLocator(n = bodyPrefix + prefix + "_Elbow_1")
            base.scale(0.1,0.1,0.1, elbow)
            base.parent(elbow, upperArm)        
            base.move(((data[5]["x"] + ((data["shoulder"+prefix]["x"]-data["elbow"+prefix]["x"])*0.1))), 
              ((data["elbow"+prefix]["y"] + ((data["shoulder"+prefix]["y"]-data["elbow"+prefix]["y"])*0.1))), 
              ((data["elbow"+prefix]["z"] + ((data["shoulder"+prefix]["z"]-data["elbow"+prefix]["z"])*0.1))), 
              elbow)
            
            elbow_2 = base.spaceLocator(n = bodyPrefix + prefix + "_Elbow_2")
            base.scale(0.1,0.1,0.1, elbow_2)
            base.parent(elbow_2, elbow)
            base.move(((data[5]["x"] + ((data["shoulder"+prefix]["x"]-data["elbow"+prefix]["x"])*-0.1))), 
              ((data["elbow"+prefix]["y"] + ((data["shoulder"+prefix]["y"]-data["elbow"+prefix]["y"])*-0.1))), 
              ((data["elbow"+prefix]["z"] + ((data["shoulder"+prefix]["z"]-data["elbow"+prefix]["z"])*-0.1))), 
              elbow_2)
            
                    
        #Wrist
        wrist = base.spaceLocator (n = bodyPrefix + prefix + "_Wrist")
        base.scale(0.1,0.1,0.1, wrist)
        base.parent(wrist, elbow)
        base.move(data["wrist"+prefix]["x"],data["wrist"+prefix]["y"], 5, wrist)
            
###################
## Legs Function ##
###################
           
def createLegs(side, prefix):
    if base.objExists(prefix + "_Leg_GRP"):
        print ("haha no left Legs?")
    else:
        upperlegGRP = base.group(em=True, name=prefix + "_Leg_GRP")
        base.parent(upperlegGRP, bodyPrefix + "Root")
        base.move(data["leg"+prefix]["x"],data["leg"+prefix]["y"], 5, upperlegGRP)
        
    #Upper Leg
    upperLeg = base.spaceLocator(n = bodyPrefix + prefix + "_UpperLeg")
    base.scale(0.1,0.1,0.1, upperLeg)
    base.move(data["leg"+prefix]["x"],data["leg"+prefix]["y"], 5, upperLeg)
    base.parent(upperLeg, prefix + "_Leg_GRP")
    
    ## lower leg
    lowerLeg = base.spaceLocator(n = bodyPrefix + prefix + "_LowerLeg")
    base.scale(0.1,0.1,0.1, lowerLeg)
    base.move(data["knee"+prefix]["x"],data["knee"+prefix]["y"], 5, lowerLeg)
    base.parent(lowerLeg, bodyPrefix + prefix + "_UpperLeg")
    
    ## foot
    foot = base.spaceLocator(n = bodyPrefix + prefix + "_Foot")
    base.scale(0.1, 0.1, 0.1, foot)
    base.move(data["foot"+prefix]["x"],data["foot"+prefix]["y"], 5, foot)
    base.parent(foot, bodyPrefix + prefix + "_LowerLeg")
    
    ## toes
    toes = base.spaceLocator(n= bodyPrefix + prefix + "_Toes")
    base.scale(0.1, 0.1, 0.1, toes)
    base.move(data["foot"+prefix]["x"],data["foot"+prefix]["y"]*0.2, 5, toes)
    base.parent(toes, bodyPrefix + prefix + "_LowerLeg")
    

###############
## Arm Twist ##
###############
    
def forearmTwist(amount, prefix):
    base.select(deselect = True)
    
    if(base.objExists(bodyPrefix + prefix + "_Elbow_1")):
        elbowPos = base.xform(base.ls(bodyPrefix + prefix + "_Elbow_2"), q = True, t = True, ws = True)
    else:
        elbowPos = base.xform(base.ls(bodyPrefix + prefix +"_Elbow"), q = True, t = True, ws = True)
    
    wristPos = base.xform(base.ls(bodyPrefix + prefix + "_Wrist"), q = True, t = True, ws = True)
    
    vectorY = wristPos[1] - elbowPos[1]
    vectorX =  wristPos[0] - elbowPos[0]
    vectorZ = wristPos[2] - elbowPos[2]
    
    for i in range(amount - 1):

        twistLoc = base.spaceLocator(n = bodyPrefix + prefix + "_ArmTwist_" + str(i))
        base.move(elbowPos[0] + (vectorX / amount) + ((vectorX / amount) * i),
                  elbowPos[1] + (vectorY / amount) + ((vectorY / amount) * i),
                  elbowPos[2] + (vectorZ / amount) + ((vectorZ / amount) * i),
                  twistLoc)
        base.scale(0.05, 0.05, 0.05, twistLoc)
        base.parent(twistLoc, prefix + "_Arm_GRP")
    
    
    

