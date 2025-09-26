import importlib
import maya.cmds as base
import json

def BindSkin(mesh, _jsonFilePath):
    # Json File
    filename = _jsonFilePath + "/" + "jointPositions" + ".json"
    print(filename)
    file = open(filename)
    data = json.load(file) 
    
    base.skinCluster(mesh, "Rig_Root", bm = 3, sm = 1, dr = 0.01, name = "MeshCluster", mi = 4, omi=True)
    base.geomBind('MeshCluster', bm = 3, gvp = [data["SkinBindQuality"], 1], mi=4)   
    
    #base.bindSkin(mesh, "Rig_Root")
    
    # if (base.objExists("RIG_LAYER")):
    #     _rig = base.select("RIG") 
    #     base.editDisplayLayerMembers("RIG_LAYER", "RIG")
    # else:   
    #     _rig = base.select("RIG") 
    #     base.createDisplayLayer(nr = True, name = "RIG_LAYER")        