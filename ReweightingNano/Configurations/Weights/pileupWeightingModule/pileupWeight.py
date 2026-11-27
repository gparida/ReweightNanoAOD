import ROOT
import os 
from Configurations.Weights.WeightDefinition import Weight as Weight
from correctionlib import _core
#from Configurations.Weights import b2gWeightPath

b2gWeightPath = os.environ['CMSSW_BASE'] + '/src/jsonpog-integration/POG/LUM/'

def calculatePileupWeight(self, theTree):
    pileupWeighting = 1.0

    pileupWeighting = self.evaluator.evaluate(theTree.Pileup_nTrueInt,"nominal")
 
    self.value[0] = pileupWeighting

def calculatePileupWeight_Up(self, theTree, uncert):
    pileupWeighting_Up = 1.0

    pileupWeighting_Up = self.evaluator.evaluate(theTree.Pileup_nTrueInt,"up")

    self.uncertaintyVariationArrays[uncert][0] = pileupWeighting_Up

def calculatePileupWeight_Down(self, theTree, uncert):
    pileupWeighting_Down = 1.0

    pileupWeighting_Down = self.evaluator.evaluate(theTree.Pileup_nTrueInt,"down")

    self.uncertaintyVariationArrays[uncert][0] = pileupWeighting_Down




#########...YEAR 2016postUL...#########
pileupWeight_2016 = Weight()
pileupWeight_2016.timePeriod='2016'
pileupWeight_2016.name = 'pileupWeight'
pileupWeight_2016.jsonFile = b2gWeightPath+'2016postVFP_UL/puWeights.json.gz'
pileupWeight_2016.evaluator = _core.CorrectionSet.from_file(pileupWeight_2016.jsonFile)["Collisions16_UltraLegacy_goldenJSON"]
pileupWeight_2016.CalculateWeight = calculatePileupWeight
pileupWeight_2016.hasUpDownUncertainties = True
pileupWeight_2016.uncertaintyVariationList = [
    "pileupWeight_UP",
    "pileupWeight_DOWN"
    ]
pileupWeight_2016.InitUncertaintyVariations()
pileupWeight_2016.uncertaintyVariationFunctions = {
    "pileupWeight_UP":calculatePileupWeight_Up,
    "pileupWeight_DOWN":calculatePileupWeight_Down
}


#########...YEAR 2016APVUL...#########
pileupWeight_2016APV = Weight()
pileupWeight_2016APV.timePeriod='2016APV'
pileupWeight_2016APV.name = 'pileupWeight'
pileupWeight_2016APV.jsonFile = b2gWeightPath+'2016preVFP_UL/puWeights.json.gz'
pileupWeight_2016APV.evaluator = _core.CorrectionSet.from_file(pileupWeight_2016APV.jsonFile)["Collisions16_UltraLegacy_goldenJSON"]
pileupWeight_2016APV.CalculateWeight = calculatePileupWeight
pileupWeight_2016APV.hasUpDownUncertainties = True
pileupWeight_2016APV.uncertaintyVariationList = [
    "pileupWeight_UP",
    "pileupWeight_DOWN"
    ]
pileupWeight_2016APV.InitUncertaintyVariations()
pileupWeight_2016APV.uncertaintyVariationFunctions = {
    "pileupWeight_UP":calculatePileupWeight_Up,
    "pileupWeight_DOWN":calculatePileupWeight_Down
}


#########...YEAR 2017UL...#########
pileupWeight_2017 = Weight()
pileupWeight_2017.timePeriod='2017'
pileupWeight_2017.name = 'pileupWeight'
pileupWeight_2017.jsonFile = b2gWeightPath+'2017_UL/puWeights.json.gz'
pileupWeight_2017.evaluator = _core.CorrectionSet.from_file(pileupWeight_2017.jsonFile)["Collisions17_UltraLegacy_goldenJSON"]
pileupWeight_2017.CalculateWeight = calculatePileupWeight
pileupWeight_2017.hasUpDownUncertainties = True
pileupWeight_2017.uncertaintyVariationList = [
    "pileupWeight_UP",
    "pileupWeight_DOWN"
    ]
pileupWeight_2017.InitUncertaintyVariations()
pileupWeight_2017.uncertaintyVariationFunctions = {
    "pileupWeight_UP":calculatePileupWeight_Up,
    "pileupWeight_DOWN":calculatePileupWeight_Down
}


#########...YEAR 2018UL...#########
pileupWeight_2018 = Weight()
pileupWeight_2018.timePeriod='2018'
pileupWeight_2018.name = 'pileupWeight'
pileupWeight_2018.jsonFile = b2gWeightPath+'2018_UL/puWeights.json.gz'
pileupWeight_2018.evaluator = _core.CorrectionSet.from_file(pileupWeight_2018.jsonFile)["Collisions18_UltraLegacy_goldenJSON"]
pileupWeight_2018.CalculateWeight = calculatePileupWeight
pileupWeight_2018.hasUpDownUncertainties = True
pileupWeight_2018.uncertaintyVariationList = [
    "pileupWeight_UP",
    "pileupWeight_DOWN"
    ]
pileupWeight_2018.InitUncertaintyVariations()
pileupWeight_2018.uncertaintyVariationFunctions = {
    "pileupWeight_UP":calculatePileupWeight_Up,
    "pileupWeight_DOWN":calculatePileupWeight_Down
}


