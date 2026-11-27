
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2016APV


MET_Run2016B_ver1_HIPMConfig = ReweightConfiguration()
MET_Run2016B_ver1_HIPMConfig.name = 'MET_Run2016B-ver1_HIPM'
MET_Run2016B_ver1_HIPMConfig.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2016APV_Samples.json'

with open(MET_Run2016B_ver1_HIPMConfig.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[MET_Run2016B_ver1_HIPMConfig.name]['file'])
totalNumberOfEvents = theFile.cutflow.GetBinContent(1)
theFile.Close()

MET_Run2016B_ver1_HIPMConfig.inputFile = jsonInfo[MET_Run2016B_ver1_HIPMConfig.name]['file']


crossSectionWeight.XS = jsonInfo[MET_Run2016B_ver1_HIPMConfig.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2016APV'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[MET_Run2016B_ver1_HIPMConfig.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


MET_Run2016B_ver1_HIPMConfig.listOfWeights = []
