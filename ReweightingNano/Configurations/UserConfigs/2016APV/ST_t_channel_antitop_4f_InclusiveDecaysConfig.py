
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2016APV


ST_t_channel_antitop_4f_InclusiveDecaysConfig = ReweightConfiguration()
ST_t_channel_antitop_4f_InclusiveDecaysConfig.name = 'ST_t-channel_antitop_4f_InclusiveDecays'
ST_t_channel_antitop_4f_InclusiveDecaysConfig.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2016APV_Samples.json'

with open(ST_t_channel_antitop_4f_InclusiveDecaysConfig.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[ST_t_channel_antitop_4f_InclusiveDecaysConfig.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2016APV_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[ST_t_channel_antitop_4f_InclusiveDecaysConfig.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

ST_t_channel_antitop_4f_InclusiveDecaysConfig.inputFile = jsonInfo[ST_t_channel_antitop_4f_InclusiveDecaysConfig.name]['file']

crossSectionWeight.XS = jsonInfo[ST_t_channel_antitop_4f_InclusiveDecaysConfig.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2016APV'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[ST_t_channel_antitop_4f_InclusiveDecaysConfig.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


ST_t_channel_antitop_4f_InclusiveDecaysConfig.listOfWeights = list
