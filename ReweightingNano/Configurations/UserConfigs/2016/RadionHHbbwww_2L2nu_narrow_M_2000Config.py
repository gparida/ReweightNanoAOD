
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2016


RadionHHbbwww_2L2nu_narrow_M_2000Config = ReweightConfiguration()
RadionHHbbwww_2L2nu_narrow_M_2000Config.name = 'RadionHHbbwww_2L2nu_narrow_M-2000'
RadionHHbbwww_2L2nu_narrow_M_2000Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2016_Samples.json'

with open(RadionHHbbwww_2L2nu_narrow_M_2000Config.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[RadionHHbbwww_2L2nu_narrow_M_2000Config.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2016_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[RadionHHbbwww_2L2nu_narrow_M_2000Config.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

RadionHHbbwww_2L2nu_narrow_M_2000Config.inputFile = jsonInfo[RadionHHbbwww_2L2nu_narrow_M_2000Config.name]['file']

crossSectionWeight.XS = jsonInfo[RadionHHbbwww_2L2nu_narrow_M_2000Config.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2016'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[RadionHHbbwww_2L2nu_narrow_M_2000Config.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


RadionHHbbwww_2L2nu_narrow_M_2000Config.listOfWeights = list
