
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2017


TTToSemiLeptonic_2Config = ReweightConfiguration()
TTToSemiLeptonic_2Config.name = 'TTToSemiLeptonic_2'
TTToSemiLeptonic_2Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2017_Samples.json'

with open(TTToSemiLeptonic_2Config.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[TTToSemiLeptonic_2Config.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2017_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[TTToSemiLeptonic_2Config.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

TTToSemiLeptonic_2Config.inputFile = jsonInfo[TTToSemiLeptonic_2Config.name]['file']

crossSectionWeight.XS = jsonInfo[TTToSemiLeptonic_2Config.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2017'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[TTToSemiLeptonic_2Config.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


TTToSemiLeptonic_2Config.listOfWeights = list
