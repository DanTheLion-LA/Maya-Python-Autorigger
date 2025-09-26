import maya.cmds as base
import maya.mel as mel

def RetargetToXsens(doubleElbow):
    
    ####################################
    ## Import the xsens skeleton file ##
    ####################################
    
    #mel.eval("FBXResetImport")
    #base.file("S:/2 - In Progress/627 3Dpicnic/001 Andre the Giant/05_3D/4 - MVN/FBX_export/Picnic-015.fbx",i=True,type='FBX',namespace="namespace",preserveReferences=True,prompt=False,force=True)  
    base.file('C:/Users/HNK/Desktop/Daan_Maya/XSensSkeleton3.ma', i=True, force=True) 
    
    jointPrefix = "Rig_"
    MaintainOffset = True
    
    ###############################################################################################
    ## gather all the joints and set their rotations to correct world values for the retargeting ##
    ###############################################################################################
    
    clavicleL = base.ls(jointPrefix + "L" + "_Clavicle")
    base.xform(clavicleL, ws=True, ro= (90,0,0))
    
    upperArmL = base.ls(jointPrefix + "L" + "_UpperArm")
    base.xform(upperArmL, ws=True, ro= (0,0,0))
    
    elbowL = base.ls(jointPrefix + "L" + "_Elbow")
    base.xform(elbowL, ws=True, ro= (0,0,0))
    
    wristL = base.ls(jointPrefix + "L" + "_Wrist")
    base.xform(wristL, ws=True, ro= (0,0,0))
    
    clavicleR = base.ls(jointPrefix + "R" + "_Clavicle")
    base.xform(clavicleR, ws=True, ro= (-90,0,180))
    
    upperArmR = base.ls(jointPrefix + "R" + "_UpperArm")
    base.xform(upperArmR, ws=True, ro= (0,0,180))
    
    elbowR = base.ls(jointPrefix + "R" + "_Elbow")
    base.xform(elbowR, ws=True, ro= (0,0,180))
    
    wristR = base.ls(jointPrefix + "R" + "_Wrist")
    base.xform(wristR, ws=True, ro= (0,0,180))
    
    upperLegs = base.ls(jointPrefix + "*" + "_UpperLeg")
    base.xform(upperLegs, ws=True, ro= (0,0,-90))
    
    lowerLegs = base.ls(jointPrefix + "*" + "_lowerLeg")
    base.xform(lowerLegs, ws=True, ro= (0,0,-90))
    
    fingers = ["middle", "thumb", "index", "ring", "pinky"]
    for i in range(0, len(fingers)):
        for j in range(1,5):
            fingerL = base.ls(jointPrefix + "L" + "_" + fingers[i] + "_" + str(j))
            base.xform(fingerL, ws=True, ro= (0,0,0))
            fingerR = base.ls(jointPrefix + "R" + "_" + fingers[i] + "_" + str(j))
            base.xform(fingerR, ws=True, ro= (0,0,180))

    ################################
    ## add the orient constraints ##
    ################################
    
    base.currentTime(0)
    
    root = base.ls(jointPrefix + "Root")
    rootX = base.ls("Hips")
    
    base.orientConstraint( rootX, root, mo = MaintainOffset)
    base.pointConstraint( rootX, root,  mo = True)
    
    base.orientConstraint(  "Spine", jointPrefix + "Spine_" + str(0), mo = MaintainOffset)
    base.orientConstraint(  "Spine1", jointPrefix + "Spine_" + str(1), mo = MaintainOffset)
    base.orientConstraint(  "Spine2", jointPrefix + "Spine_" + str(2), mo = MaintainOffset)
    base.orientConstraint(  "Spine3", jointPrefix + "Spine_" + str(3), mo = MaintainOffset)
    base.orientConstraint(  "Neck", jointPrefix + "Spine_" + str(4), mo = MaintainOffset)
    base.orientConstraint(  "Head", jointPrefix + "Head", mo = MaintainOffset)
    
    sides = ["L", "R"]
    for side in sides:
        if(side == "L"):
            prefixX = "Left"
        if(side == "R"):
            prefixX = "Right"
            
        base.orientConstraint(  prefixX + "Shoulder", jointPrefix + side + "_Clavicle", mo =  MaintainOffset)
        base.orientConstraint(  prefixX + "Arm", jointPrefix + side + "_UpperArm", mo =  MaintainOffset)
        if(doubleElbow):
            staticBone = base.joint(radius = 1, name = "secret bone")   
            base.hide(staticBone)
            base.parent(staticBone, "RIG")
            base.orientConstraint(  prefixX + "ForeArm", jointPrefix + side + "_Elbow_1", mo =  MaintainOffset, w = 0.5)
            base.orientConstraint(  staticBone, jointPrefix + side + "_Elbow_1", mo =  MaintainOffset, w = 0.5)
            base.orientConstraint(  prefixX + "ForeArm", jointPrefix + side + "_Elbow_2", mo =  MaintainOffset)
        else:
            base.orientConstraint(  prefixX + "ForeArm", jointPrefix + side + "_Elbow", mo =  MaintainOffset)
            
        
        base.orientConstraint(  prefixX + "Hand", jointPrefix + side + "_Wrist", mo =  MaintainOffset)
        
        base.orientConstraint(  prefixX + "UpLeg", jointPrefix + side + "_UpperLeg", mo =  MaintainOffset)
        base.orientConstraint(  prefixX + "Leg", jointPrefix + side + "_LowerLeg", mo =  MaintainOffset)
        base.orientConstraint(  prefixX + "Foot", jointPrefix + side + "_Foot", mo =  MaintainOffset)
        base.orientConstraint(  prefixX + "ToeBase", jointPrefix + side + "_Toes", mo =  MaintainOffset)
        
        fingers = ["index", "middle", "ring", "pinky", "thumb"]
        fingersX = ["HandIndex", "HandMiddle", "HandRing", "HandPinky", "HandThumb"]
        for i in range(0, len(fingers)):
            for j in range(1,4):
                base.orientConstraint(  prefixX + fingersX[i] + str(j), jointPrefix + side + "_" + fingers[i] + "_" + str(j), mo =  MaintainOffset)

    ########################
    ## Bake the animation ##
    ########################
    animSkeleton = base.ls("Hips")
    animAttributes = base.listAnimatable(animSkeleton)
    for attribute in animAttributes:
        numKeyframes = base.keyframe(attribute, query=True, keyframeCount=True)
        if(numKeyframes>0):
            print(numKeyframes)
            end = numKeyframes
            
    start = 1
    base.bakeResults( 'Rig_*', sm = True, t=(start,end))

        
    