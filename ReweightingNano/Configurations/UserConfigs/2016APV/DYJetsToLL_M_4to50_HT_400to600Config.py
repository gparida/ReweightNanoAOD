
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2016APV


DYJetsToLL_M_4to50_HT_400to600Config = ReweightConfiguration()
DYJetsToLL_M_4to50_HT_400to600Config.name = 'DYJetsToLL_M-4to50_HT-400to600'
DYJetsToLL_M_4to50_HT_400to600Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2016APV_Samples.json'

with open(DYJetsToLL_M_4to50_HT_400to600Config.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[DYJetsToLL_M_4to50_HT_400to600Config.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2016APV_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[DYJetsToLL_M_4to50_HT_400to600Config.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

DYJetsToLL_M_4to50_HT_400to600Config.inputFile = jsonInfo[DYJetsToLL_M_4to50_HT_400to600Config.name]['file']

crossSectionWeight.XS = jsonInfo[DYJetsToLL_M_4to50_HT_400to600Config.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2016APV'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[DYJetsToLL_M_4to50_HT_400to600Config.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


DYJetsToLL_M_4to50_HT_400to600Config.listOfWeights = list
