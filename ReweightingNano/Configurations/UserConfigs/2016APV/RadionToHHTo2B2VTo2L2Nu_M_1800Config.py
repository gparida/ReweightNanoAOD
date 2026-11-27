
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2016APV


RadionToHHTo2B2VTo2L2Nu_M_1800Config = ReweightConfiguration()
RadionToHHTo2B2VTo2L2Nu_M_1800Config.name = 'RadionToHHTo2B2VTo2L2Nu_M-1800'
RadionToHHTo2B2VTo2L2Nu_M_1800Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2016APV_Samples.json'

with open(RadionToHHTo2B2VTo2L2Nu_M_1800Config.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[RadionToHHTo2B2VTo2L2Nu_M_1800Config.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2016APV_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[RadionToHHTo2B2VTo2L2Nu_M_1800Config.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

RadionToHHTo2B2VTo2L2Nu_M_1800Config.inputFile = jsonInfo[RadionToHHTo2B2VTo2L2Nu_M_1800Config.name]['file']

crossSectionWeight.XS = jsonInfo[RadionToHHTo2B2VTo2L2Nu_M_1800Config.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2016APV'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[RadionToHHTo2B2VTo2L2Nu_M_1800Config.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


RadionToHHTo2B2VTo2L2Nu_M_1800Config.listOfWeights = list
