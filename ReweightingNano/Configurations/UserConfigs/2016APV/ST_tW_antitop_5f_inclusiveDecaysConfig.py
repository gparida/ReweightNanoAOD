
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2016APV


ST_tW_antitop_5f_inclusiveDecaysConfig = ReweightConfiguration()
ST_tW_antitop_5f_inclusiveDecaysConfig.name = 'ST_tW_antitop_5f_inclusiveDecays'
ST_tW_antitop_5f_inclusiveDecaysConfig.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2016APV_Samples.json'

with open(ST_tW_antitop_5f_inclusiveDecaysConfig.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[ST_tW_antitop_5f_inclusiveDecaysConfig.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2016APV_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[ST_tW_antitop_5f_inclusiveDecaysConfig.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

ST_tW_antitop_5f_inclusiveDecaysConfig.inputFile = jsonInfo[ST_tW_antitop_5f_inclusiveDecaysConfig.name]['file']

crossSectionWeight.XS = jsonInfo[ST_tW_antitop_5f_inclusiveDecaysConfig.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2016APV'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[ST_tW_antitop_5f_inclusiveDecaysConfig.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


ST_tW_antitop_5f_inclusiveDecaysConfig.listOfWeights = list
