
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2016APV


GravitonToHHTo2B2VTo2L2Nu_M_1250Config = ReweightConfiguration()
GravitonToHHTo2B2VTo2L2Nu_M_1250Config.name = 'GravitonToHHTo2B2VTo2L2Nu_M-1250'
GravitonToHHTo2B2VTo2L2Nu_M_1250Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2016APV_Samples.json'

with open(GravitonToHHTo2B2VTo2L2Nu_M_1250Config.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[GravitonToHHTo2B2VTo2L2Nu_M_1250Config.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2016APV_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[GravitonToHHTo2B2VTo2L2Nu_M_1250Config.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

GravitonToHHTo2B2VTo2L2Nu_M_1250Config.inputFile = jsonInfo[GravitonToHHTo2B2VTo2L2Nu_M_1250Config.name]['file']

crossSectionWeight.XS = jsonInfo[GravitonToHHTo2B2VTo2L2Nu_M_1250Config.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2016APV'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[GravitonToHHTo2B2VTo2L2Nu_M_1250Config.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


GravitonToHHTo2B2VTo2L2Nu_M_1250Config.listOfWeights = list
