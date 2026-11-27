
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2016APV


RadionTohhTohtatahbb_narrow_M_1400Config = ReweightConfiguration()
RadionTohhTohtatahbb_narrow_M_1400Config.name = 'RadionTohhTohtatahbb_narrow_M-1400'
RadionTohhTohtatahbb_narrow_M_1400Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2016APV_Samples.json'

with open(RadionTohhTohtatahbb_narrow_M_1400Config.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[RadionTohhTohtatahbb_narrow_M_1400Config.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2016APV_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[RadionTohhTohtatahbb_narrow_M_1400Config.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

RadionTohhTohtatahbb_narrow_M_1400Config.inputFile = jsonInfo[RadionTohhTohtatahbb_narrow_M_1400Config.name]['file']

crossSectionWeight.XS = jsonInfo[RadionTohhTohtatahbb_narrow_M_1400Config.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2016APV'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[RadionTohhTohtatahbb_narrow_M_1400Config.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


RadionTohhTohtatahbb_narrow_M_1400Config.listOfWeights = list
