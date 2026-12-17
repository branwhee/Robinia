import sys
import ipyrad.analysis as ipa
import ipyparallel as ipp

# 1. Connect to the ipyparallel cluster passed from SLURM
cluster_id = sys.argv[1]
ipyclient = ipp.Client(cluster_id=cluster_id)
print("Connected to engines:", len(ipyclient))

# 2. Input HDF5 file
data = "noclonesOuts_min20.snps.hdf5"

# 3. Fixed Robinia species groupings (clones and outgroups excluded)
imap = {
    "R. hartwigii": [
        "BW111_har", "BW116_har", "BW118_har",
        "BW119_har", "BW124_har", "BW16_har",
        "BW37_har",
    ],
    "R. viscosa": [
        "BW125_visc", "BW127_visc", "BW132_visc", "BW135_visc", "BW52_visc",
    ],
    "R. pseudoacacia": [
        "BW126_psu", "BW129_psu", "BW134_psu",
        "BW73_psu", "BW75_psu",
    ],
}
minmap = {i: 0.5 for i in imap}

# 4. Initialize STRUCTURE object
struct = ipa.structure(
    name="robinia_noclones",
    data=data,
    imap=imap,
    minmap=minmap,
    mincov=0.9,
)

# 5. Set MCMC chain lengths (increase to 50000 / 100000 for final publication run)
struct.mainparams.burnin = 50000
struct.mainparams.numreps = 100000

# 6. Run across ipyparallel engines
struct.run(nreps=5, kpop=[2, 3, 4, 5], ipyclient=ipyclient)
print("STRUCTURE run completed!")