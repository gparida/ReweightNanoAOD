
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2016APV


WZTo1L1Nu2Q_4fConfig = ReweightConfiguration()
WZTo1L1Nu2Q_4fConfig.name = 'WZTo1L1Nu2Q_4f'
WZTo1L1Nu2Q_4fConfig.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2016APV_Samples.json'

with open(WZTo1L1Nu2Q_4fConfig.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[WZTo1L1Nu2Q_4fConfig.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2016APV_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[WZTo1L1Nu2Q_4fConfig.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

WZTo1L1Nu2Q_4fConfig.inputFile = jsonInfo[WZTo1L1Nu2Q_4fConfig.name]['file']

crossSectionWeight.XS = jsonInfo[WZTo1L1Nu2Q_4fConfig.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2016APV'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[WZTo1L1Nu2Q_4fConfig.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


WZTo1L1Nu2Q_4fConfig.listOfWeights = list
