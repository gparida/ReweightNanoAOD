import os, sys
import ROOT
import json
#from BTagSampleList import *
ROOT.PyConfig.IgnoreCommandLineOptions = True
import argparse
ROOT.gStyle.SetOptStat(0)
parser = argparse.ArgumentParser(description='')
parser.add_argument('--path','-p',help="Path to all the files",required=True)
parser.add_argument('--year','-y',help="Enter the year of data taking",choices=["2016","2016APV","2017","2018"], required=True)
args = parser.parse_args()
import glob

#create a list of MCs
Samples_2016 = ['RadionHHbbwww_2L2nu_narrow_M-1000','RadionHHbbwww_Lnu2Q_narrow_M-1000','RadionHHbbwww_2L2nu_narrow_M-1500','RadionHHbbwww_Lnu2Q_narrow_M-1500','RadionHHbbwww_2L2nu_narrow_M-2000','RadionHHbbwww_Lnu2Q_narrow_M-2000','RadionHHbbwww_2L2nu_narrow_M-3000','RadionHHbbwww_Lnu2Q_narrow_M-3000']
#Samples_2016 = ['DYJetsToLL_M-4to50_HT-100to200', 'DYJetsToLL_M-4to50_HT-200to400', 'DYJetsToLL_M-4to50_HT-400to600', 'DYJetsToLL_M-4to50_HT-600toInf', 'DYJetsToLL_M-4to50_HT-70to100', 'DYJetsToLL_M-50_HT-70to100', 'DYJetsToLL_M-50_HT-100to200', 'DYJetsToLL_M-50_HT-1200to2500', 'DYJetsToLL_M-50_HT-200to400', 'DYJetsToLL_M-50_HT-2500toInf', 'DYJetsToLL_M-50_HT-400to600', 'DYJetsToLL_M-50_HT-600to800', 'DYJetsToLL_M-50_HT-800to1200', 'QCD_HT1000to1500', 'QCD_HT100to200', 'QCD_HT1500to2000', 'QCD_HT2000toInf', 'QCD_HT200to300', 'QCD_HT300to500', 'QCD_HT500to700', 'QCD_HT50to100', 'QCD_HT700to1000', 'RadionTohhTohtatahbb_narrow_M-1000', 'RadionTohhTohtatahbb_narrow_M-1200', 'RadionTohhTohtatahbb_narrow_M-1400', 'RadionTohhTohtatahbb_narrow_M-1600', 'RadionTohhTohtatahbb_narrow_M-1800', 'RadionTohhTohtatahbb_narrow_M-2000', 'RadionTohhTohtatahbb_narrow_M-2500', 'RadionTohhTohtatahbb_narrow_M-3000', 'RadionTohhTohtatahbb_narrow_M-3500', 'RadionTohhTohtatahbb_narrow_M-4000', 'RadionTohhTohtatahbb_narrow_M-4500', 'ST_s-channel_4f_leptonDecays', 'ST_t-channel_antitop_4f_InclusiveDecays', 'ST_t-channel_top_4f_InclusiveDecays', 'ST_tW_antitop_5f_inclusiveDecays', 'ST_tW_top_5f_inclusiveDecays', 'TTTo2L2Nu', 'TTToHadronic', 'TTToSemiLeptonic', 'WJetsToLNu_HT-70To100', 'WJetsToLNu_HT-100To200', 'WJetsToLNu_HT-1200To2500', 'WJetsToLNu_HT-200To400', 'WJetsToLNu_HT-2500ToInf', 'WJetsToLNu_HT-400To600', 'WJetsToLNu_HT-600To800', 'WJetsToLNu_HT-800To1200', 'WWTo1L1Nu2Q_4f', 'WZTo1L1Nu2Q_4f', 'WZTo1L3Nu_4f', 'WZTo2Q2L_mllmin4p0', 'ZZTo2Nu2Q_5f', 'ZZTo2Q2L_mllmin4p0', 'ZZTo4L']

