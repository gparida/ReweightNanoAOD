
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2016APV


QCD_HT1000to1500Config = ReweightConfiguration()
QCD_HT1000to1500Config.name = 'QCD_HT1000to1500'
QCD_HT1000to1500Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2016APV_Samples.json'

with open(QCD_HT1000to1500Config.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[QCD_HT1000to1500Config.name]['file'])


#load the Sum of Gen Weights JSON
with open(os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/SumOfGenWeights/2016APV_weight.json','r') as wtjson:
    wtInfo = json.load(wtjson)
totalNumberOfEvents = wtInfo[QCD_HT1000to1500Config.name]
print("Sum of Gen Weight used in scaling = ",totalNumberOfEvents)

theFile.Close()

QCD_HT1000to1500Config.inputFile = jsonInfo[QCD_HT1000to1500Config.name]['file']

crossSectionWeight.XS = jsonInfo[QCD_HT1000to1500Config.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2016APV'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[QCD_HT1000to1500Config.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


QCD_HT1000to1500Config.listOfWeights = list
