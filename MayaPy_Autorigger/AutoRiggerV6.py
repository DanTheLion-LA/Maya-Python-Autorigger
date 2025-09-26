import maya.cmds as base


maya_file_to_open = r"C:/Users/HNK/Desktop/Daan_Maya/CommandLineTest.ma"

opened_file = base.file(maya_file_to_open, open=True, force=True)

## Everything goes into the init function for non-standalone Maya ##

def init():
    
    #### standard library imports ####
    import sys
    import importlib
    import maya.cmds as base
    import os
    import maya.mel as mel
    import json
    import maya.api.OpenMaya as om

    #### Own Refactored Scripts Imports ####
    import BodyLocatorsV6 as loc
    import HandLocatorsV6 as hloc
    import RayCastV4 as raycast
    import JointsV4 as joints
    import ConstraintsV4 as constraints
    import RetargetToXsens as retarget

    #### Reload Scripts ####
    importlib.reload(loc)
    importlib.reload(hloc)
    importlib.reload(raycast)
    importlib.reload(joints)
    importlib.reload(constraints)
    importlib.reload(retarget)

    #### Load the maya plugin for importing and exporting fbx files ####
    base.loadPlugin('fbxmaya.mll')

    #### Ensure you always get the last appended string from the userSetup.py ####
    number = len(sys.path)-1

    #### Decipher the path string into folder and file ####
    importpath = str(sys.path[number])
    splitpath = importpath.rsplit("/",1)
    folderpath = splitpath[0]
    filepath = splitpath [1]
    filepathsplit = filepath.split(".")
    filename = filepathsplit[0]

    print("import path is " + importpath)
    print("folderpath is " + folderpath)
    print("filepath is " + filepath)
    print("filepathsplit is " + str(filepathsplit))
    print("filename is " + filename)

    #### Import the file ####
    mel.eval("FBXResetImport")
    base.file(importpath,i=True,type='FBX',namespace="namespace",preserveReferences=True,prompt=False,force=True)
    
    #### Basic setup ####
    base.currentUnit(linear = 'meter')
    base.grid(size = 12, spacing = 5, divisions = 5)
    
########################################################################################### 
###########################################################################################
    
    ## Get the JSON file data ##
    Jsonfilename = folderpath + "/" + "jointPositions" + ".json"
    file = open(Jsonfilename)
    data = json.load(file)
    
    ## Parameters ##
    spineCount = 5
    armTwistSlider = 4
    armTwist = 0
    doubleElbow = 0
    fingerCount = 5
    fingerSegmentCount = 3
    repeat = 5
    
    ## Prefixes ##
    bodyprefix = "Loc1_"
    fingerprefix = "Loc2_"
    
    ## Mesh Definition ##
    mesh = base.ls(tr=True, v=True)
    print("selected mesh is: " + str(mesh))
    meshBB=base.xform(mesh,q=True,bb=True,ws=True)
    maxX = meshBB[3]
    maxY = meshBB[4]
    maxZ = meshBB[5]
    
##########################
## Create Body Locators ## 
##########################
    
    loc.createBodyLocators(spineCount, doubleElbow, bodyprefix, maxX, maxY, folderpath)

    ## Apply Body Locators ##
        # Get all the body locators #
    locators = base.ls(bodyprefix + "*", ext = "transform")

        # Raycast every locator #
    for i in locators:
        pos = base.xform(i, q=True, matrix=True, ws=True)
        dir = (0,0,-1)
        raycast.Raycast(i, pos[12], pos[13], pos[14], dir, meshName=str(mesh[0]))            
    
        # Find the center between the Raycasts, Repeat 5 times for safety #
    for i in range(0,repeat):
        locators = base.ls(bodyprefix + "*", ext = "transform")
        for l in locators:
            raycast.findCenter(l)    

        # Apply the Arm Twist #
    if(armTwist):
        loc.forearmTwist(armTwistSlider, "L")
        loc.forearmTwist(armTwistSlider, "R")
        
        # Delete Raycast Locators #
    raycast.deleteRaycastLocators()
    