Samples_2016APV = ['DYJetsToLL_M-4to50_HT-100to200', 'DYJetsToLL_M-4to50_HT-200to400', 'DYJetsToLL_M-4to50_HT-400to600', 'DYJetsToLL_M-4to50_HT-600toInf', 'DYJetsToLL_M-4to50_HT-70to100', 'DYJetsToLL_M-50_HT-70to100', 'DYJetsToLL_M-50_HT-100to200', 'DYJetsToLL_M-50_HT-1200to2500', 'DYJetsToLL_M-50_HT-200to400', 'DYJetsToLL_M-50_HT-2500toInf', 'DYJetsToLL_M-50_HT-400to600', 'DYJetsToLL_M-50_HT-600to800', 'DYJetsToLL_M-50_HT-800to1200', 'QCD_HT1000to1500', 'QCD_HT100to200', 'QCD_HT1500to2000', 'QCD_HT2000toInf', 'QCD_HT200to300', 'QCD_HT300to500', 'QCD_HT500to700', 'QCD_HT50to100', 'QCD_HT700to1000', 'RadionTohhTohtatahbb_narrow_M-1000', 'RadionTohhTohtatahbb_narrow_M-1200', 'RadionTohhTohtatahbb_narrow_M-1400', 'RadionTohhTohtatahbb_narrow_M-1600', 'RadionTohhTohtatahbb_narrow_M-1800', 'RadionTohhTohtatahbb_narrow_M-2000', 'RadionTohhTohtatahbb_narrow_M-2500', 'RadionTohhTohtatahbb_narrow_M-3000', 'RadionTohhTohtatahbb_narrow_M-3500', 'RadionTohhTohtatahbb_narrow_M-4000', 'RadionTohhTohtatahbb_narrow_M-4500', 'ST_s-channel_4f_leptonDecays', 'ST_t-channel_antitop_4f_InclusiveDecays', 'ST_t-channel_top_4f_InclusiveDecays', 'ST_tW_antitop_5f_inclusiveDecays', 'ST_tW_top_5f_inclusiveDecays', 'TTTo2L2Nu', 'TTToHadronic', 'TTToSemiLeptonic', 'WJetsToLNu_HT-70To100', 'WJetsToLNu_HT-100To200', 'WJetsToLNu_HT-1200To2500', 'WJetsToLNu_HT-1200To2500_2', 'WJetsToLNu_HT-200To400', 'WJetsToLNu_HT-2500ToInf', 'WJetsToLNu_HT-2500ToInf_2', 'WJetsToLNu_HT-400To600', 'WJetsToLNu_HT-400To600_2', 'WJetsToLNu_HT-600To800', 'WJetsToLNu_HT-600To800_2', 'WJetsToLNu_HT-800To1200', 'WJetsToLNu_HT-800To1200_2', 'WWTo1L1Nu2Q_4f', 'WZTo1L1Nu2Q_4f', 'WZTo1L3Nu_4f', 'WZTo2Q2L_mllmin4p0', 'ZZTo2Nu2Q_5f', 'ZZTo2Q2L_mllmin4p0', 'ZZTo4L']

