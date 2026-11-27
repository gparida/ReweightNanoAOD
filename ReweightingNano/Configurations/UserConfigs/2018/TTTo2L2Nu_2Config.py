
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2018


TTTo2L2Nu_2Config = ReweightConfiguration()
TTTo2L2Nu_2Config.name = 'TTTo2L2Nu_2'
TTTo2L2Nu_2Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2018_Samples.json'

with open(TTTo2L2Nu_2Config.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[TTTo2L2Nu_2Config.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2018_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[TTTo2L2Nu_2Config.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

TTTo2L2Nu_2Config.inputFile = jsonInfo[TTTo2L2Nu_2Config.name]['file']

crossSectionWeight.XS = jsonInfo[TTTo2L2Nu_2Config.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2018'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[TTTo2L2Nu_2Config.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


TTTo2L2Nu_2Config.listOfWeights = list
