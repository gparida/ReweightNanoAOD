# ReweightNanoAOD

Event weights and weight systematics for the boosted **X → HH → bbττ** analysis (Run 2 UL).
This is **step 3** of the analysis chain documented in the `FinalStateHHbbtt` repo
(`gparida/FinalStateHHbbtt`, see its README for the full chain).

Environment: `CMSSW_12_3_1` with NanoAODTools and correctionlib, this folder at `$CMSSW_BASE/src/ReweightNanoAOD`
(scripts import `ReweightNanoAOD.*`), and the POG correction JSONs checked out at
`$CMSSW_BASE/src/jsonpog-integration`.

## Final script: `CorrectonsAndSystematicsNanoAODTools/python/WeightAndSystematics.py`

Adds all per-event weights and their up/down variations to the output of
`FinalStateHHbbtt/Pre_BackgroundEstimationWithSystematics/python/CommonAnalysisWithSystematics_6.py`:
cross section (`xsWeight`, from `MetaData/<year>_Samples.json` and `MetaData/SumOfGenWeights/`), pileup,
electron ID/reco, muon ID/iso, HPS DeepTau2018v2p5 vs jet, boosted-tau ID, AK4 b-tag (medium/tight),
MET trigger SF (`MetaData/TriggerSF/<year>_MetTriggerSFs.root`), top pT, W/Z QCD+EWK NLO and NNLO k-factors,
theory uncertainties and ParticleNet jet-mass corrections.

Helpers it imports:
- `CorrectionHelpers/ak4btagging/btagJSONtool.py` (+ per-year efficiency maps in `ak4btagging/<year>/`,
  made with `CorrectionHelpers/MakeAK4BTagEffMaps/`)
- `CorrectionHelpers/WandZptWeight/kFactorTool.py`
- `theoryUncertainitiesAndpnetJetMassCorrections.py`
- `boostedTauIDWeightsandUncertianities.py`
- `CorrectionHelpers/HbbpnetSFs/` (H→bb ParticleNet SFs)

Options: `-i` input dir, `-o` output dir, `-n/--ncores`, `-y {2016,2016APV,2017,2018}`, `-t` local temp store (required),
`-rnom` nominal only (no systematic variations).

Final run (Sept 28 2025, after the VV branching-ratio fix), one per year:
```
cd CorrectonsAndSystematicsNanoAODTools/python
python3 WeightAndSystematics.py \
   -i /hdfs/store/user/gparida/HHbbtt/Framework_Processed_Files/Full_Production_CMSSW_13_0_13_Nov24_23/CommonAnalysis_6_WithSystematicScripts_April1_25/2018 \
   -o /hdfs/store/user/gparida/HHbbtt/Framework_Processed_Files/Full_Production_CMSSW_13_0_13_Nov24_23/CommonAnalysis_6_WithSystematicScripts_April1_25/AllWeightAndSystematics_BRfix_Sept28_2025/2018 \
   --ncores 25 -y 2018 -t /nfs_scratch/parida/FrameworkProcessingTempStore4
```
Outputs in `AllWeightAndSystematics_BRfix_Sept28_2025/<year>` are the inputs to the final plotting / Combine-input
script `FinalStateHHbbtt/plotter/python/DataMCForCombineInputsForRun2_asymErr_alsoHepDataRootFiles.py`.

## Other contents
- `MetaData/`: sample lists and cross sections per year (`<year>_Samples.json`), sum of generator weights,
  pileup inputs, MET trigger SFs; `MetaData/scripts/scriptToCreateJsonForReweightingInput.py` builds the sample JSONs.
- `ReweightingNano/`: the earlier (2022–2024) reweighting framework (`independentReweightScript*.py`,
  per-sample configs in `Configurations/UserConfigs/<year>/`, weight modules in `Configurations/Weights/`).
  `countingSumGenWts.py -p <path> -y <year>` computes the sum of gen weights used for `xsWeight`.