Samples_2017 = ['DYJetsToLL_M-4to50_HT-100to200', 'DYJetsToLL_M-4to50_HT-200to400', 'DYJetsToLL_M-4to50_HT-400to600', 'DYJetsToLL_M-4to50_HT-600toInf', 'DYJetsToLL_M-4to50_HT-70to100', 'DYJetsToLL_M-50_HT-70to100', 'DYJetsToLL_M-50_HT-100to200', 'DYJetsToLL_M-50_HT-1200to2500', 'DYJetsToLL_M-50_HT-200to400', 'DYJetsToLL_M-50_HT-2500toInf', 'DYJetsToLL_M-50_HT-400to600', 'DYJetsToLL_M-50_HT-600to800', 'DYJetsToLL_M-50_HT-800to1200', 'QCD_HT1000to1500', 'QCD_HT100to200', 'QCD_HT1500to2000', 'QCD_HT2000toInf', 'QCD_HT200to300', 'QCD_HT300to500', 'QCD_HT500to700', 'QCD_HT50to100', 'QCD_HT700to1000', 'RadionTohhTohtatahbb_narrow_M-1000', 'RadionTohhTohtatahbb_narrow_M-1200', 'RadionTohhTohtatahbb_narrow_M-1400', 'RadionTohhTohtatahbb_narrow_M-1600', 'RadionTohhTohtatahbb_narrow_M-1800', 'RadionTohhTohtatahbb_narrow_M-2000', 'RadionTohhTohtatahbb_narrow_M-2500', 'RadionTohhTohtatahbb_narrow_M-3000', 'RadionTohhTohtatahbb_narrow_M-3500', 'RadionTohhTohtatahbb_narrow_M-4000', 'RadionTohhTohtatahbb_narrow_M-4500', 'ST_s-channel_4f_leptonDecays', 'ST_t-channel_antitop_4f_InclusiveDecays', 'ST_t-channel_top_4f_InclusiveDecays', 'ST_tW_antitop_5f_inclusiveDecays', 'ST_tW_top_5f_inclusiveDecays', 'TTTo2L2Nu', 'TTTo2L2Nu_2', 'TTToHadronic', 'TTToSemiLeptonic', 'TTToSemiLeptonic_2', 'TTToSemiLeptonic_3', 'TTToSemiLeptonic_4', 'WJetsToLNu_HT-70To100', 'WJetsToLNu_HT-100To200', 'WJetsToLNu_HT-1200To2500', 'WJetsToLNu_HT-1200To2500_2', 'WJetsToLNu_HT-200To400', 'WJetsToLNu_HT-2500ToInf', 'WJetsToLNu_HT-400To600', 'WJetsToLNu_HT-400To600_2', 'WJetsToLNu_HT-600To800', 'WJetsToLNu_HT-600To800_2', 'WJetsToLNu_HT-800To1200', 'WJetsToLNu_HT-800To1200_2', 'WWTo1L1Nu2Q_4f', 'WZTo1L1Nu2Q_4f', 'WZTo1L3Nu_4f', 'WZTo2Q2L_mllmin4p0', 'ZZTo2Nu2Q_5f', 'ZZTo2Q2L_mllmin4p0', 'ZZTo4L']

Samples_2018 = ['DYJetsToLL_M-4to50_HT-100to200', 'DYJetsToLL_M-4to50_HT-200to400', 'DYJetsToLL_M-4to50_HT-400to600', 'DYJetsToLL_M-4to50_HT-600toInf', 'DYJetsToLL_M-4to50_HT-70to100', 'DYJetsToLL_M-50_HT-70to100', 'DYJetsToLL_M-50_HT-100to200', 'DYJetsToLL_M-50_HT-1200to2500', 'DYJetsToLL_M-50_HT-200to400', 'DYJetsToLL_M-50_HT-2500toInf', 'DYJetsToLL_M-50_HT-400to600', 'DYJetsToLL_M-50_HT-600to800', 'DYJetsToLL_M-50_HT-800to1200', 'QCD_HT1000to1500', 'QCD_HT100to200', 'QCD_HT1500to2000', 'QCD_HT2000toInf', 'QCD_HT200to300', 'QCD_HT300to500', 'QCD_HT500to700', 'QCD_HT50to100', 'QCD_HT700to1000', 'RadionTohhTohtatahbb_narrow_M-1000', 'RadionTohhTohtatahbb_narrow_M-1200', 'RadionTohhTohtatahbb_narrow_M-1400', 'RadionTohhTohtatahbb_narrow_M-1600', 'RadionTohhTohtatahbb_narrow_M-1800', 'RadionTohhTohtatahbb_narrow_M-2000', 'RadionTohhTohtatahbb_narrow_M-2500', 'RadionTohhTohtatahbb_narrow_M-3000', 'RadionTohhTohtatahbb_narrow_M-3500', 'RadionTohhTohtatahbb_narrow_M-4000', 'RadionTohhTohtatahbb_narrow_M-4500', 'ST_s-channel_4f_leptonDecays', 'ST_t-channel_antitop_4f_InclusiveDecays', 'ST_t-channel_top_4f_InclusiveDecays', 'ST_tW_antitop_5f_inclusiveDecays', 'ST_tW_top_5f_inclusiveDecays', 'TTTo2L2Nu', 'TTTo2L2Nu_2', 'TTToHadronic', 'TTToSemiLeptonic', 'TTToSemiLeptonic_2', 'TTToSemiLeptonic_3', 'TTToSemiLeptonic_4', 'WJetsToLNu_HT-70To100', 'WJetsToLNu_HT-100To200', 'WJetsToLNu_HT-1200To2500', 'WJetsToLNu_HT-1200To2500_2', 'WJetsToLNu_HT-200To400', 'WJetsToLNu_HT-2500ToInf', 'WJetsToLNu_HT-2500ToInf_2', 'WJetsToLNu_HT-400To600', 'WJetsToLNu_HT-400To600_2', 'WJetsToLNu_HT-600To800', 'WJetsToLNu_HT-600To800_2', 'WJetsToLNu_HT-800To1200', 'WJetsToLNu_HT-800To1200_2', 'WWTo1L1Nu2Q_4f', 'WZTo1L1Nu2Q_4f', 'WZTo1L3Nu_4f', 'WZTo2Q2L_mllmin4p0', 'ZZTo2Nu2Q_5f', 'ZZTo2Q2L_mllmin4p0', 'ZZTo4L']



