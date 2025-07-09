import time
import os
import ROOT
ROOT.PyConfig.IgnoreCommandLineOptions = True
from importlib import import_module
from PhysicsTools.NanoAODTools.postprocessing.framework.postprocessor import PostProcessor
from PhysicsTools.NanoAODTools.postprocessing.framework.datamodel import Collection, Object
from PhysicsTools.NanoAODTools.postprocessing.framework.eventloop import Module
import json
import glob
import numpy as np
from re import search
import multiprocessing as  mp
import argparse
import math
import os 

class boostedtauIDWeightandUncertainities(Module):
	def __init__(self, filename, year=2016, isData=False,runNominal=False):
		self.runNominal = runNominal
		print("ACTIVATE: boostedTauIDWeightsUncertantiies")
		self.year = year
		if ((self.year =="2016APV") or (self.year =="2016")):
			self.year_unc = "2016"
		elif ((self.year =="2017") or (self.year =="2018")):
			self.year_unc = year
		self.isMC =  not isData
		self.isData = isData
		self.filename = filename

		if ((self.isData) or (self.runNominal)):
			self.jesUnc = [""]
		else:
			self.jesUnc = ["jesTotalUp","jesTotalDown","jerUp","jerDown",
						   "jesAbsoluteUp","jesAbsoluteDown",
						   "jesAbsolute_%sUp"%(self.year_unc),"jesAbsolute_%sDown"%(self.year_unc),
						   "jesBBEC1Up", "jesBBEC1Down",
						   "jesBBEC1_%sUp"%(self.year_unc),"jesBBEC1_%sDown"%(self.year_unc),
						   "jesEC2Up","jesEC2Down",
						   "jesEC2_%sUp"%(self.year_unc),"jesEC2_%sDown"%(self.year_unc),
						   "jesFlavorQCDUp","jesFlavorQCDDown",
						   "jesHFUp","jesHFDown",
						   "jesHF_%sUp"%(self.year_unc), "jesHF_%sDown"%(self.year_unc),
						   "jesRelativeBalUp","jesRelativeBalDown",
						   "jesRelativeSample_%sUp"%(self.year_unc),"jesRelativeSample_%sDown"%(self.year_unc),
						   "UnclustUp","UnclustDown","tesUp","tesDown"]
	def beginJob(self):
		pass

	def endJob(self):
		pass

	def beginFile(self, inputFile, outputFile, inputTree, wrappedOutputTree):
		self.out = wrappedOutputTree
		# Output branches
		if (self.isMC):
			self.out.branch("boosteddeeptauWeight","F")
			self.out.branch("boosteddeeptauWeightUp","F")
			self.out.branch("boosteddeeptauWeightDown","F")
			#--->>Here we need separate nominal branches for the jet and the met variations
			if not self.runNominal:
				for sys in self.jesUnc:
					self.out.branch("boosteddeeptauWeight%s"%(sys),"F")
		elif (self.isData):
			self.out.branch("boosteddeeptauWeight", "F")



	def endFile(self, inputFile, outputFile, inputTree, wrappedOutputTree):
		pass

	def analyze(self, event):
		if self.isData:
			self.out.fillBranch("boosteddeeptauWeight", 1.0)
			return True
		def getBoostedtaucoll(sys):
			if (sys == "tesUp"):
				return event.ngood_boostedTaustesUp, event.index_gboostedTaustesUp
			if (sys == "tesDown"):
				return event.ngood_boostedTaustesDown, event.index_gboostedTaustesDown			
			elif (sys == "UnclustUp"):
				return event.ngood_boostedTausUnclustUp, event.index_gboostedTausUnclustUp
			elif (sys == "UnclustDown"):
				return event.ngood_boostedTausUnclustDown, event.index_gboostedTausUnclustDown
			elif sys == "jesTotalUp":
				return event.ngood_boostedTausjesTotalUp, event.index_gboostedTausjesTotalUp
			elif sys == "jesTotalDown":
				return event.ngood_boostedTausjesTotalDown, event.index_gboostedTausjesTotalDown
			elif sys == "jerUp":
				return event.ngood_boostedTausjerUp, event.index_gboostedTausjerUp
			elif sys == "jerDown":
				return event.ngood_boostedTausjerDown, event.index_gboostedTausjerDown
			elif sys == "jesAbsoluteUp":
				return event.ngood_boostedTausjesAbsoluteUp, event.index_gboostedTausjesAbsoluteUp
			elif sys == "jesAbsoluteDown":
				return event.ngood_boostedTausjesAbsoluteDown, event.index_gboostedTausjesAbsoluteDown
			elif sys == "jesAbsolute_%sUp"%(self.year_unc):
				if (self.year_unc=="2016"):
					return event.ngood_boostedTausjesAbsolute_2016Up, event.index_gboostedTausjesAbsolute_2016Up
				elif (self.year_unc=="2017"):
					return event.ngood_boostedTausjesAbsolute_2017Up, event.index_gboostedTausjesAbsolute_2017Up
				elif (self.year_unc=="2018"):
					return event.ngood_boostedTausjesAbsolute_2018Up, event.index_gboostedTausjesAbsolute_2018Up
			elif sys == "jesAbsolute_%sDown"%(self.year_unc):
				if (self.year_unc=="2016"):
					return event.ngood_boostedTausjesAbsolute_2016Down, event.index_gboostedTausjesAbsolute_2016Down
				elif (self.year_unc=="2017"):
					return event.ngood_boostedTausjesAbsolute_2017Down, event.index_gboostedTausjesAbsolute_2017Down
				elif (self.year_unc=="2018"):
					return event.ngood_boostedTausjesAbsolute_2018Down, event.index_gboostedTausjesAbsolute_2018Down
			elif sys == "jesBBEC1Up":
				return event.ngood_boostedTausjesBBEC1Up, event.index_gboostedTausjesBBEC1Up
			elif sys == "jesBBEC1Down":
				return event.ngood_boostedTausjesBBEC1Down, event.index_gboostedTausjesBBEC1Down
			elif sys == "jesBBEC1_%sUp"%(self.year_unc):
				if (self.year_unc=="2016"):
					return event.ngood_boostedTausjesBBEC1_2016Up, event.index_gboostedTausjesBBEC1_2016Up
				elif (self.year_unc=="2017"):
					return event.ngood_boostedTausjesBBEC1_2017Up, event.index_gboostedTausjesBBEC1_2017Up
				elif (self.year_unc=="2018"):
					return event.ngood_boostedTausjesBBEC1_2018Up, event.index_gboostedTausjesBBEC1_2018Up
			elif sys =="jesBBEC1_%sDown"%(self.year_unc):
				if (self.year_unc=="2016"):
					return event.ngood_boostedTausjesBBEC1_2016Down, event.index_gboostedTausjesBBEC1_2016Down
				elif (self.year_unc=="2017"):
					return event.ngood_boostedTausjesBBEC1_2017Down, event.index_gboostedTausjesBBEC1_2017Down
				elif (self.year_unc=="2018"):
					return event.ngood_boostedTausjesBBEC1_2018Down, event.index_gboostedTausjesBBEC1_2018Down
			elif sys == "jesEC2Up":
				return event.ngood_boostedTausjesEC2Up, event.index_gboostedTausjesEC2Up
			elif sys == "jesEC2Down":
				return event.ngood_boostedTausjesEC2Down, event.index_gboostedTausjesEC2Down
			elif sys == "jesEC2_%sUp"%(self.year_unc):
				if (self.year_unc=="2016"):
					return event.ngood_boostedTausjesEC2_2016Up, event.index_gboostedTausjesEC2_2016Up
				elif (self.year_unc=="2017"):
					return event.ngood_boostedTausjesEC2_2017Up, event.index_gboostedTausjesEC2_2017Up
				elif (self.year_unc=="2018"):
					return event.ngood_boostedTausjesEC2_2018Up, event.index_gboostedTausjesEC2_2018Up
			elif sys =="jesEC2_%sDown"%(self.year_unc):
				if (self.year_unc=="2016"):
					return event.ngood_boostedTausjesEC2_2016Down, event.index_gboostedTausjesEC2_2016Down
				elif (self.year_unc=="2017"):
					return event.ngood_boostedTausjesEC2_2017Down, event.index_gboostedTausjesEC2_2017Down
				elif (self.year_unc=="2018"):
					return event.ngood_boostedTausjesEC2_2018Down, event.index_gboostedTausjesEC2_2018Down
			elif sys == "jesFlavorQCDUp":
				return event.ngood_boostedTausjesFlavorQCDUp, event.index_gboostedTausjesFlavorQCDUp
			elif sys == "jesFlavorQCDDown":
				return event.ngood_boostedTausjesFlavorQCDDown, event.index_gboostedTausjesFlavorQCDDown
			elif sys == "jesHFUp":
				return event.ngood_boostedTausjesHFUp, event.index_gboostedTausjesHFUp
			elif sys == "jesHFDown":
				return event.ngood_boostedTausjesHFDown, event.index_gboostedTausjesHFDown
			elif sys == "jesHF_%sUp"%(self.year_unc):
				if (self.year_unc=="2016"):
					return event.ngood_boostedTausjesHF_2016Up, event.index_gboostedTausjesHF_2016Up
				elif (self.year_unc=="2017"):
					return event.ngood_boostedTausjesHF_2017Up, event.index_gboostedTausjesHF_2017Up
				elif (self.year_unc=="2018"):
					return event.ngood_boostedTausjesHF_2018Up, event.index_gboostedTausjesHF_2018Up
			elif sys =="jesHF_%sDown"%(self.year_unc):
				if (self.year_unc=="2016"):
					return event.ngood_boostedTausjesHF_2016Down, event.index_gboostedTausjesHF_2016Down
				elif (self.year_unc=="2017"):
					return event.ngood_boostedTausjesHF_2017Down, event.index_gboostedTausjesHF_2017Down
				elif (self.year_unc=="2018"):
					return event.ngood_boostedTausjesHF_2018Down, event.index_gboostedTausjesHF_2018Down
			elif sys == "jesRelativeBalUp":
				return event.ngood_boostedTausjesRelativeBalUp, event.index_gboostedTausjesRelativeBalUp
			elif sys == "jesRelativeBalDown":
				return event.ngood_boostedTausjesRelativeBalDown, event.index_gboostedTausjesRelativeBalDown
			elif sys == "jesRelativeSample_%sUp"%(self.year_unc):
				if (self.year_unc=="2016"):
					return event.ngood_boostedTausjesRelativeSample_2016Up, event.index_gboostedTausjesRelativeSample_2016Up
				elif (self.year_unc=="2017"):
					return event.ngood_boostedTausjesRelativeSample_2017Up, event.index_gboostedTausjesRelativeSample_2017Up
				elif (self.year_unc=="2018"):
					return event.ngood_boostedTausjesRelativeSample_2018Up, event.index_gboostedTausjesRelativeSample_2018Up
			elif sys =="jesRelativeSample_%sDown"%(self.year_unc):
				if (self.year_unc=="2016"):
					return event.ngood_boostedTausjesRelativeSample_2016Down, event.index_gboostedTausjesRelativeSample_2016Down
				elif (self.year_unc=="2017"):
					return event.ngood_boostedTausjesRelativeSample_2017Down, event.index_gboostedTausjesRelativeSample_2017Down
				elif (self.year_unc=="2018"):
					return event.ngood_boostedTausjesRelativeSample_2018Down, event.index_gboostedTausjesRelativeSample_2018Down
		boostedTauCollection = Collection(event,'boostedTau','nboostedTau')
		#7. boosted tau ID Weights
		boostedtauIDWeight = 1.0
		boostedtauIDWeight_Up = 1.0
		boostedtauIDWeight_Down = 1.0
		for i in range(event.ngood_boostedTaus):
			boostedtauIDWeight = boostedtauIDWeight*0.90
			boostedtauIDWeight_Up = boostedtauIDWeight_Up*1.0
			boostedtauIDWeight_Down = boostedtauIDWeight_Down*0.80
		self.out.fillBranch("boosteddeeptauWeight",boostedtauIDWeight)
		self.out.fillBranch("boosteddeeptauWeightUp",boostedtauIDWeight_Up)
		self.out.fillBranch("boosteddeeptauWeightDown",boostedtauIDWeight_Down)

		if not self.runNominal:
			for sys in self.jesUnc:
				boostedtauIDWeight = 1.0
				for i in range(getBoostedtaucoll(sys)[0]):
					boostedtauIDWeight = boostedtauIDWeight*0.90
				self.out.fillBranch("boosteddeeptauWeight%s"%(sys),boostedtauIDWeight)	
		return True


