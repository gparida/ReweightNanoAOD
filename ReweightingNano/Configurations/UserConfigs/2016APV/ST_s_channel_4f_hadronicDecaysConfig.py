
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2016APV


ST_s_channel_4f_hadronicDecaysConfig = ReweightConfiguration()
ST_s_channel_4f_hadronicDecaysConfig.name = 'ST_s-channel_4f_hadronicDecays'
ST_s_channel_4f_hadronicDecaysConfig.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2016APV_Samples.json'

with open(ST_s_channel_4f_hadronicDecaysConfig.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[ST_s_channel_4f_hadronicDecaysConfig.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2016APV_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[ST_s_channel_4f_hadronicDecaysConfig.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

ST_s_channel_4f_hadronicDecaysConfig.inputFile = jsonInfo[ST_s_channel_4f_hadronicDecaysConfig.name]['file']

crossSectionWeight.XS = jsonInfo[ST_s_channel_4f_hadronicDecaysConfig.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2016APV'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[ST_s_channel_4f_hadronicDecaysConfig.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


ST_s_channel_4f_hadronicDecaysConfig.listOfWeights = list
