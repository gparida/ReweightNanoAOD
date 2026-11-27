
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2018


TTToSemiLeptonic_4Config = ReweightConfiguration()
TTToSemiLeptonic_4Config.name = 'TTToSemiLeptonic_4'
TTToSemiLeptonic_4Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2018_Samples.json'

with open(TTToSemiLeptonic_4Config.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[TTToSemiLeptonic_4Config.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2018_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[TTToSemiLeptonic_4Config.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

TTToSemiLeptonic_4Config.inputFile = jsonInfo[TTToSemiLeptonic_4Config.name]['file']

crossSectionWeight.XS = jsonInfo[TTToSemiLeptonic_4Config.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2018'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[TTToSemiLeptonic_4Config.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


TTToSemiLeptonic_4Config.listOfWeights = list
