
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2016APV


WJetsToLNu_HT_800To1200Config = ReweightConfiguration()
WJetsToLNu_HT_800To1200Config.name = 'WJetsToLNu_HT-800To1200'
WJetsToLNu_HT_800To1200Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2016APV_Samples.json'

with open(WJetsToLNu_HT_800To1200Config.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[WJetsToLNu_HT_800To1200Config.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2016APV_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[WJetsToLNu_HT_800To1200Config.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

WJetsToLNu_HT_800To1200Config.inputFile = jsonInfo[WJetsToLNu_HT_800To1200Config.name]['file']

crossSectionWeight.XS = jsonInfo[WJetsToLNu_HT_800To1200Config.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2016APV'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[WJetsToLNu_HT_800To1200Config.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


WJetsToLNu_HT_800To1200Config.listOfWeights = list