if args.year == "2016":
	#New to create samples names on the fly
	fnames = list(set(glob.glob(args.path + "/*.root"))-set(glob.glob(args.path + "/*MET*.root")))
	#listOfSam = Samples_2016
	listOfSam = [(file.strip().split('/')[-1]).split('.')[-2] for file in fnames]
elif args.year == "2016APV":
	#listOfSam = Samples_2016APV
	fnames = list(set(glob.glob(args.path + "/*.root"))-set(glob.glob(args.path + "/*MET*.root")))
	listOfSam = [(file.strip().split('/')[-1]).split('.')[-2] for file in fnames]
elif args.year == "2017":
	#listOfSam = Samples_2017
	fnames = list(set(glob.glob(args.path + "/*.root"))-set(glob.glob(args.path + "/*MET*.root")))
	listOfSam = [(file.strip().split('/')[-1]).split('.')[-2] for file in fnames]
elif args.year == "2018":
	#listOfSam = Samples_2018
	fnames = list(set(glob.glob(args.path + "/*.root"))-set(glob.glob(args.path + "/*MET*.root")))
	listOfSam = [(file.strip().split('/')[-1]).split('.')[-2] for file in fnames]

weights={}

for sample in listOfSam:
	RunsumOfgw = 0.0
	sumOfgw = 0.0
	if(sample.split("_")[-1] in ["1","2","3","4","5","6","7","8","9","10"]):
		fnames = glob.glob(args.path + "/"+(sample.split("_"+sample.split("_")[-1])[-2])+"*.root")
	else:
		fnames = glob.glob(args.path + "/"+sample+"*.root")
	print("###############################################")
	print("There are = ",len(fnames)," hadded files for ",sample," = ",[i.split('/')[-1] for i in fnames])
	print("###############################################")
	for file in fnames:
		f1 = ROOT.TFile.Open(file,"READ")
		runTree = f1.Get('Runs')
		for x in range(runTree.GetEntries()):
			runTree.GetEntry(x)
			RunsumOfgw = RunsumOfgw + runTree.genEventSumw
		sumOfgw = sumOfgw + f1.cutflow.GetBinContent(1)
		f1.Close()
	
	print("Run tree sum of gen weights ALL = ",RunsumOfgw)
	print("sum of gen weights ALL = ",sumOfgw)
	weights[sample] = RunsumOfgw

print (weights)
#with open("../MetaData/SumOfGenWeights/%s_weight.json"%(args.year), 'w') as writeFile:
with open("../MetaData/SumOfGenWeights/SumOfGenWeights_Jan15_2025/%s_weight.json"%(args.year), 'w') as writeFile:
        json.dump(weights, writeFile, indent=4, sort_keys=True)


		







