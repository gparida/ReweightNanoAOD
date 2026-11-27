
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2017


MET_Run2017F_3Config = ReweightConfiguration()
MET_Run2017F_3Config.name = 'MET_Run2017F_3'
MET_Run2017F_3Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2017_Samples.json'

with open(MET_Run2017F_3Config.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[MET_Run2017F_3Config.name]['file'])
totalNumberOfEvents = theFile.cutflow.GetBinContent(1)
theFile.Close()

MET_Run2017F_3Config.inputFile = jsonInfo[MET_Run2017F_3Config.name]['file']


crossSectionWeight.XS = jsonInfo[MET_Run2017F_3Config.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2017'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[MET_Run2017F_3Config.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


MET_Run2017F_3Config.listOfWeights = []
