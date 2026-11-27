import ROOT
import sys
import argparse
import os

def PruneBranches(theFileName,branchesToPrune):
    pruneFile = ROOT.TFile(theFileName,"READ")
    #theTree = pruneFile.mt_Selected

    #newFile = ROOT.TFile("Temporary.root","RECREATE")
    #newFileName = theFileName[:theFileName.index(".root")] + "_temporary.root"
    newFileName ="/nfs_scratch/parida/ReweightFilesTempStoreBranchRemoval/"+theFileName[:theFileName.index(".root")].split("/")[-1] + "_temporary.root"
    print ("Temporary File name = ",newFileName)
    newFile = ROOT.TFile(newFileName,"RECREATE")
    alreadyGrabbedItems = []
    for keyObj in pruneFile.GetListOfKeys():
        if keyObj.GetName() not in alreadyGrabbedItems:
            obj = pruneFile.Get(keyObj.GetName())
            newFile.cd()
            if type(obj) == type(ROOT.TTree()):
                for branch in branchesToPrune:
                    try:
                        obj.GetBranch(branch).SetStatus(0)
                    except:
                        print("Didn't find the branch: "+branch+" in: "+obj.GetName())
                obj = obj.CloneTree(-1,"fast")
            obj.Write()
            alreadyGrabbedItems.append(keyObj.GetName())
    newFile.Write()
    print ("Moving the file back to the original location")
    #os.system("mv "+newFileName+" "+theFileName)
    #os.system("hadoop fs -moveFromLocal -f "+newFileName+" "+theFileName[theFileName.index("/store"):])
    os.system("mv "+newFileName+" "+theFileName)