def call_postpoc(files):
	nameStrip=files.strip()
	filename = (nameStrip.split('/')[-1]).split('.')[-2]
	print(filename)
	
	if (search("Run", filename)):
		print ("This is a ",args.year," Data file = ",filename)
		#theorySys = lambda: theorySystematics(filename,args.year,True,args.runNominal)
		#jetmassSys = lambda: JetMassCorrections(filename,args.year,True,args.runNominal)
		boostedTausys = lambda: boostedtauIDWeightandUncertainities(filename,args.year,True,args.runNominal)
	else:
		print ("This is a ",args.year," MC file = ", filename)
		#theorySys = lambda: theorySystematics(filename,args.year,False,args.runNominal)
		#jetmassSys = lambda: JetMassCorrections(filename,args.year,False,args.runNominal)
		boostedTausys = lambda: boostedtauIDWeightandUncertainities(filename,args.year,False,args.runNominal)
	
	p = PostProcessor(args.tempStore,[files], cut=None, branchsel=None,modules=[boostedTausys()], postfix="",noOut=False,outputbranchsel=None)
	p.run()
	if not os.path.exists(outputDir):
		os.makedirs(outputDir)	
	print("###############MOVING THE OUTPUT FILE BACK TO HDFS#######################")
	#os.system("hadoop fs -moveFromLocal -f "+args.tempStore+"/"+filename+".root"+" "+outputDir+"/.") #This currently doesnot work due to username differences - it takes parida by default
	os.system("mv " + args.tempStore + "/" + filename + ".root " + outputDir + "/.")
	print("Moved the ROOT file to output directory.")

