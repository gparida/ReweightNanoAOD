
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2018


MET_Run2018AConfig = ReweightConfiguration()
MET_Run2018AConfig.name = 'MET_Run2018A'
MET_Run2018AConfig.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2018_Samples.json'

with open(MET_Run2018AConfig.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[MET_Run2018AConfig.name]['file'])
totalNumberOfEvents = theFile.cutflow.GetBinContent(1)
theFile.Close()

MET_Run2018AConfig.inputFile = jsonInfo[MET_Run2018AConfig.name]['file']


crossSectionWeight.XS = jsonInfo[MET_Run2018AConfig.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2018'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[MET_Run2018AConfig.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


MET_Run2018AConfig.listOfWeights = []
