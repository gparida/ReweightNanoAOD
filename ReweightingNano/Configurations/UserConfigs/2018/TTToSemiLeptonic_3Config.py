
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2018


TTToSemiLeptonic_3Config = ReweightConfiguration()
TTToSemiLeptonic_3Config.name = 'TTToSemiLeptonic_3'
TTToSemiLeptonic_3Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2018_Samples.json'

with open(TTToSemiLeptonic_3Config.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[TTToSemiLeptonic_3Config.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2018_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[TTToSemiLeptonic_3Config.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

TTToSemiLeptonic_3Config.inputFile = jsonInfo[TTToSemiLeptonic_3Config.name]['file']

crossSectionWeight.XS = jsonInfo[TTToSemiLeptonic_3Config.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2018'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[TTToSemiLeptonic_3Config.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


TTToSemiLeptonic_3Config.listOfWeights = list