if __name__ == "__main__":
	start_time = time.time()
	parser = argparse.ArgumentParser(description='Add W and Z genpt weight')	
	parser.add_argument('--inputLocation','-i',help="enter the path to the location of input file set",default="")
	parser.add_argument('--outputLocation','-o',help="enter the path where you want the output files to be stored",default =".")
	parser.add_argument('--ncores','-n',help ="number of cores for parallel processing", default=1)
	parser.add_argument('--year','-y',help='specify the run - to make sure right triggers are used',choices=['2016','2016APV','2017','2018'])
	parser.add_argument('--tempStore','-t',help='Temporary staging area for files before moving out to hdfs', required=True)
	parser.add_argument('--runNominal','-rnom',help='Run the script without the systematic variations',action='store_true')

	args = parser.parse_args()

	#fnames = list(set(glob.glob(args.inputLocation + "/*.root"))-set(glob.glob(args.inputLocation + "/*MET*Run*.root"))) #making a list of input MC/DATA files
	#Run the module for only MC files:
	#fnames = list(set(glob.glob(args.inputLocation + "/*.root"))-set(glob.glob(args.inputLocation + "/*SingleMu_*.root"))-set(glob.glob(args.inputLocation + "/*MET*.root")))
	fnames = glob.glob(args.inputLocation + "/*MET*.root")

	print("\n\n\n>>>>List of files processing\n")
	print ([(nameStrip.strip().split('/')[-1]).split('.')[-2] for nameStrip in fnames])
	print("\n>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
	#exit()
	#fnames = glob.glob(args.inputLocation + "/*Radion*1000*.root")
	outputDir = args.outputLocation

	argList = list()
	for file in fnames:
		argList.append(file)

	if int(args.ncores) == 1:
		for arr in argList:
			print ("Using a single thread ")
			call_postpoc(arr)
	
	else:
		try:
			print ("Using Multithreading")
			pool = mp.Pool(int(args.ncores))
			print ("list", argList)
			res=pool.map(call_postpoc, argList)
		except Exception as error:
			print ("MultiProc error - needs debugging")
			print("An exception occurred:", type(error).__name__)

	end_time = time.time()
	elapsed_time = end_time - start_time
	print("Elapsed Time: {:.2f} seconds".format(elapsed_time))
	elapsed_time_hours = elapsed_time / 3600  # Convert seconds to hours
	print("Elapsed Time: {:.2f} hours".format(elapsed_time_hours))