#####################

        # Create the Volume Preservers #
    loc.createVolumeLocators(meshname=str(mesh[0]))
    
    clavicleLPos = base.xform(base.ls(bodyprefix + "L" + "_Clavicle"), q = True, t = True, ws = True)
    clavicleRPos = base.xform(base.ls(bodyprefix + "R" + "_Clavicle"), q = True, t = True, ws = True)
    shoulderLPos = base.xform(base.ls(bodyprefix + "L" + "_UpperArm"), q = True, t = True, ws = True)
    shoulderRPos = base.xform(base.ls(bodyprefix + "R" + "_UpperArm"), q = True, t = True, ws = True)
    
    topDirL = (shoulderLPos[0]-clavicleLPos[0],
               shoulderLPos[1]-clavicleLPos[1],
               shoulderLPos[2]-clavicleLPos[2])
    
    topDirL = om.MVector(topDirL[0],topDirL[1],topDirL[2])
    topDirL = topDirL.normalize()
    
    topDirR = (shoulderRPos[0]-clavicleRPos[0],
               shoulderRPos[1]-clavicleRPos[1],
               shoulderRPos[2]-clavicleRPos[2])
    
    topDirR = om.MVector(topDirR[0],topDirR[1],topDirR[2])
    topDirR = topDirR.normalize()
    
    pelvisPos = base.xform(base.ls(bodyprefix + "Root"), q = True, t = True, ws = True)
    LegLPos = base.xform(base.ls(bodyprefix + "L" + "_UpperLeg"), q = True, t = True, ws = True)
    LegRPos = base.xform(base.ls(bodyprefix + "R" + "_UpperLeg"), q = True, t = True, ws = True)
    
    botDirL = (LegLPos[0]-pelvisPos[0],
               LegLPos[1]-pelvisPos[1],
               LegLPos[2]-pelvisPos[2])
    
    botDirL = om.MVector(botDirL[0],botDirL[1],botDirL[2])
    botDirL = botDirL.normalize()
    
    botDirR = (LegRPos[0]-pelvisPos[0],
               LegRPos[1]-pelvisPos[1],
               LegRPos[2]-pelvisPos[2])
    
    botDirR = om.MVector(botDirR[0],botDirR[1],botDirR[2])
    botDirR = botDirR.normalize()
    
    midDirL2 = (topDirL[0]+botDirL[0],
                topDirL[1]+botDirL[1],
                topDirL[2]+botDirL[2])
    
    midDirL1 = (topDirL[0]+midDirL2[0],
                topDirL[1]+midDirL2[1],
                topDirL[2]+midDirL2[2])
    
    midDirL3 = (botDirL[0]+midDirL2[0],
                botDirL[1]+midDirL2[1],
                botDirL[2]+midDirL2[2])
    
    midDirR2 = (topDirR[0]+botDirR[0],
                topDirR[1]+botDirR[1],
                topDirR[2]+botDirR[2])
    
    midDirR1 = (topDirR[0]+midDirR2[0],
                topDirR[1]+midDirR2[1],
                topDirR[2]+midDirR2[2])
    
    midDirR3 = (botDirR[0]+midDirR2[0],
                botDirR[1]+midDirR2[1],
                botDirR[2]+midDirR2[2])
    
    leftDirections = [midDirL1, midDirL2, midDirL3]
    rightDirections = [midDirR1,midDirR2, midDirR3]
    
    locatorsL = base.ls("Vol_L*", ext = "transform")

    for i, locator in enumerate(locatorsL):
        pos = base.xform(locator, q=True, matrix=True, ws=True)
        dir = leftDirections[i]
        raycast.VolumeRaycast(locator, pos[12], pos[13], pos[14], dir, meshName=str(mesh[0]))
        
    locatorsR = base.ls("Vol_R*", ext = "transform")

    for i, locator in enumerate(locatorsR):
        pos = base.xform(locator, q=True, matrix=True, ws=True)
        dir = rightDirections[i]
        raycast.VolumeRaycast(locator, pos[12], pos[13], pos[14], dir, meshName=str(mesh[0]))    
        
    locatorsF = base.ls("Vol_F*", ext = "transform")

    for i, locator in enumerate(locatorsF):
        pos = base.xform(locator, q=True, matrix=True, ws=True)
        dir = (0,0,-1)
        raycast.VolumeRaycast(locator, pos[12], pos[13], pos[14], dir, meshName=str(mesh[0]))    
        
    locatorsB = base.ls("Vol_B*", ext = "transform")

    for i, locator in enumerate(locatorsB):
        pos = base.xform(locator, q=True, matrix=True, ws=True)
        dir = (0,0,1)
        raycast.VolumeRaycast(locator, pos[12], pos[13], pos[14], dir, meshName=str(mesh[0]))    
        
    

############################
## Create Finger Locators ##
############################
    
    hloc.createFingerLocators(fingerCount, fingerSegmentCount, fingerprefix, bodyprefix, maxX, maxY, folderpath)
    
    ## Apply Finger Locators ##
    
        # Get all left finger locators #
    locators = base.ls(fingerprefix + "L*", ext = "transform")
    
        # Raycast every locator #
    for i in locators:
            pos = base.xform(i, q=True, matrix=True, ws=True)
            dir = (data["handCamDirL"]["x"],data["handCamDirL"]["y"], data["handCamDirL"]["z"])
            raycast.FingerRaycast(i, pos[12], pos[13], pos[14], dir, meshName=str(mesh[0]))      

    locators = base.ls(fingerprefix + "R*", ext = "transform")
    if("handCamDirR" in data):
        for i in locators:
            pos = base.xform(i, q=True, matrix=True, ws=True)
            dir = (data["handCamDirR"]["x"],data["handCamDirR"]["y"], data["handCamDirR"]["z"])
            raycast.FingerRaycast(i, pos[12], pos[13], pos[14], dir, meshName=str(mesh[0]))    
    else:
        for i in locators:
            pos = base.xform(i, q=True, matrix=True, ws=True)
            dir = (data["handCamDirL"]["x"]*-1,data["handCamDirL"]["y"], data["handCamDirL"]["z"])
            raycast.FingerRaycast(i, pos[12], pos[13], pos[14], dir, meshName=str(mesh[0]))      
            
        # Find the center between the Raycasts #
    for i in range(0,repeat):
        locators = base.ls(fingerprefix + "*", ext = "transform")
        for l in locators:
            raycast.findCenter(l)   
            
    raycast.deleteRaycastLocators()    
    
###################
## Create Joints ##
###################
    
    joints.createJoints(bodyprefix, fingerprefix, spineCount, maxY)
    
###############
## Bind Skin ##
###############

    constraints.BindSkin(str(mesh[0]),folderpath)
    
###########################
## Retarget to test file ##
###########################
    
    retarget.RetargetToXsens(doubleElbow)
    base.delete(base.ls("Loc*"))
    base.delete(base.ls("Reference"))
    
#####################
## Export the file ##
#####################
    
    exportpath = folderpath + "/" + filename + "_export" + ".fbx"
    mel.eval("FBXResetExport")
    base.file(exportpath, force=True, options="v=0;", pr=True, ea=True, con=True, typ="FBX Export")

####################################
## Save the Maya file for Preview ##
####################################
    
    base.file(rename="C:/Users/HNK/Desktop/Daan_Maya/ComLineTest2.ma")
    base.file(save = True, type = "mayaAscii")
    
    base.quit(abort = True, exitCode = 1)
    print("aborted")

init()