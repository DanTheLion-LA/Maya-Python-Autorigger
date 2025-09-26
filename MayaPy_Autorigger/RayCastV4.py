import maya.api.OpenMaya as om
import maya.cmds as base

def Raycast(name, xpos, ypos, zpos, dir, meshName):
    
    castings = [1,2]
    
    for mesh in base.ls(meshName):
        for cast in castings:
            if cast == 1:
                dir = om.MVector(dir[0], dir[1], dir[2])
                pos = om.MPoint(xpos,ypos,zpos)
            else:
                dir = om.MVector(dir[0]*-1,dir[1]*-1,dir[2]*-1)
                pos = om.MPoint(xpos,ypos,zpos)
                if dir[0] != 0:
                    pos[0] = pos[0]*-1
                if dir[1] != 0:
                    pos[1] = pos[1]*-1
                if dir[2] != 0:
                    pos[2] =pos[2]*-1 
            
            selectionList = om.MSelectionList()
            selectionList.add(mesh)
            dagPath = selectionList.getDagPath(0)
            fnMesh = om.MFnMesh(dagPath)
            intersection = fnMesh.closestIntersection(
                om.MFloatPoint(pos),
                om.MFloatVector(dir),
                om.MSpace.kWorld, 99999, False)
            if intersection:
                hitPoint, hitRayParam, hitFace, hitTriangle, hitBary1, hitBary2 = intersection
                x,y,z,_ = hitPoint
                z = z*0.01
                y = y*0.01
                x = x*0.01
                
                hitfront = base.spaceLocator(n = "Ray_" + str(name) + "_" + str(cast))
                
                base.move(x,y,z,hitfront)
                
def FingerRaycast(name, xpos, ypos, zpos, dir, meshName):
    for mesh in base.ls(meshName):
        
        dir = om.MVector(dir[0], dir[1], dir[2])
        pos = om.MPoint(xpos,ypos,zpos)
        
        selectionList = om.MSelectionList()
        selectionList.add(mesh)
        dagPath = selectionList.getDagPath(0)
        fnMesh = om.MFnMesh(dagPath)
        
        intersection = fnMesh.closestIntersection(
                    om.MFloatPoint(pos),
                    om.MFloatVector(dir),
                    om.MSpace.kWorld, 99999, False)
        
        if intersection:
            hitPoint, hitRayParam, hitFace, hitTriangle, hitBary1, hitBary2 = intersection
            x,y,z,_ = hitPoint
            
            z = z*0.01
            y = y*0.01
            x = x*0.01
            
            hitfront = base.spaceLocator(n = "Ray_" + str(name) + "_1")
            
            base.move(x,y,z,hitfront)
        
            pos2 = base.xform(hitfront, q=True, matrix=True, ws=True)
            
            second = om.MPoint(pos2[12]+(dir[0]*0.01), pos2[13]+(dir[1]*0.01), pos2[14]+(dir[2]*0.01))
        
            intersection = fnMesh.closestIntersection(
                    om.MFloatPoint(second),
                    om.MFloatVector(dir),
                    om.MSpace.kWorld, 99999, False)
        
            if intersection:
                hitPoint, hitRayParam, hitFace, hitTriangle, hitBary1, hitBary2 = intersection
                x,y,z,_ = hitPoint
                
                z = z*0.01
                y = y*0.01
                x = x*0.01
                
                hitback = base.spaceLocator(n = "Ray_" + str(name) + "_2")
                
                base.move(x,y,z,hitback)
        
def VolumeRaycast(name, xpos, ypos, zpos, dir, meshName):
    
    for mesh in base.ls(meshName):
        
        dir = om.MVector(dir[0], dir[1], dir[2])
        pos = om.MPoint(xpos,ypos,zpos)
        
        selectionList = om.MSelectionList()
        selectionList.add(mesh)
        dagPath = selectionList.getDagPath(0)
        fnMesh = om.MFnMesh(dagPath)
        
        intersection = fnMesh.closestIntersection(
                    om.MFloatPoint(pos),
                    om.MFloatVector(dir),
                    om.MSpace.kWorld, 99999, False)
        
        if intersection:
            hitPoint, hitRayParam, hitFace, hitTriangle, hitBary1, hitBary2 = intersection
            x,y,z,_ = hitPoint
            
            z = z*0.01
            y = y*0.01
            x = x*0.01
            
            hitfront = base.spaceLocator(n = "Loc3_" + str(name))
            
            base.move(x,y,z,hitfront)

def findCenter(name):
    frontLoc = base.ls("Ray_" + name + "_1")
    backLoc = base.ls("Ray_" + name + "_2")
    
    frontPos = base.xform(frontLoc, q=True, matrix=True, ws=True)
    backPos = base.xform(backLoc, q=True, matrix=True, ws=True)
    
    base.move(((frontPos[12] + ((backPos[12]-frontPos[12])*0.5))*0.01), 
              ((frontPos[13] + ((backPos[13]-frontPos[13])*0.5))*0.01), 
              ((frontPos[14] + ((backPos[14]-frontPos[14])*0.5))*0.01), 
              name)
    
def deleteRaycastLocators():
    base.delete(base.ls("Ray_*"))