
import ROOT
import os
import json
from .weightList import *

from Configurations.ConfigDefinition import ReweightConfiguration
from Configurations.Weights.CrossSectionWeightingModule.CrossSectionWeight import crossSectionWeight as crossSectionWeight
#from Configurations.Weights.pileupWeightingModule.pileupWeight import pileupWeight_2017


Run2017C_2Config = ReweightConfiguration()
Run2017C_2Config.name = 'Run2017C_2'
#QCD_Pt_15to30Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/bbtautauAnalysisScripts/analysisCore/config/samples/2017_Samples.json'
Run2017C_2Config.jsonSampleFile = os.environ['CMSSW_BASE']+'/src/ReweightNanoAOD/MetaData/2017_Samples.json'

with open(Run2017C_2Config.jsonSampleFile,'r') as jsonFile:
    jsonInfo = json.load(jsonFile)
theFile = ROOT.TFile(jsonInfo[Run2017C_2Config.name]['file'])
totalNumberOfEvents = theFile.cutflow.GetBinContent(1)
theFile.Close()

Run2017C_2Config.inputFile = jsonInfo[Run2017C_2Config.name]['file']
#Run2017C_2Config.inputFile_tt = jsonInfo[Run2017C_2Config.name]['file_tt']
#Run2017C_2Config.inputFile_et = jsonInfo[Run2017C_2Config.name]['file_et']
#Run2017C_2Config.inputFile_mt = jsonInfo[Run2017C_2Config.name]['file_mt']


crossSectionWeight.XS = jsonInfo[Run2017C_2Config.name]['XS'] * 1e-12 #XS in pb
crossSectionWeight.timePeriod = '2017'
crossSectionWeight.totalNumberOfEvents = totalNumberOfEvents
try:
    crossSectionWeight.forcedGenWeight = jsonInfo[Run2017C_2Config.name]['forcedGenWeight']
except KeyError:
    crossSectionWeight.forcedGenWeight = None


Run2017C_2Config.listOfWeights = []
